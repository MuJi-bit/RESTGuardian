"""PPO core engine: Actor/Critic networks, PPOAgent, and PPOEnvironment.

Implements the Proximal Policy Optimization algorithm for API sequence routing.
The PPOAgent learns to select endpoints step-by-step, building test sequences
with awareness of the current server state, dynamic variable pool, and coverage map.
"""

import random
import os
import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim
from torch.distributions import Categorical

from engine.core.ppo_config import (
    PPO_CLIP_EPSILON, PPO_LEARNING_RATE, PPO_EPOCHS_PER_UPDATE,
    PPO_MIN_EPISODES_FOR_UPDATE, PPO_BATCH_SIZE, PPO_MAX_GRAD_NORM,
    PPO_ENTROPY_COEFF, PPO_KL_EARLY_STOP,
    ACTOR_HIDDEN_DIMS, CRITIC_HIDDEN_DIMS,
    FALLBACK_RANDOM_PROB, ENTROPY_MIN_THRESHOLD,
    MAX_EPISODE_LENGTH, CONSECUTIVE_FAILURE_TERMINATION,
    W_STATUS, W_COVERAGE, W_VULN,
    R_STATUS_2XX, R_STATUS_2XX_CAPPED, R_STATUS_3XX, R_STATUS_4XX,
    R_COV_NEW_ENDPOINT, R_VULN_BUG,
    R_EPISODE_FULL_COVERAGE_BONUS, R_EPISODE_ALL_FAIL_PENALTY,
    MODEL_SAVE_INTERVAL, PPO_ACTOR_WEIGHTS_FILE, PPO_CRITIC_WEIGHTS_FILE,
    SUCCESS_REWARD_CAP,
)
from engine.core.ppo_state import (
    StateExtractor, ActionMasker,
    build_crud_type_map, build_dependency_types_list, get_tlb_snapshot,
)
from engine.core.ppo_trajectory import TrajectoryBuffer, EpisodeResult, StepResult
from engine.core.tree import runtime_preprocessing_producers
import engine.dependencies as dependencies
import utils.logger as logger
import utils.formatting as formatting


class ActorNetwork(nn.Module):
    """Policy network pi_theta(a|s): outputs action logits given state vector.

    Masked actions get logits set to -1e10 before softmax, ensuring
    only valid endpoints receive probability mass.
    """

    def __init__(self, state_dim, action_dim, hidden_dims=ACTOR_HIDDEN_DIMS):
        super().__init__()
        layers = []
        prev_dim = state_dim
        for hidden_dim in hidden_dims:
            layers.append(nn.Linear(prev_dim, hidden_dim))
            layers.append(nn.ReLU())
            prev_dim = hidden_dim
        layers.append(nn.Linear(prev_dim, action_dim))
        self.network = nn.Sequential(*layers)

        # Orthogonal initialization for stable training
        for layer in self.network:
            if isinstance(layer, nn.Linear):
                nn.init.orthogonal_(layer.weight, gain=np.sqrt(2))
                nn.init.zeros_(layer.bias)

    def forward(self, state, mask=None):
        """Compute action logits with optional masking.

        @param state: torch tensor of shape (batch_size, state_dim) or (state_dim,).
        @param mask: torch tensor of shape (batch_size, action_dim) or (action_dim,).
                     1.0 = valid action, 0.0 = masked/invalid.

        @return: logits tensor (masked if mask provided), probabilities, log_probs.
        """
        logits = self.network(state)

        if mask is not None:
            # Set masked actions to very negative value before softmax
            logits = logits + (mask - 1.0) * 1e10

        probs = torch.softmax(logits, dim=-1)
        log_probs = torch.log_softmax(logits, dim=-1)

        return logits, probs, log_probs


