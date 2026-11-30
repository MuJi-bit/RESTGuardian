# Copyright (c) Microsoft Corporation.
# Licensed under the MIT License.

"""Implements logic for resource existence information leakage violations."""
from __future__ import print_function

from checkers.checker_base import *

import copy
import random
import re
import uuid

import engine.dependencies as dependencies
import engine.core.sequences as sequences
import engine.primitives as primitives
from engine.bug_bucketing import BugBuckets
from engine.core import request_utilities

class ResourceExistenceChecker(CheckerBase):
    """Checker for resource existence information leakage violations."""

    def __init__(self, req_collection, fuzzing_requests):
        CheckerBase.__init__(self, req_collection, fuzzing_requests, False)
        # Only endpoints whose path carries at least two dynamic objects are in scope.
        self._min_path_dynamic_objects = 2

    def apply(self, rendered_sequence, lock):
        """Apply the resource existence check to the last request in a sequence."""
        if not rendered_sequence.valid:
            return

        self._sequence = rendered_sequence.sequence
        self._lock = lock

        # The check compares two replays of the last request, so at least one
        # prefix request must exist to produce the dynamic objects first.
        if len(self._sequence.requests) < 2:
            return

        shadow_token = self._get_shadow_token()
        if not shadow_token:
            self._checker_log.checker_print(
                "ResourceExistenceChecker skipped: shadow token is not configured."
            )
            return

        last_request = self._sequence.last_request
        if last_request.method.upper() == "POST":
            return

        # Only count dynamic objects that appear in the URL path. Body/query
        # consumers are not part of this existence test.
        path_dependencies = self._get_path_dependencies_in_order(last_request)
        if len(path_dependencies) < self._min_path_dynamic_objects:
            return

        # Replay still needs every consumed producer value, not only the path ones.
        producer_values = self._get_current_dependency_values(last_request)
        if producer_values is None:
            return

        target_param = path_dependencies[-1]
        if target_param not in producer_values:
            self._checker_log.checker_print(
                "ResourceExistenceChecker skipped: last path parameter has no produced value."
            )
            return

        self._checker_log.checker_print(
            "\nResourceExistenceChecker triggered on: "
            f"{last_request.method} {last_request.endpoint}"
        )
        self._checker_log.checker_print(
            f"Path dependency order: {path_dependencies}; target={target_param}"
        )

        # Re-create the original prefix once so both probe requests run against
        # the same parent resource state.
        prefix_seq = self._execute_start_of_sequence()

        # Replay 1: same producer values, but with a different user token.
        response_real, data_real, parser_real = self._replay_request_with_shadow_token(
            last_request, producer_values, shadow_token
        )

        # Replay 2: same different user token, but randomize only the final path
        # parameter to test whether the server distinguishes existing/non-existing resources.
        fake_values = producer_values.copy()
        fake_values[target_param] = self._generate_fake_value(producer_values[target_param])
        self._checker_log.checker_print(
            f"Test 2: replacing last path parameter '{target_param}' "
            f"with '{fake_values[target_param]}'"
        )

        response_fake, data_fake, parser_fake = self._replay_request_with_shadow_token(
            last_request, fake_values, shadow_token
        )

        # The user-defined oracle is exact status-code equality.
        if not self._status_codes_match(response_real, response_fake):
            self._checker_log.checker_print(
                "Check failed: replay status codes are different."
            )
            self._report_bug(
                prefix_seq,
                last_request,
                target_param,
                response_real,
                data_real,
                parser_real,
                response_fake,
                data_fake,
                parser_fake,
            )
        else:
            self._checker_log.checker_print(
                "Check passed: replay status codes are consistent."
            )

    def _get_shadow_token(self):
        shadow_token = getattr(request_utilities, "latest_shadow_token_value", None)
        if shadow_token and shadow_token != request_utilities.NO_SHADOW_TOKEN_SPECIFIED:
            return shadow_token

        def safe_get_dict(obj):
            if isinstance(obj, dict):
                return obj
            if hasattr(obj, '__dict__'):
                return vars(obj)
            return {}

        def get_nested(d, key):
            if key in d:
                return d[key]
            if 'values' in d and isinstance(d['values'], dict) and key in d['values']:
                return d['values'][key]
            return None

        try:
            custom_mutations = self._req_collection.candidate_values_pool.candidate_values
            shadow_values_top = safe_get_dict(custom_mutations.get(primitives.SHADOW_VALUES, {}))
            shadow_payload = safe_get_dict(shadow_values_top.get(primitives.CUSTOM_PAYLOAD, {}))
            shadow_token = get_nested(shadow_payload, 'static_oauth_token')
            if isinstance(shadow_token, str) and shadow_token.strip():
                return shadow_token if shadow_token.endswith("\r\n") else shadow_token + "\r\n"
        except Exception as error:
            self._checker_log.checker_print(
                f"ResourceExistenceChecker shadow token lookup failed: {type(error).__name__} - {error}"
            )

        return None
    
    def _get_current_dependency_values(self, request):
        if not request.consumes:
            return {}

        dependency_values = {}
        for var_name in request.consumes:
            value = dependencies.get_variable(var_name)
            if value is None:
                self._checker_log.checker_print(
                    f"ResourceExistenceChecker skipped: dependency '{var_name}' is missing."
                )
                return None
            dependency_values[var_name] = value
        return dependency_values

    def _get_path_dependencies_in_order(self, request):
        request_copy = copy.copy(request)
        request_copy._current_combination_id = 0

        try:
            rendered_data, _, _, _, _ = request_copy.render_current(
                self._req_collection.candidate_values_pool
            )
        except Exception as error:
            self._checker_log.checker_print(
                f"ResourceExistenceChecker skipped: failed to render request template: {error}"
            )
            return []

        request_line = self._extract_request_line(rendered_data)
        if not request_line:
            return []

        try:
            path_and_query = request_line.split(" ", 2)[1]
        except Exception:
            return []

        path_only = path_and_query.split("?", 1)[0]
        rdelim = re.escape(dependencies.RDELIM)
        dynamic_objects = re.findall(rdelim + r"(.*?)" + rdelim, path_only)
        return dynamic_objects

    def _replay_request_with_shadow_token(self, request, param_values, shadow_token):
        request_copy = copy.copy(request)
        request_copy._current_combination_id = 0

        original_values = {}
        for param_name, param_value in param_values.items():
            original_values[param_name] = dependencies.get_variable(param_name)
            dependencies.set_variable(param_name, param_value)

        try:
            rendered_data, parser, _, _, _ = request_copy.render_current(
                self._req_collection.candidate_values_pool
            )
            rendered_data = self._sequence.resolve_dependencies(rendered_data)
            # Force both replays to run under the alternate user identity.
            rendered_data = self._replace_auth_token(rendered_data, shadow_token)
            response = self._send_request(parser, rendered_data)
            return response, rendered_data, parser
        finally:
            for param_name, original_value in original_values.items():
                if original_value is not None:
                    dependencies.set_variable(param_name, original_value)

    def _replace_auth_token(self, rendered_data, shadow_token):
        if isinstance(rendered_data, bytes):
            data_str = rendered_data.decode("utf-8", errors="ignore")
            is_bytes = True
        else:
            data_str = rendered_data
            is_bytes = False

        replaced = request_utilities.replace_auth_token(
            data_str, shadow_token.strip("\r\n")
        )
        return replaced.encode("utf-8") if is_bytes else replaced

    def _extract_request_line(self, rendered_data):
        if isinstance(rendered_data, bytes):
            rendered_text = rendered_data.decode("utf-8", errors="ignore")
        else:
            rendered_text = rendered_data
        return rendered_text.split("\r\n", 1)[0]

    def _generate_fake_value(self, original_value):
        if isinstance(original_value, int):
            return original_value + random.randint(1000, 100000)

        original_text = str(original_value)
        if original_text.isdigit():
            return str(int(original_text) + random.randint(1000, 100000))

        return f"restler-fake-{uuid.uuid4().hex[:12]}"

    def _status_codes_match(self, response1, response2):
        if not response1 or not response2:
            return True
        return response1.status_code == response2.status_code

    def _report_bug(
        self,
        prefix_seq,
        request,
        target_param,
        resp_real,
        data_real,
        parser_real,
        resp_fake,
        data_fake,
        parser_fake,
    ):
        additional_log = (
            "Resource existence leakage detected:\n"
            f"Method: {request.method} {request.endpoint}\n"
            f"Tampered path parameter: {target_param}\n"
            f"[Real path value] Status: {resp_real.status_code if resp_real else 'None'}\n"
            f"[Randomized last path value] Status: {resp_fake.status_code if resp_fake else 'None'}\n"
        )

        # Preserve the replay prefix, then append both probe requests so the bug
        # bucket contains the exact A/B evidence that triggered the report.
        bug_seq = prefix_seq + sequences.Sequence(request)

        if resp_real and data_real:
            bug_seq.append_data_to_sent_list(
                request.method_endpoint_hex_definition,
                data_real,
                parser_real,
                resp_real,
            )

        if resp_fake and data_fake:
            bug_seq.append_data_to_sent_list(
                request.method_endpoint_hex_definition,
                data_fake,
                parser_fake,
                resp_fake,
            )

        self._print_suspect_sequence(bug_seq, resp_real)
        BugBuckets.Instance().update_bug_buckets(
            bug_seq,
            resp_real.status_code if resp_real else "None",
            origin=self.__class__.__name__,
            additional_log_str=additional_log,
            reproduce=False,
        )

