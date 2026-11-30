"""PPO-based sequence routing module configuration constants."""

# ===== PPO Core Hyperparameters =====
PPO_CLIP_EPSILON = 0.2          # Clip threshold for PPO surrogate objective
PPO_GAE_LAMBDA = 0.95           # GAE lambda for advantage estimation
PPO_GAMMA = 0.99                # Discount factor
PPO_LEARNING_RATE = 3e-4        # Adam optimizer learning rate
PPO_EPOCHS_PER_UPDATE = 4       # Number of gradient epochs per policy update
PPO_MIN_EPISODES_FOR_UPDATE = 8 # Minimum episodes collected before policy update
PPO_BATCH_SIZE = 64             # Mini-batch size for PPO gradient updates
PPO_MAX_GRAD_NORM = 0.5         # Gradient clipping max norm
PPO_ENTROPY_COEFF = 0.01        # Entropy bonus coefficient
PPO_KL_EARLY_STOP = 0.015       # KL divergence threshold for early stopping updates

# ===== Episode Parameters =====
MAX_EPISODE_LENGTH = 10                # Maximum steps per PPO episode
HISTORY_WINDOW_K = 8                   # Status code history window size
CONSECUTIVE_FAILURE_TERMINATION = 3    # Terminate episode after N consecutive failures
MAX_ENDPOINT_REPEAT = 3                # Same endpoint can appear max N times in one episode
MAX_CONSECUTIVE_EMPTY_EPISODES = 5     # Force reset after N empty episodes

# ===== Reward Engineering =====
# r(s_t, a_t) = W_STATUS * R_status + W_COVERAGE * R_cov + W_VULN * R_vuln
W_STATUS = 1.0
W_COVERAGE = 2.0
W_VULN = 5.0

# R_status: status code reward values
# 对于2XX，只有端点成功渲染次数 < SUCCESS_REWARD_CAP 时才给奖励
# 超过阈值后 R_status=0，防止Agent反复执行已知成功端点
R_STATUS_2XX = 0.2           # 有效奖励（成功渲染次数未超上限）
R_STATUS_2XX_CAPPED = 0.0    # 成功渲染次数超上限后不再奖励
R_STATUS_3XX = 0.3
R_STATUS_4XX = -0.2
R_STATUS_5XX = 0.0           # handled separately by R_vuln
R_STATUS_TIMEOUT = -0.5

# 成功渲染奖励上限：每个端点只奖励前N次成功渲染
SUCCESS_REWARD_CAP = 10

# R_cov: coverage reward
R_COV_NEW_ENDPOINT = 2.0   # first-time endpoint coverage

# R_vuln: vulnerability discovery reward
R_VULN_BUG = 5.0           # 5XX or security invariant violation

# Episode-level terminal rewards
R_EPISODE_FULL_COVERAGE_BONUS = 3.0
R_EPISODE_ALL_FAIL_PENALTY = -1.0

# ===== Network Architecture =====
ACTOR_HIDDEN_DIMS = [256, 128]
CRITIC_HIDDEN_DIMS = [256, 128]

# ===== Exploration & Fallback =====
FALLBACK_RANDOM_PROB = 0.1     # 10% chance of random valid action for safety
ENTROPY_MIN_THRESHOLD = 0.3   # If policy entropy drops below this, boost exploration

# ===== Model Persistence =====
MODEL_SAVE_INTERVAL = 50      # Save model weights every N episodes
PPO_ACTOR_WEIGHTS_FILE = "ppo_actor_weights.pt"
PPO_CRITIC_WEIGHTS_FILE = "ppo_critic_weights.pt"

# ===== State Encoding Constants =====
STATUS_CLASS_2XX = 0
STATUS_CLASS_3XX = 1
STATUS_CLASS_4XX = 2
STATUS_CLASS_5XX = 3
STATUS_CLASS_TIMEOUT = 4

CRUD_ONEHOT_MAP = {"C": 0, "R": 1, "U": 2, "D": 3}
CRUD_ONEHOT_DIM = 4

# ===== C_t Enhancement: Visit Heat Decay =====
# heat[i] = max(0, 1.0 - (current_global_step - last_visit_step[i]) / HEAT_DECAY_WINDOW)
HEAT_DECAY_WINDOW = 20        # After this many global steps without visiting, heat drops to 0