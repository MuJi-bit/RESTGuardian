"""State extraction and action masking for PPO-based sequence routing.

This module bridges the PPO agent's mathematical abstractions with the fuzzer's
concrete data structures. It provides:
- StateExtractor: converts fuzzer runtime state into numerical state vectors
- ActionMasker: computes which endpoints are valid actions at each step
"""

import numpy as np
from engine.core.ppo_config import (
    HISTORY_WINDOW_K,
    STATUS_CLASS_2XX, STATUS_CLASS_3XX, STATUS_CLASS_4XX,
    STATUS_CLASS_5XX, STATUS_CLASS_TIMEOUT,
    CRUD_ONEHOT_MAP, CRUD_ONEHOT_DIM,
    MAX_ENDPOINT_REPEAT, HEAT_DECAY_WINDOW,
)
from engine.core.tree import (
    _dependencies_satisfied_for_node,
    _get_request_consumes,
    _get_request_produces,
    runtime_request_dependencies,
    runtime_preprocessing_producers,
    count_path_parameters,
    _get_request_key, _normalize_method, _normalize_path,
)
import engine.dependencies as dependencies


def _classify_status_code(status_code):
    """Map HTTP status code to a class index for state encoding."""
    if not status_code:
        return STATUS_CLASS_TIMEOUT
    code_int = int(status_code)
    if 200 <= code_int < 300:
        return STATUS_CLASS_2XX
    if 300 <= code_int < 400:
        return STATUS_CLASS_3XX
    if 400 <= code_int < 500:
        return STATUS_CLASS_4XX
    if 500 <= code_int < 600:
        return STATUS_CLASS_5XX
    return STATUS_CLASS_TIMEOUT


def _get_crud_type_for_endpoint(endpoint_index, crud_type_map):
    """Get the CRUD type (C/R/U/D) for a given endpoint index."""
    return crud_type_map.get(endpoint_index, "R")