class CriticNetwork(nn.Module):
    """Value network V_phi(s): estimates expected cumulative return from state."""

    def __init__(self, state_dim, hidden_dims=CRITIC_HIDDEN_DIMS):
        super().__init__()
        layers = []
        prev_dim = state_dim
        for hidden_dim in hidden_dims:
            layers.append(nn.Linear(prev_dim, hidden_dim))
            layers.append(nn.ReLU())
            prev_dim = hidden_dim
        layers.append(nn.Linear(prev_dim, 1))
        self.network = nn.Sequential(*layers)

        # Orthogonal initialization; zero init for output layer
        for i, layer in enumerate(self.network):
            if isinstance(layer, nn.Linear):
                if i == len(self.network) - 1:
                    nn.init.zeros_(layer.weight)
                    nn.init.zeros_(layer.bias)
                else:
                    nn.init.orthogonal_(layer.weight, gain=np.sqrt(2))
                    nn.init.zeros_(layer.bias)

    def forward(self, state):
        """Estimate state value.

        @param state: torch tensor of shape (batch_size, state_dim) or (state_dim,).
        @return: value estimate tensor of shape (batch_size, 1) or (1,).
        """
        return self.network(state)


class PPOAgent:
    """PPO agent combining Actor and Critic networks with trajectory management.

    Handles action selection, policy updates, and model persistence.
    """

    def __init__(self, state_dim, action_dim):
        """Initialize PPO agent.

        @param state_dim: Dimension of state vectors.
        @param action_dim: Number of endpoints (action space size).
        """
        self.state_dim = state_dim
        self.action_dim = action_dim

        self.actor = ActorNetwork(state_dim, action_dim)
        self.critic = CriticNetwork(state_dim)

        self.actor_optimizer = optim.Adam(self.actor.parameters(), lr=PPO_LEARNING_RATE)
        self.critic_optimizer = optim.Adam(self.critic.parameters(), lr=PPO_LEARNING_RATE)

        self.buffer = TrajectoryBuffer()
        self.episode_count = 0
        self.entropy_coeff = PPO_ENTROPY_COEFF

    def select_action(self, state_np, mask_np):
        """Select an action using the current policy.

        @param state_np: numpy array of shape (state_dim,).
        @param mask_np: numpy boolean array of shape (action_dim,).

        @return: (action_index, log_prob) tuple.
        """
        # Fallback: with probability FALLBACK_RANDOM_PROB, select random valid action
        if random.random() < FALLBACK_RANDOM_PROB:
            valid_indices = [i for i in range(len(mask_np)) if mask_np[i]]
            if valid_indices:
                action = random.choice(valid_indices)
                # Compute log_prob for the chosen action under current policy
                state_t = torch.from_numpy(state_np).unsqueeze(0).float()
                mask_t = torch.from_numpy(mask_np.astype(np.float32)).unsqueeze(0)
                _, _, log_probs = self.actor(state_t, mask_t)
                log_prob = log_probs[0, action].item()
                return action, log_prob

        state_t = torch.from_numpy(state_np).unsqueeze(0).float()
        mask_t = torch.from_numpy(mask_np.astype(np.float32)).unsqueeze(0)

        _, probs, log_probs = self.actor(state_t, mask_t)

        # Sample from the categorical distribution
        dist = Categorical(probs=probs)
        action = dist.sample().item()
        log_prob = log_probs[0, action].item()

        return action, log_prob

    def critic_value(self, state_np):
        """Estimate the value of a state using the critic network.

        @param state_np: numpy array of shape (state_dim,).
        @return: float value estimate.
        """
        state_t = torch.from_numpy(state_np).unsqueeze(0).float()
        with torch.no_grad():
            value = self.critic(state_t).item()
        return value

    def update_policy(self):
        """Perform a PPO policy update using collected trajectory data.

        Implements the clipped surrogate objective:
        L^CLIP(theta) = E[min(r_t * A_t, clip(r_t, 1-eps, 1+eps) * A_t)]

        Also updates the critic via MSE loss and adds entropy bonus.
        """
        if self.buffer.size < PPO_MIN_EPISODES_FOR_UPDATE:
            logger.write_to_main(
                f"PPO: Buffer has only {self.buffer.size} transitions, "
                f"need {PPO_MIN_EPISODES_FOR_UPDATE} for update. Skipping."
            )
            return

        logger.write_to_main(f"PPO: Starting policy update with {self.buffer.size} transitions")

        batch_data = self.buffer.get_tensors()
        states = batch_data['states']
        actions = batch_data['actions']
        old_log_probs = batch_data['old_log_probs']
        advantages = batch_data['advantages']
        returns = batch_data['returns']
        masks = batch_data['masks']

        for epoch in range(PPO_EPOCHS_PER_UPDATE):
            # --- Actor forward pass ---
            _, new_probs, new_log_probs_all = self.actor(states, masks)
            new_log_probs = new_log_probs_all.gather(1, actions.unsqueeze(1)).squeeze(1)

            # Ratio: pi_new / pi_old
            ratio = torch.exp(new_log_probs - old_log_probs)

            # Clipped surrogate objective
            surr1 = ratio * advantages
            surr2 = torch.clamp(ratio, 1.0 - PPO_CLIP_EPSILON, 1.0 + PPO_CLIP_EPSILON) * advantages
            actor_loss = -torch.min(surr1, surr2).mean()

            # Entropy bonus for exploration
            entropy = -(new_probs * new_log_probs_all).sum(dim=-1).mean()
            entropy_bonus = -self.entropy_coeff * entropy

            # --- Critic update ---
            values_pred = self.critic(states).squeeze(-1)
            critic_loss = (values_pred - returns).pow(2).mean()

            # --- Total loss ---
            total_loss = actor_loss + 0.5 * critic_loss + entropy_bonus

            # KL divergence early stopping
            kl = (old_log_probs - new_log_probs).mean().exp() - 1.0
            if kl.abs() > PPO_KL_EARLY_STOP:
                logger.write_to_main(f"PPO: Early stopping at epoch {epoch}, KL={kl.item():.4f}")
                break

            # --- Gradient updates ---
            self.actor_optimizer.zero_grad()
            self.critic_optimizer.zero_grad()
            total_loss.backward()
            nn.utils.clip_grad_norm_(self.actor.parameters(), PPO_MAX_GRAD_NORM)
            nn.utils.clip_grad_norm_(self.critic.parameters(), PPO_MAX_GRAD_NORM)
            self.actor_optimizer.step()
            self.critic_optimizer.step()

        # Policy collapse detection
        if entropy.item() < ENTROPY_MIN_THRESHOLD:
            self.entropy_coeff *= 2.0
            logger.write_to_main(
                f"PPO: Entropy {entropy.item():.4f} below threshold, "
                f"increasing entropy_coeff to {self.entropy_coeff:.4f}"
            )

        # Clear buffer after update
        self.buffer.clear()

        logger.write_to_main(
            f"PPO: Policy update complete. "
            f"actor_loss={actor_loss.item():.4f} "
            f"critic_loss={critic_loss.item():.4f} "
            f"entropy={entropy.item():.4f}"
        )

    def save_model(self, directory=None):
        """Save actor and critic weights to disk.

        @param directory: Optional directory path. Defaults to current working directory.
        """
        if directory is None:
            directory = os.getcwd()

        actor_path = os.path.join(directory, PPO_ACTOR_WEIGHTS_FILE)
        critic_path = os.path.join(directory, PPO_CRITIC_WEIGHTS_FILE)

        torch.save(self.actor.state_dict(), actor_path)
        torch.save(self.critic.state_dict(), critic_path)

        logger.write_to_main(f"PPO: Model weights saved to {actor_path} and {critic_path}")

    def load_model(self, directory=None):
        """Load actor and critic weights from disk if available.

        @param directory: Optional directory path. Defaults to current working directory.
        """
        if directory is None:
            directory = os.getcwd()

        actor_path = os.path.join(directory, PPO_ACTOR_WEIGHTS_FILE)
        critic_path = os.path.join(directory, PPO_CRITIC_WEIGHTS_FILE)

        if os.path.exists(actor_path) and os.path.exists(critic_path):
            self.actor.load_state_dict(torch.load(actor_path, weights_only=True))
            self.critic.load_state_dict(torch.load(critic_path, weights_only=True))
            logger.write_to_main(f"PPO: Model weights loaded from {actor_path} and {critic_path}")
        else:
            logger.write_to_main("PPO: No saved model weights found, starting from scratch")


