"""Trajectory buffer and GAE computation for PPO policy updates.

Stores collected (s_t, a_t, r_t, s_{t+1}, mask_t, log_prob_t, value_t, done_t)
transitions from episodes and computes Generalized Advantage Estimation (GAE)
for PPO clipped objective updates.
"""

import numpy as np
import torch
from engine.core.ppo_config import PPO_GAMMA, PPO_GAE_LAMBDA, PPO_BATCH_SIZE


class TrajectoryBuffer:
    """On-policy trajectory buffer for PPO.

    Collects transitions from multiple episodes, computes GAE advantages,
    and provides randomized mini-batches for policy updates.
    """

    def __init__(self, gamma=PPO_GAMMA, gae_lambda=PPO_GAE_LAMBDA):
        self.gamma = gamma
        self.gae_lambda = gae_lambda

        self.states = []
        self.actions = []
        self.rewards = []
        self.next_states = []
        self.masks = []
        self.log_probs = []
        self.values = []
        self.dones = []

    def add(self, state, action, reward, next_state, mask, log_prob, value, done):
        """Add a single transition to the buffer.

        @param state: numpy array, state vector at step t.
        @param action: int, endpoint index chosen at step t.
        @param reward: float, reward received at step t.
        @param next_state: numpy array, state vector at step t+1.
        @param mask: numpy boolean array, action mask at step t.
        @param log_prob: float, log probability of action under current policy.
        @param value: float, V(s_t) estimate from critic.
        @param done: bool, whether episode terminated at this step.
        """
        self.states.append(state)
        self.actions.append(action)
        self.rewards.append(reward)
        self.next_states.append(next_state)
        self.masks.append(mask)
        self.log_probs.append(log_prob)
        self.values.append(value)
        self.dones.append(done)

    @property
    def size(self):
        """Return the number of stored transitions."""
        return len(self.states)

    def compute_advantages(self):
        """Compute GAE advantages and returns for all stored transitions.

        GAE: A_t = sum_{l=0}^{T-t-1} (gamma * lambda)^l * delta_{t+l}
        where delta_t = r_t + gamma * V(s_{t+1}) * (1 - done_t) - V(s_t)

        Returns: advantages (numpy array), returns (numpy array).
        """
        if self.size == 0:
            return np.array([]), np.array([])

        rewards = np.array(self.rewards, dtype=np.float32)
        values = np.array(self.values, dtype=np.float32)
        dones = np.array(self.dones, dtype=np.float32)

        # Compute next values: use V(s_{t+1}) from stored values, or 0 for terminal
        next_values = np.zeros_like(values)
        for i in range(len(values)):
            if not dones[i] and i + 1 < len(values):
                next_values[i] = values[i + 1]
            elif dones[i]:
                next_values[i] = 0.0

        deltas = rewards + self.gamma * next_values * (1.0 - dones) - values

        # Compute GAE advantages backward
        advantages = np.zeros_like(rewards)
        gae = 0.0
        for i in reversed(range(len(rewards))):
            gae = deltas[i] + self.gamma * self.gae_lambda * (1.0 - dones[i]) * gae
            advantages[i] = gae

        returns = advantages + values

        # Normalize advantages for stable training
        if len(advantages) > 1:
            adv_mean = advantages.mean()
            adv_std = advantages.std()
            if adv_std > 1e-8:
                advantages = (advantages - adv_mean) / adv_std

        return advantages, returns

    def get_tensors(self):
        """Convert buffer contents to PyTorch tensors for PPO update.

        @return: Dict with 'states', 'actions', 'old_log_probs', 'advantages',
                 'returns', 'masks' as torch tensors.
        """
        advantages, returns = self.compute_advantages()

        states_np = np.array(self.states, dtype=np.float32)
        actions_np = np.array(self.actions, dtype=np.int64)
        old_log_probs_np = np.array(self.log_probs, dtype=np.float32)
        masks_np = np.array(self.masks, dtype=np.float32)

        return {
            'states': torch.from_numpy(states_np),
            'actions': torch.from_numpy(actions_np),
            'old_log_probs': torch.from_numpy(old_log_probs_np),
            'advantages': torch.from_numpy(advantages),
            'returns': torch.from_numpy(returns),
            'masks': torch.from_numpy(masks_np),
        }

    def get_batch(self, batch_size=PPO_BATCH_SIZE):
        """Get a randomized mini-batch of transitions as tensors.

        @param batch_size: Number of transitions in the mini-batch.
        @return: Dict with tensor batches, or None if buffer is too small.
        """
        if self.size < batch_size:
            return self.get_tensors()

        indices = np.random.choice(self.size, size=batch_size, replace=False)

        advantages, returns = self.compute_advantages()

        states_np = np.array(self.states, dtype=np.float32)[indices]
        actions_np = np.array(self.actions, dtype=np.int64)[indices]
        old_log_probs_np = np.array(self.log_probs, dtype=np.float32)[indices]
        advantages_np = advantages[indices]
        returns_np = returns[indices]
        masks_np = np.array(self.masks, dtype=np.float32)[indices]

        return {
            'states': torch.from_numpy(states_np),
            'actions': torch.from_numpy(actions_np),
            'old_log_probs': torch.from_numpy(old_log_probs_np),
            'advantages': torch.from_numpy(advantages_np),
            'returns': torch.from_numpy(returns_np),
            'masks': torch.from_numpy(masks_np),
        }

    def clear(self):
        """Clear all stored transitions after a policy update."""
        self.states.clear()
        self.actions.clear()
        self.rewards.clear()
        self.next_states.clear()
        self.masks.clear()
        self.log_probs.clear()
        self.values.clear()
        self.dones.clear()