class StateExtractor:
    """Extracts the MDP state vector s_t = <H_t, V_t, C_t> from fuzzer runtime data.

    State encoding dimensions:
    - H_t: k*3 = 24 (status history window)
    - V_t: len(dependency_types) + 1 (variable pool)
    - C_t: 2N + 2 (N coverage flags + N visit heat values + 2 totals)
    - Progress: 2 (current_step, remaining_steps)
    - Context: CRUD_ONEHOT_DIM + 1 (last endpoint info)
    Total: ~60 + 2N

    Visit heat decay:
    heat[i] = max(0, 1.0 - (global_step - last_visit_step[i]) / HEAT_DECAY_WINDOW)
    Recent visits have heat close to 1.0, old visits decay to 0.
    This gives the Agent a global sense of which endpoints have been recently
    over-explored vs. under-explored, counteracting the Matthew effect.
    """

    def __init__(self, fuzzing_requests, dependency_types, successful_request_keys, crud_type_map):
        """Initialize with fixed-size mappings.

        @param fuzzing_requests: FuzzingRequestCollection with all request objects.
        @param dependency_types: List of all known dependency variable type strings.
        @param successful_request_keys: Initial set of "METHOD /endpoint" strings.
        @param crud_type_map: Dict mapping endpoint_index -> CRUD type string.
        """
        self.num_endpoints = fuzzing_requests.size
        self.dependency_types = list(dependency_types)
        self.dep_type_to_idx = {t: i for i, t in enumerate(self.dependency_types)}
        self.crud_type_map = crud_type_map

        # Pre-compute endpoint index -> request key mapping
        self.endpoint_keys = []
        for req in fuzzing_requests.requests:
            key = _get_request_key(req.method, req.endpoint_no_dynamic_objects)
            self.endpoint_keys.append(key)

        # Compute state dimension
        self.history_dim = HISTORY_WINDOW_K * 3
        self.variable_dim = len(self.dependency_types) + 1
        self.coverage_dim = self.num_endpoints * 2 + 2  # N coverage flags + N heat values + 2 totals
        self.progress_dim = 2
        self.context_dim = CRUD_ONEHOT_DIM + 1
        self.state_dim = self.history_dim + self.variable_dim + self.coverage_dim + self.progress_dim + self.context_dim

        # Initialize coverage tracking
        self._global_coverage = set(successful_request_keys)

        # Initialize visit heat tracking: last_visit_step[i] = global step when endpoint i was last visited
        self._last_visit_step = np.full(self.num_endpoints, -1.0, dtype=np.float32)
        self._global_step_counter = 0

    def record_visit(self, endpoint_index):
        """Record that an endpoint was visited at the current global step.

        @param endpoint_index: Index of the endpoint that was just executed.
        """
        self._last_visit_step[endpoint_index] = float(self._global_step_counter)
        self._global_step_counter += 1

    def extract(self, history, tlb_snapshot, current_step, max_steps,
                last_endpoint_index, episode_new_coverage_count):
        """Build the full state vector from current runtime data.

        @param history: List of (status_code, is_valid, is_bug) tuples for recent requests.
        @param tlb_snapshot: Dict of current TLB variable values (type -> value).
        @param current_step: Current step number in the episode.
        @param max_steps: Maximum episode length.
        @param last_endpoint_index: Index of the last executed endpoint (-1 if none).
        @param episode_new_coverage_count: Number of new coverage hits this episode.

        @return: numpy array of shape (state_dim,).
        """
        state = np.zeros(self.state_dim, dtype=np.float32)

        # --- H_t: status code history ---
        offset = 0
        recent = history[-HISTORY_WINDOW_K:] if history else []
        for i, (status_code, is_valid, is_bug) in enumerate(recent):
            state[offset + i * 3] = _classify_status_code(status_code) / 4.0
            state[offset + i * 3 + 1] = float(is_valid)
            state[offset + i * 3 + 2] = float(is_bug)
        offset += self.history_dim

        # --- V_t: variable pool state ---
        available_count = 0
        for dep_type, idx in self.dep_type_to_idx.items():
            val = tlb_snapshot.get(dep_type)
            if val is not None and val != '' and val != 'None':
                state[offset + idx] = 1.0
                available_count += 1
        state[offset + len(self.dependency_types)] = float(available_count) / max(len(self.dependency_types), 1)
        offset += self.variable_dim

        # --- C_t: coverage map + visit heat ---
        # First N slots: coverage flags (1 if covered, 0 if not)
        for i, key in enumerate(self.endpoint_keys):
            request_key_str = f"{key[0]} {key[1]}"
            if request_key_str in self._global_coverage:
                state[offset + i] = 1.0
        offset += self.num_endpoints

        # Second N slots: visit heat decay values
        # heat[i] = max(0, 1.0 - (global_step - last_visit_step[i]) / HEAT_DECAY_WINDOW)
        # Never-visited endpoints have last_visit_step = -1, heat = 0
        for i in range(self.num_endpoints):
            if self._last_visit_step[i] >= 0:
                elapsed = self._global_step_counter - self._last_visit_step[i]
                heat = max(0.0, 1.0 - elapsed / HEAT_DECAY_WINDOW)
                state[offset + i] = heat
        offset += self.num_endpoints

        # Coverage totals
        state[offset] = float(len(self._global_coverage)) / max(self.num_endpoints, 1)
        state[offset + 1] = float(episode_new_coverage_count) / max(self.num_endpoints, 1)
        offset += 2

        # --- Progress ---
        state[offset] = float(current_step) / max(max_steps, 1)
        state[offset + 1] = float(max_steps - current_step) / max(max_steps, 1)
        offset += self.progress_dim

        # --- Context: last endpoint CRUD type ---
        if last_endpoint_index >= 0:
            crud_type = _get_crud_type_for_endpoint(last_endpoint_index, self.crud_type_map)
            crud_idx = CRUD_ONEHOT_MAP.get(crud_type, 1)
            state[offset + crud_idx] = 1.0
        offset += self.context_dim

        return state

    def update_coverage(self, new_request_keys):
        """Add newly covered endpoint keys to the global coverage set."""
        self._global_coverage.update(new_request_keys)

    def get_coverage_set(self):
        """Return the current global coverage set."""
        return set(self._global_coverage)


