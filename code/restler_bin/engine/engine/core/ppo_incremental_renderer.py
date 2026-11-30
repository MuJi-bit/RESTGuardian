"""Incremental request renderer for PPO online step-by-step sequence building.

This module renders one request at a time within a PPO episode, bypassing
the Sequence.render() prefix re-rendering pipeline. Instead, it directly
calls Request.render_current() and Sequence.send_rendered_request() to
maintain full control over the TLB state across episode steps.

Why not use Sequence.render():
  Sequence.render()'s render_prefix() calls dependencies.reset_tlb() (line 470
  in sequences.py), which would destroy the accumulated dynamic variable state
  from previous episode steps. The incremental renderer avoids this by rendering
  each request independently while preserving the TLB.
"""

import copy

import engine.core.sequences as sequences
import engine.core.request_utilities as request_utilities
import engine.dependencies as dependencies
from engine.core.fuzzing_monitor import Monitor
from engine.core.requests import GrammarRequestCollection
from engine.bug_bucketing import BugBuckets
from engine.core.ppo_trajectory import StepResult
from engine.core.tree import _get_request_key, _normalize_method, _normalize_path, runtime_request_dependencies
from restler_settings import Settings
from engine.core.async_request_utilities import try_async_poll
from utils.logger import raw_network_logging as RAW_LOGGING
import utils.logger as logger
import utils.formatting as formatting