class EpisodeResult:
    """Stores the outcome of a single PPO episode for reporting and coverage tracking."""

    def __init__(self):
        self.steps = []
        self.successful_steps = 0
        self.total_steps = 0
        self.new_coverage_values = set()
        self.new_coverage_count = 0
        self.total_reward = 0.0
        self.bug_detected = False

    def add_step(self, step_result):
        """Record a single step result.

        @param step_result: StepResult object from IncrementalEpisodeRenderer.
        """
        self.steps.append(step_result)
        self.total_steps += 1
        self.total_reward += step_result.reward

        if step_result.is_valid:
            self.successful_steps += 1

        if step_result.is_new_coverage:
            self.new_coverage_values.add(step_result.request_key)
            self.new_coverage_count += 1

        if step_result.is_bug:
            self.bug_detected = True


class StepResult:
    """Stores the outcome of a single request rendering step within an episode."""

    def __init__(self, status_code=None, endpoint=None, method=None,
                 request_key=None, is_valid=False, is_new_coverage=False,
                 is_bug=False, produces=None, consumes=None, reward=0.0,
                 response=None, request_obj=None):
        """Initialize step result.

        @param status_code: HTTP status code string (e.g., "200", "404").
        @param endpoint: Endpoint path string.
        @param method: HTTP method string.
        @param request_key: "METHOD /endpoint" string for coverage tracking.
        @param is_valid: True if 2XX status code.
        @param is_new_coverage: True if this endpoint was first-time covered.
        @param is_bug: True if 5XX or security invariant violation detected.
        @param produces: Set of dependency types produced by this endpoint.
        @param consumes: Set of dependency types consumed by this endpoint.
        @param reward: Computed reward for this step.
        @param response: HttpResponse object from the server.
        @param request_obj: The Request object that was rendered.
        """
        self.status_code = status_code
        self.endpoint = endpoint
        self.method = method
        self.request_key = request_key
        self.is_valid = is_valid
        self.is_new_coverage = is_new_coverage
        self.is_bug = is_bug
        self.produces = produces or set()
        self.consumes = consumes or set()
        self.reward = reward
        self.response = response
        self.request_obj = request_obj