class ActionMasker:
    """Computes action masks M(s_t) indicating which endpoints are valid choices.

    A valid action requires:
    1. Endpoint's consumes are satisfied by available_produces
    2. Endpoint has not exceeded MAX_ENDPOINT_REPEAT occurrences in current episode
    3. Path parameter count constraint is reasonable
    """

    def __init__(self, fuzzing_requests, crud_type_map):
        """Initialize with endpoint metadata.

        @param fuzzing_requests: FuzzingRequestCollection.
        @param crud_type_map: Dict mapping endpoint_index -> CRUD type string.
        """
        self.num_endpoints = fuzzing_requests.size
        self.crud_type_map = crud_type_map

        # Pre-compute per-endpoint dependency info
        self.endpoint_consumes = []
        self.endpoint_produces = []
        self.endpoint_keys = []
        self.endpoint_path_param_counts = []

        for req in fuzzing_requests.requests:
            key = _get_request_key(req.method, req.endpoint_no_dynamic_objects)
            self.endpoint_keys.append(key)

            dep_info = runtime_request_dependencies.get(key, {"consumes": set(), "produces": set()})
            self.endpoint_consumes.append(dep_info.get("consumes", set()))
            self.endpoint_produces.append(dep_info.get("produces", set()))
            self.endpoint_path_param_counts.append(count_path_parameters(req.endpoint_no_dynamic_objects))

    def compute_mask(self, available_produces, episode_endpoint_counts, current_step):
        """Compute which actions are valid given the current dependency state.

        @param available_produces: Set of dependency variable types currently available.
        @param episode_endpoint_counts: Dict of endpoint_index -> count in current episode.
        @param current_step: Current step in the episode (0-indexed).

        @return: numpy boolean array of shape (num_endpoints,).
        """
        mask = np.zeros(self.num_endpoints, dtype=bool)

        for i in range(self.num_endpoints):
            # Check 1: dependency satisfaction
            consumes = self.endpoint_consumes[i]
            if consumes and not consumes.issubset(available_produces):
                continue

            # Check 2: repetition limit
            if episode_endpoint_counts.get(i, 0) >= MAX_ENDPOINT_REPEAT:
                continue

            # Check 3: first endpoint should have 0 path parameters (no unresolved deps)
            if current_step == 0 and self.endpoint_path_param_counts[i] > 0:
                # Allow if dependencies are satisfied even for first step
                if not consumes.issubset(runtime_preprocessing_producers):
                    continue

            mask[i] = True

        return mask

    def get_produces_for_endpoint(self, endpoint_index):
        """Return the set of dependency types produced by an endpoint."""
        return self.endpoint_produces[endpoint_index]

    def get_consumes_for_endpoint(self, endpoint_index):
        """Return the set of dependency types consumed by an endpoint."""
        return self.endpoint_consumes[endpoint_index]

    def get_endpoint_key(self, endpoint_index):
        """Return the (method, path) key for an endpoint."""
        return self.endpoint_keys[endpoint_index]


def build_crud_type_map(fuzzing_requests, api_paths):
    """Build a mapping from endpoint index to CRUD type.

    Uses LLM-classified tags from api_paths to determine CRUD type.
    Falls back to method-based heuristic if tags are unavailable.

    @param fuzzing_requests: FuzzingRequestCollection.
    @param api_paths: List of dicts from organize_json() with 'method', 'path', 'crud_type' fields.

    @return: Dict mapping endpoint_index -> CRUD type string (C/R/U/D/Login/Logout).
    """
    crud_type_map = {}

    # Build a lookup from (method, normalized_path) -> crud_type
    api_lookup = {}
    for api in api_paths:
        method = (api.get("method", "")).upper()
        path = api.get("path", "")
        crud_type = api.get("crud_type", "")
        key = (_normalize_method(method), _normalize_path(path))
        api_lookup[key] = crud_type

    # Match each fuzzing request to its CRUD type
    for i, req in enumerate(fuzzing_requests.requests):
        key = _get_request_key(req.method, req.endpoint_no_dynamic_objects)
        crud_type = api_lookup.get(key, "")

        # Fallback: infer from HTTP method
        if not crud_type:
            method = req.method.upper()
            if method == "POST":
                crud_type = "C"
            elif method == "GET":
                crud_type = "R"
            elif method == "PUT" or method == "PATCH":
                crud_type = "U"
            elif method == "DELETE":
                crud_type = "D"
            else:
                crud_type = "R"

        crud_type_map[i] = crud_type

    return crud_type_map


def build_dependency_types_list():
    """Collect all known dependency variable types from runtime_request_dependencies.

    @return: Sorted list of unique dependency variable type strings.
    """
    all_types = set()
    for dep_info in runtime_request_dependencies.values():
        all_types.update(dep_info.get("consumes", set()))
        all_types.update(dep_info.get("produces", set()))
    all_types.update(runtime_preprocessing_producers)
    return sorted(all_types)


def get_tlb_snapshot():
    """Capture current TLB state as a dict.

    @return: Dict mapping dependency variable type -> current value.
    """
    snapshot = {}
    for dep_type in dependencies.tlb:
        val = dependencies.get_variable(dep_type)
        snapshot[dep_type] = val
    return snapshot