class PPOEnvironment:
    """MDP environment wrapper for the PPO agent.

    Manages state transitions, reward computation, and action masking.
    Each episode builds one test sequence incrementally.
    """

    def __init__(self, fuzzing_requests, successful_request_keys, successful_endpoints,
                 successful_endpoints_with_method, api_paths=None):
        """Initialize the PPO environment.

        @param fuzzing_requests: FuzzingRequestCollection with all request objects.
        @param successful_request_keys: Set of "METHOD /endpoint" already covered.
        @param successful_endpoints: List of covered endpoint paths.
        @param successful_endpoints_with_method: List of dicts {"method":..., "endpoint":...}.
        @param api_paths: List of API dicts from organize_json() for CRUD type mapping.
        """
        self.fuzzing_requests = fuzzing_requests

        # Build CRUD type map from LLM classifications
        if api_paths is None:
            from utils.readJson import organize_json
            api_paths = organize_json()
        self.crud_type_map = build_crud_type_map(fuzzing_requests, api_paths)

        # Build dependency info
        dependency_types = build_dependency_types_list()

        # Initialize state extractor and action masker
        self.state_extractor = StateExtractor(
            fuzzing_requests, dependency_types, successful_request_keys, self.crud_type_map
        )
        self.action_masker = ActionMasker(fuzzing_requests, self.crud_type_map)

        self.state_dim = self.state_extractor.state_dim
        self.action_dim = self.action_masker.num_endpoints

        # Episode state (reset each episode)
        self.history = []
        self.available_produces = set()
        self.episode_endpoint_counts = {}
        self.episode_new_coverage_count = 0
        self.current_step = 0
        self.last_endpoint_index = -1

        # Global coverage tracking (shared across episodes)
        self._successful_request_keys = set(successful_request_keys)
        self._successful_endpoints = list(successful_endpoints)
        self._successful_endpoints_with_method = list(successful_endpoints_with_method)

        # Global success count per endpoint: "METHOD /path" -> count of 2XX renderings
        # After SUCCESS_REWARD_CAP (10) successes, R_status drops to 0 for that endpoint
        self._endpoint_success_counts = {}

    def reset(self):
        """Reset the environment for a new episode.

        Resets episode state and returns initial state vector.
        TLB management is handled by IncrementalEpisodeRenderer.start_episode().

        @return: Initial state numpy array of shape (state_dim,).
        """
        self.available_produces = set(runtime_preprocessing_producers)
        self.history = []
        self.episode_endpoint_counts = {}
        self.episode_new_coverage_count = 0
        self.current_step = 0
        self.last_endpoint_index = -1

        tlb_snapshot = get_tlb_snapshot()
        state = self.state_extractor.extract(
            history=self.history,
            tlb_snapshot=tlb_snapshot,
            current_step=0,
            max_steps=MAX_EPISODE_LENGTH,
            last_endpoint_index=-1,
            episode_new_coverage_count=0,
        )

        return state

    def step(self, action, step_result):
        """Transition to the next state after executing an action.

        @param action: int, endpoint index that was executed.
        @param step_result: StepResult from IncrementalEpisodeRenderer.

        @return: Next state numpy array of shape (state_dim,).
        """
        # Update episode state
        self.current_step += 1
        self.last_endpoint_index = action

        # Track endpoint occurrences within this episode
        self.episode_endpoint_counts[action] = self.episode_endpoint_counts.get(action, 0) + 1

        # Record visit for heat decay tracking (global state feature)
        self.state_extractor.record_visit(action)

        # Update available produces from the executed endpoint
        self.available_produces.update(step_result.produces)

        # Record in history
        self.history.append((
            step_result.status_code,
            step_result.is_valid,
            step_result.is_bug,
        ))

        # Update coverage if new endpoint was covered
        if step_result.is_new_coverage:
            self.episode_new_coverage_count += 1
            self._successful_request_keys.add(step_result.request_key)
            self.state_extractor.update_coverage([step_result.request_key])

            if step_result.endpoint not in self._successful_endpoints:
                self._successful_endpoints.append(step_result.endpoint)
            self._successful_endpoints_with_method.append({
                "method": step_result.method,
                "endpoint": step_result.endpoint,
            })

        tlb_snapshot = get_tlb_snapshot()
        state = self.state_extractor.extract(
            history=self.history,
            tlb_snapshot=tlb_snapshot,
            current_step=self.current_step,
            max_steps=MAX_EPISODE_LENGTH,
            last_endpoint_index=action,
            episode_new_coverage_count=self.episode_new_coverage_count,
        )

        return state

    def compute_reward(self, step_result):
        """Compute the step reward r(s_t, a_t) = w1*R_status + w2*R_cov + w3*R_vuln.

        For 2XX responses, only the first SUCCESS_REWARD_CAP successful renderings
        of each endpoint receive R_STATUS_2XX. After that, R_status drops to
        R_STATUS_2XX_CAPPED (=0), preventing the Agent from repeatedly exploiting
        known-good endpoints (Matthew effect countermeasure).

        @param step_result: StepResult from the renderer.

        @return: float reward value.
        """
        r_status = 0.0
        if step_result.status_code:
            code_int = int(step_result.status_code)
            if 200 <= code_int < 300:
                # Track success count per endpoint; cap reward after SUCCESS_REWARD_CAP
                endpoint_key = step_result.request_key
                current_count = self._endpoint_success_counts.get(endpoint_key, 0)
                if current_count < SUCCESS_REWARD_CAP:
                    r_status = R_STATUS_2XX
                    self._endpoint_success_counts[endpoint_key] = current_count + 1
                else:
                    r_status = R_STATUS_2XX_CAPPED
            elif 300 <= code_int < 400:
                r_status = R_STATUS_3XX
            elif 400 <= code_int < 500:
                r_status = R_STATUS_4XX
            elif 500 <= code_int < 600:
                r_status = 0.0  # handled by R_vuln
            else:
                r_status = -0.5  # timeout/error
        else:
            r_status = -0.5

        r_cov = R_COV_NEW_ENDPOINT if step_result.is_new_coverage else 0.0
        r_vuln = R_VULN_BUG if step_result.is_bug else 0.0

        reward = W_STATUS * r_status + W_COVERAGE * r_cov + W_VULN * r_vuln

        # Store computed reward in step_result for logging
        step_result.reward = reward

        return reward

    def get_action_mask(self):
        """Compute which actions are valid at the current step.

        @return: numpy boolean array of shape (action_dim,).
        """
        return self.action_masker.compute_mask(
            self.available_produces,
            self.episode_endpoint_counts,
            self.current_step,
        )

    def force_reset(self):
        """Force environment reinitialization after repeated failures.

        Resets episode state and updates coverage from current global tracking.
        """
        self.available_produces = set(runtime_preprocessing_producers)
        self.history = []
        self.episode_endpoint_counts = {}
        self.episode_new_coverage_count = 0
        self.current_step = 0
        self.last_endpoint_index = -1
        logger.write_to_main(f"{formatting.timestamp()}: PPO environment force reset")

    def get_successful_request_keys(self):
        """Return the current set of covered endpoint keys."""
        return self._successful_request_keys

    def get_successful_endpoints(self):
        """Return the current list of covered endpoint paths."""
        return self._successful_endpoints

    def get_successful_endpoints_with_method(self):
        """Return the current list of covered endpoint dicts with method."""
        return self._successful_endpoints_with_method