class IncrementalEpisodeRenderer:
    """Renders requests one-at-a-time within a PPO episode.

    Manages the dependency TLB state across steps, so each new request
    can use dynamic variables produced by earlier requests in the same episode.
    """

    def __init__(self, fuzzing_requests, candidate_values_pool):
        """Initialize the renderer.

        @param fuzzing_requests: FuzzingRequestCollection with all request objects.
        @param candidate_values_pool: CandidateValuesPool for rendering parameter values.
        """
        self.fuzzing_requests = fuzzing_requests
        self.candidate_values_pool = candidate_values_pool
        self.episode_request_list = []
        self.episode_sent_data = []

        # Coverage set for determining new coverage
        self._coverage_set = set()

        # Pre-build endpoint index -> Request object mapping
        self._endpoint_index_to_request = {}
        self._endpoint_index_to_key = {}
        for i, req in enumerate(fuzzing_requests.requests):
            self._endpoint_index_to_request[i] = req
            key = _get_request_key(req.method, req.endpoint_no_dynamic_objects)
            self._endpoint_index_to_key[i] = key

    def start_episode(self):
        """Prepare for a new episode: reset TLB and clear accumulated state."""
        dependencies.reset_tlb()
        dependencies.start_saving_local_dyn_objects()
        self.episode_request_list = []
        self.episode_sent_data = []

        RAW_LOGGING("PPO episode rendering started\n")

    def render_step(self, endpoint_index, lock=None):
        """Render and send a single request corresponding to the chosen endpoint.

        This is the core step method for online PPO sequence construction:
        1. Find the Request object for the chosen endpoint
        2. Render it using Request.render_current()
        3. Resolve dependencies (replace TLB placeholders with actual values)
        4. Send the request via request_utilities.send_request_data()
        5. Parse the response and update the TLB if valid
        6. Return a StepResult with all relevant information

        @param endpoint_index: int, the endpoint index chosen by the PPO agent.
        @param lock: Optional thread lock for concurrent access.

        @return: StepResult object with status_code, is_valid, is_new_coverage, is_bug, etc.
        """
        req = self._endpoint_index_to_request.get(endpoint_index)
        if req is None:
            logger.write_to_main(
                f"{formatting.timestamp()}: PPO render_step: No request found for endpoint index {endpoint_index}"
            )
            return StepResult(is_valid=False, is_bug=False)

        key = self._endpoint_index_to_key[endpoint_index]
        endpoint = _normalize_path(req.endpoint_no_dynamic_objects)
        method = _normalize_method(req.method)
        request_key = f"{method} {endpoint}"

        # Copy the request to avoid mutating the original
        req_copy = copy.copy(req)
        req_copy._current_combination_id = 0

        # Pre-compute dependency info (needed in both try and except)
        dep_info = runtime_request_dependencies.get(key, {"consumes": set(), "produces": set()})
        consumes = dep_info.get("consumes", set())
        produces = dep_info.get("produces", set())

        try:
            # Step 1: Render the request data (fills fuzzable values)
            rendered_data, parser, tracked_parameters, writer_variables, replay_blocks = \
                req_copy.render_current(self.candidate_values_pool)

            # Step 2: Resolve dependencies (replace placeholders with TLB values)
            if not Settings().ignore_dependencies:
                rendered_data = self._resolve_dependencies(rendered_data)

            # Step 3: Send the request (send_request_data handles auth token internally)
            response = request_utilities.send_request_data(rendered_data)

            # Step 5: Process the response
            status_code = response.status_code if response else None
            has_valid_code = response.has_valid_code() if response else False
            has_bug_code = response.has_bug_code() if response else False

            # Determine coverage: is this endpoint newly covered?
            is_new_coverage = request_key not in self._coverage_set

            # Step 6: Update TLB if valid response (store writer variables)
            if has_valid_code and writer_variables:
                for name, val in writer_variables.items():
                    dependencies.set_variable(name, val)

            # Step 7: Handle async polling
            req_async_wait = Settings().get_max_async_resource_creation_time(req_copy.request_id)
            responses_to_parse, resource_error, async_waited = try_async_poll(
                rendered_data, response, req_async_wait,
                poll_delete_status=Settings().wait_for_async_delete_completion
            )

            # Step 8: Call response parser if available
            parser_exception = False
            if parser and responses_to_parse:
                parser_exception = not request_utilities.call_response_parser(
                    parser, None, request=req_copy, responses=responses_to_parse
                )

            # Bug detection
            if has_bug_code:
                BugBuckets.Instance().update_bug_buckets(
                    sequences.Sequence([req_copy]), status_code, reproduce=False, lock=lock
                )

            # Store sent data for the episode
            self.episode_sent_data.append(
                sequences.SentRequestData(
                    req_copy.method_endpoint_hex_definition,
                    rendered_data, parser, response,
                    producer_timing_delay=Settings().get_producer_timing_delay(req_copy.request_id),
                    max_async_wait_time=req_async_wait,
                    replay_blocks=replay_blocks
                )
            )
            self.episode_request_list.append(req_copy)

            step_result = StepResult(
                status_code=status_code,
                endpoint=endpoint,
                method=method,
                request_key=request_key,
                is_valid=has_valid_code,
                is_new_coverage=is_new_coverage,
                is_bug=has_bug_code or parser_exception or resource_error,
                produces=produces,
                consumes=consumes,
                response=response,
                request_obj=req_copy,
            )

            # Log the step
            logger.write_to_main(
                f"{formatting.timestamp()}: PPO step: {method} {endpoint} "
                f"status={status_code} valid={has_valid_code} "
                f"new_coverage={is_new_coverage} bug={has_bug_code}"
            )

            return step_result

        except Exception as e:
            logger.write_to_main(
                f"{formatting.timestamp()}: PPO render_step exception: {e}"
            )
            return StepResult(
                endpoint=endpoint,
                method=method,
                request_key=request_key,
                is_valid=False,
                consumes=consumes,
                produces=produces,
                request_obj=req_copy,
            )

    def end_episode(self):
        """Clean up at end of episode: release saved dynamic objects."""
        dependencies.stop_saving_local_dyn_objects(reset=True)
        dependencies.clear_saved_local_dyn_objects()

        RAW_LOGGING("PPO episode rendering ended\n")

    def get_episode_sequence(self):
        """Return the completed sequence of request objects from this episode.

        @return: List of Request objects, or empty list if no steps were taken.
        """
        return self.episode_request_list

    def _resolve_dependencies(self, data):
        """Resolve dependency placeholders in rendered request data.

        Replaces _READER_DELIM_type_READER_DELIM placeholders with actual
        values from the TLB. This is equivalent to Sequence.resolve_dependencies()
        but operates on a single request's data.

        @param data: Rendered request string or list of strings.
        @return: Data with dependency placeholders substituted.
        """
        if isinstance(data, list):
            for idx, val in enumerate(data):
                if dependencies.RDELIM in val:
                    var_name = str(val).replace(dependencies.RDELIM, '')
                    resolved_val = dependencies.get_variable(var_name)
                    data[idx] = resolved_val
                    if data[idx] == 'None' or data[idx] is None:
                        RAW_LOGGING(f'Dynamic object {var_name} is set to None!')
            return data
        else:
            data = str(data).split(dependencies.RDELIM)
            for i in range(1, len(data), 2):
                var_name = data[i]
                data[i] = dependencies.get_variable(var_name)
                if data[i] == 'None' or data[i] is None:
                    RAW_LOGGING(f'Dynamic object {var_name} is set to None!')
            return "".join(data)