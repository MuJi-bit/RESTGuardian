# Copyright (c) Microsoft Corporation.
# Licensed under the MIT License.

""" Implements logic for user namespace violation checker. """
from __future__ import print_function

from checkers.checker_base import *

import itertools

from engine.bug_bucketing import BugBuckets
import engine.dependencies as dependencies
import engine.primitives as primitives
from utils.logger import raw_network_logging as RAW_LOGGING
from engine.core.request_utilities import NO_TOKEN_SPECIFIED
from engine.core.request_utilities import NO_SHADOW_TOKEN_SPECIFIED

STATIC_OAUTH_TOKEN = 'static_oauth_token'

class NameSpaceRuleChecker(CheckerBase):
    """ Checker for Namespace rule violations. """
    def __init__(self, req_collection, fuzzing_requests):
        CheckerBase.__init__(self, req_collection, fuzzing_requests)

        def set_var(member_var, arg):
            """ helper for setting member variables from settings """
            val = Settings().get_checker_arg(self.friendly_name, arg)
            if val is not None:
                return val
            return member_var

        self._trigger_on_dynamic_objects = True
        self._trigger_on_dynamic_objects = set_var(self._trigger_on_dynamic_objects, 'trigger_on_dynamic_objects')

        self._trigger_objects = {}
        self._trigger_objects = set_var(self._trigger_objects, 'trigger_objects')

    def apply(self, rendered_sequence, lock):
        """ Applies check for namespace rule violations.

        @param rendered_sequence: Object containing the rendered sequence information
        @type  rendered_sequence: RenderedSequence
        @param lock: Lock object used to sync more than one fuzzing job
        @type  lock: thread.Lock

        @return: None
        @rtype : None

        """
        if not rendered_sequence.valid:
            self._checker_log.checker_print("[DEBUG-Namespace] Skip: rendered_sequence is invalid.")
            return
        self._sequence = rendered_sequence.sequence
        self._custom_mutations = self._req_collection.candidate_values_pool.candidate_values

        # We need more than one user to apply this checker.
        self._authentication_method = self._get_authentication_method()
        if self._authentication_method not\
                in [STATIC_OAUTH_TOKEN, primitives.REFRESHABLE_AUTHENTICATION_TOKEN]:
            self._checker_log.checker_print("[DEBUG-Namespace] Skip: Detected 'only_one_user'. Shadow token configuration failed or was not recognized!")
            return

        self._namespace_rule()

    def _render_original_sequence_start(self, seq):
        """ Helper to re-render the start of the original sequence to create
        the appropriate dynamic objects. Does not send the final target request.

        @param seq: The sequence whose last request we will try to render.
        @type  seq: Sequence Class object.

        @return: None
        @rtype : None

        """
        self._checker_log.checker_print("\nRe-rendering start of original sequence")

        for request in seq.requests[:-1]:
            rendered_data, parser, tracked_parameters, updated_writer_variables, replay_blocks = request.render_current(
                self._req_collection.candidate_values_pool
            )
            rendered_data = seq.resolve_dependencies(rendered_data)
            response = self._send_request(parser, rendered_data)
            if response.has_valid_code():
                for name,v in updated_writer_variables.items():
                    dependencies.set_variable(name, v)

            request_utilities.call_response_parser(parser, response)

    def _namespace_rule(self):
        """ Try to hijack objects of @param target_types and use them via
        a secondary attacker user.

        @param target_types: The types of the target object to attemp hijack.
        @type  target_types: Set

        @return: None
        @rtype : None

        """
        # For the target types (target dynamic objects), get the latest
        # values which we know will exist due to the previous rendering.
        # We will later on use these old values atop a new rendering.
        hijacked_values = {}
        consumed_types = self._sequence.consumes
        consumed_types = set(itertools.chain(*consumed_types))

        # Check if last request contains any trigger_object

        last_request = self._sequence.last_request
        last_rendering, last_parser, _, _,_ = last_request.render_current(self._req_collection.candidate_values_pool)

        last_request_contains_a_trigger_object = False
        for obj in self._trigger_objects:
            if last_rendering.find(obj) != -1:
                last_request_contains_a_trigger_object = True
                self._checker_log.checker_print(f"\n\
                    The last request contains trigger_object: {obj}\n\
                    The last request rendering is:\n{last_rendering}\n")
                break

        # Exit the checker if there is nothing to do.
        if not last_request_contains_a_trigger_object:
            if not self._trigger_on_dynamic_objects:
                return
            # Here, trigger_on_dynamic_objects is True.
            # Exit the checker if there are no consumed_types
            # # in the entire sequence.
            if not consumed_types:
                return
            # Exit the checker if non-exhaustive mode and
            # the last request does not consume anything.
            if self._mode != 'exhaustive' and not self._sequence.last_request.consumes:
                return

        # If we reach this point, we will re-render some request(s).

        self._render_original_sequence_start(self._sequence)

        if last_request_contains_a_trigger_object:
            # Simply re-render the last request with the attacker credentials.
            self._checker_log.checker_print(f"Re-rendering the last request with the attacker credentials.")
            self._render_hijack_request(last_request)
            if not self._trigger_on_dynamic_objects:
                return

        for type in consumed_types:
           hijacked_values[type] = dependencies.get_variable(type)

        self._checker_log.checker_print(f"Hijacked values: {hijacked_values}")

        for i, req in enumerate(self._sequence):
            # Render only last request if not in exhaustive (expensive) mode.
            if self._mode != 'exhaustive' and i != self._sequence.length - 1:
                continue
            # In exhaustive mode, skip requests that are not consumers.
            if not req.consumes:
                continue
            dependencies.reset_tlb()
            self._render_attacker_subsequence(req)

            # Feed hijacked values.
            for type in hijacked_values:
                dependencies.set_variable(type, hijacked_values[type])
            self._render_hijack_request(req)

    def _render_attacker_subsequence(self, req):
        """ Helper to render attacker user and try to hijack @param target_type
        objects.

        @param req: The hijack request.
        @type  req: Request Class object.

        @return: None
        @rtype : None

        """
        # Render subsquence up to before any producer of @param consumed_types.
        consumed_types = req.consumes
        for stopping_length, req in enumerate(self._sequence):
            # Stop before producing the target type.
            if req.produces.intersection(consumed_types):
                break

        for i in range(stopping_length):
            request = self._sequence.requests[i]
            rendered_data, parser, tracked_parameters, updated_writer_variables, replay_blocks = request.render_current(
                self._req_collection.candidate_values_pool
            )
            rendered_data = self._sequence.resolve_dependencies(rendered_data)
            rendered_data = self._change_user_identity(rendered_data)
            response = self._send_request(parser, rendered_data)
            request_utilities.call_response_parser(parser, response)

        self._checker_log.checker_print("Subsequence rendering up to: {}".\
                            format(stopping_length))


    def _render_hijack_request(self, req):
        """ Render the last request of the sequence and inspect the status
        code of the response. If it's any of 20x, we have probably hit a bug.

        @param req: The hijack request.
        @type  req: Request Class object.

        @return: None
        @rtype : None

        """
        self._checker_log.checker_print("Hijack request rendering")
        rendered_data, parser, tracked_parameters, updated_writer_variables, replay_blocks = req.render_current(
            self._req_collection.candidate_values_pool
        )
        rendered_data = self._sequence.resolve_dependencies(rendered_data)
        rendered_data = self._change_user_identity(rendered_data)

        response = self._send_request(parser, rendered_data)
        if response.has_valid_code():
            for name,v in updated_writer_variables.items():
                dependencies.set_variable(name, v)

        request_utilities.call_response_parser(parser, response)
        if response and self._rule_violation(self._sequence, response):
            self._print_suspect_sequence(self._sequence, response)
            BugBuckets.Instance().update_bug_buckets(
                self._sequence, response.status_code, origin=self.__class__.__name__, reproduce=False
            )

    def _false_alarm(self, seq, response):
        """ Catches namespace rule violation false alarms that
        occur when a GET request returns an empty list as its body

        @param seq: The sequence to check
        @type  seq: Sequence Class object.
        @param response: Body of response.
        @type  response: Str

        @return: True if false alarm detected
        @rtype : Bool

        """
        try:
            if seq.last_request.method.startswith('GET') and response.body == '[]':
                return True
        except Exception:
            pass

        return False

    def _get_authentication_method(self):
        def safe_get_dict(obj):
            if isinstance(obj, dict): return obj
            if hasattr(obj, '__dict__'): return vars(obj)
            return {}
            
        # 【新增助手】自动去 values 这一层寻找我们要的 Key
        def get_nested(d, key):
            if key in d: return d[key]
            if 'values' in d and isinstance(d['values'], dict) and key in d['values']:
                return d['values'][key]
            return None

        try:
            cp_key = primitives.CUSTOM_PAYLOAD
            custom_payload = safe_get_dict(self._custom_mutations.get(cp_key, {}))
            
            token1 = get_nested(custom_payload, STATIC_OAUTH_TOKEN)
            if not token1:
                self._checker_log.checker_print(f"[DEBUG-Namespace] token1 not found! Keys: {list(custom_payload.keys())}")
                return 'only_one_user'

            shadow_key = primitives.SHADOW_VALUES
            shadow_values_top = safe_get_dict(self._custom_mutations.get(shadow_key, {}))
            shadow_payload = safe_get_dict(shadow_values_top.get(cp_key, {}))
            
            # 使用 get_nested 向下挖一层
            token2 = get_nested(shadow_payload, STATIC_OAUTH_TOKEN)
            if not token2:
                self._checker_log.checker_print(f"[DEBUG-Namespace] token2 not found! Keys: {list(shadow_payload.keys())}")
                return 'only_one_user'
                
            self._checker_log.checker_print("[DEBUG-Namespace] SUCCESS! Dual tokens successfully loaded from nested dict.")
            return STATIC_OAUTH_TOKEN
            
        except Exception as e:
            self._checker_log.checker_print(f"[DEBUG-Namespace] Auth Init Failed: {type(e).__name__} - {e}")
            return 'only_one_user'

    def _change_user_identity(self, data):
        if isinstance(data, bytes):
            is_bytes = True
            try:
                data_str = data.decode('utf-8')
            except Exception:
                data_str = data.decode('utf-8', errors='ignore')
        else:
            is_bytes = False
            data_str = data

        def safe_get_dict(obj):
            if isinstance(obj, dict): return obj
            if hasattr(obj, '__dict__'): return vars(obj)
            return {}

        custom_mutations = self._req_collection.candidate_values_pool.candidate_values
        if primitives.SHADOW_VALUES not in custom_mutations:
            return data

        shadow_values_unwrapped = safe_get_dict(custom_mutations[primitives.SHADOW_VALUES])
        
        self._checker_log.checker_print(f"[DEBUG-Identity] Start replacement. shadow_values keys: {list(shadow_values_unwrapped.keys())}")

        for shadow_type in shadow_values_unwrapped:
            shadow_type_dict = safe_get_dict(shadow_values_unwrapped[shadow_type])
            
            victim_type_dict = {}
            if shadow_type == "restler_custom_payload" and primitives.CUSTOM_PAYLOAD in custom_mutations:
                victim_type_dict = safe_get_dict(custom_mutations[primitives.CUSTOM_PAYLOAD])
            else:
                victim_type_dict = safe_get_dict(custom_mutations.get(shadow_type, {}))

            # 【剥壳逻辑】兼容含有 'values' 嵌套的情况
            if 'values' in shadow_type_dict and isinstance(shadow_type_dict['values'], dict):
                shadow_type_dict = shadow_type_dict['values']
            if 'values' in victim_type_dict and isinstance(victim_type_dict['values'], dict):
                victim_type_dict = victim_type_dict['values']

            for shadow_key, shadow_val in shadow_type_dict.items():
                try:
                    victim_val = victim_type_dict.get(shadow_key)
                    victim_strings = []
                    if isinstance(victim_val, str):
                        victim_strings.append(victim_val)
                    else:
                        # 尝试拆解 RESTler 的 CandidateValues 对象
                        if hasattr(victim_val, 'values'):
                            v_vals = victim_val.values
                            if isinstance(v_vals, (list, tuple)):
                                victim_strings.extend([v for v in v_vals if isinstance(v, str)])
                        # 如果没有 .values 属性，但它本身可以被循环遍历（比如是个迭代器）
                        elif hasattr(victim_val, '__iter__'):
                            victim_strings.extend([v for v in victim_val if isinstance(v, str)])
                            
                    self._checker_log.checker_print(f"[DEBUG-Identity] Target Key: {shadow_key} | Extracted Strings: {victim_strings} | Shadow: {shadow_val}")

                    if not victim_strings:
                        continue
                    
                    for v in victim_strings:
                        if v in data_str:
                            self._checker_log.checker_print(f"[DEBUG-Identity] SUCCESS! Replaced: {v} -> {shadow_val}")
                            data_str = data_str.replace(v, shadow_val)
                            
                except Exception as e:
                    self._checker_log.checker_print(f"[DEBUG-Identity] Error replacing {shadow_key}: {e}")

        return data_str.encode('utf-8') if is_bytes else data_str
    