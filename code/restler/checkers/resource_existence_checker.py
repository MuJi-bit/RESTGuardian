# Copyright (c) Microsoft Corporation.
# Licensed under the MIT License.

""" Implements logic for resource existence checker. """
from __future__ import print_function

from checkers.checker_base import *

import copy
import random
import re
import uuid
import itertools

import engine.dependencies as dependencies
import engine.core.sequences as sequences
import engine.primitives as primitives
from engine.core.fuzzing_monitor import Monitor

from engine.bug_bucketing import BugBuckets
from utils.logger import raw_network_logging as RAW_LOGGING


class ResourceExistenceChecker(CheckerBase):
    """ Checker for resource existence information leakage violations. """
    def __init__(self, req_collection, fuzzing_requests):
        CheckerBase.__init__(self, req_collection, fuzzing_requests, False)

        # =================================================================
        # 【配置区域】请在这里填入用于测试的 Token
        # 建议使用一个"低权限用户"的 Token，用于检测是否能探测到"高权限资源"的存在性
        # =================================================================
        self._token_placeholder = "YOUR_ALTERNATIVE_TOKEN_HERE" 

        def set_var(member_var, arg):
            """ helper for setting member variables from settings """
            val = Settings().get_checker_arg(self.friendly_name, arg)
            if val is not None:
                return val
            return member_var

        # Configuration parameters
        self._num_tests = 3
        self._num_tests = set_var(self._num_tests, 'num_tests')
        
        self._min_dynamic_objects = 2
        self._min_dynamic_objects = set_var(self._min_dynamic_objects, 'min_dynamic_objects')
        
        self._check_response_body = False
        self._check_response_body = set_var(self._check_response_body, 'check_response_body')

    def apply(self, rendered_sequence, lock):
        """ Applies check for resource existence information leakage. """
        if not rendered_sequence.valid:
            return
        self._sequence = rendered_sequence.sequence
        self._lock = lock

        # 序列长度检查
        if len(self._sequence.requests) < 2:
            return

        # 1. 锁定序列的最后一个请求
        last_request = self._sequence.last_request

        # 2. 检查方法是否为 GET 或 DELETE 或 PUT
        if last_request.method.upper() not in ['GET', 'DELETE', 'PUT']:
            return

        # 3. 解析路径中的参数
        ordered_params = self._get_ordered_dynamic_params(last_request)

        # 4. 检查参数数量
        if len(ordered_params) < self._min_dynamic_objects:
            return

        # 5. 获取“生产者”信息（真实值）
        real_values = {}
        missing_dependency = False
        for param in ordered_params:
            val = dependencies.get_variable(param)
            if not val:
                missing_dependency = True
                break
            real_values[param] = val
        
        if missing_dependency:
            return

        self._checker_log.checker_print(f"\nResource existence checker triggered on: {last_request.method} {last_request.endpoint}")
        self._checker_log.checker_print(f"Producer values (Real): {real_values}")

        # 6. 执行测试
        self._perform_existence_test(last_request, ordered_params, real_values)

    def _perform_existence_test(self, request, ordered_params, real_values):
        """
        执行两次重放测试（使用替换后的 Token）：
        1. 全部使用真实 ID
        2. 修改最后一个参数为随机 ID
        """
        self._checker_log.checker_print(f"\n=== Testing Resource Existence for {request.endpoint} ===")
        self._checker_log.checker_print(f"Using Alternative Token: {self._token_placeholder[:10]}...")

        # --- 测试 1: 使用生产者的真实资源 (With Alternative Token) ---
        self._checker_log.checker_print("Test 1: Replaying with REAL IDs + Alt Token")
        response_real = self._replay_request_with_token(request, real_values)

        # --- 测试 2: 修改最后一个参数 (With Alternative Token) ---
        last_param_name = ordered_params[-1]
        mixed_values = real_values.copy()
        
        # 生成随机 ID
        random_val = str(uuid.uuid4()).replace('-', '')[:10]
        mixed_values[last_param_name] = random_val
        
        self._checker_log.checker_print(f"Test 2: Replaying with MIXED IDs + Alt Token (Last param '{last_param_name}' is random)")
        response_mixed = self._replay_request_with_token(request, mixed_values)

        # --- 对比结果 ---
        if self._compare_responses(response_real, response_mixed):
            self._checker_log.checker_print("Check Passed: Responses are consistent (Safe).")
        else:
            self._checker_log.checker_print("Check Failed: Responses are DIFFERENT - Potential Leakage!")
            self._report_bug(request, response_real, response_mixed, real_values, mixed_values)

    def _replay_request_with_token(self, request, param_values):
        """
        使用指定的参数值渲染并发送请求，同时替换 Token
        """
        request_copy = copy.copy(request)
        request_copy._current_combination_id = 0

        original_values = {}
        for p, v in param_values.items():
            original_values[p] = dependencies.get_variable(p)
            dependencies.set_variable(p, v)

        try:
            # 渲染请求（此时包含 grammar.py 中的硬编码 Token）
            rendered_data, parser, _, updated_writer_variables, _ = \
                request_copy.render_current(self._req_collection.candidate_values_pool)
            
            # 【关键修改】替换 Token，而不是移除
            rendered_data = self._replace_token_in_data(rendered_data)

            # 发送请求
            response = self._send_request(parser, rendered_data)
            return response

        finally:
            for p, v in original_values.items():
                if v is not None:
                    dependencies.set_variable(p, v)

    def _replace_token_in_data(self, data):
        """ 
        在渲染后的数据中查找硬编码的 Token 并进行替换。
        支持 'Authorization' 和 'Private-Token'。
        """
        # 确保数据是字符串以便正则处理
        if isinstance(data, bytes):
            is_bytes = True
            try:
                data_str = data.decode('utf-8')
            except:
                # 如果包含无法解码的二进制体，尽量只解码头部（简化处理，假设整体可解码）
                data_str = data.decode('utf-8', errors='ignore')
        else:
            is_bytes = False
            data_str = data
            
        new_token = self._token_placeholder
        
        # 定义要替换的 Header 模式
        # 匹配: (Header名 + 冒号 + 空格)(原来的值)(行尾)
        patterns = [
            # GitLab 风格
            r'(Private-Token:\s*)([^\r\n]+)',
            # 标准风格
            r'(Authorization:\s*)([^\r\n]+)',
            # 其他常见风格
            r'(X-API-Key:\s*)([^\r\n]+)'
        ]
        
        for pattern in patterns:
            # 使用 regex 替换捕获组第2部分（原来的值）
            if re.search(pattern, data_str):
                data_str = re.sub(pattern, f'\\1{new_token}', data_str)
        
        return data_str.encode('utf-8') if is_bytes else data_str

    def _get_ordered_dynamic_params(self, request):
        pattern = r'\{([^}]+)\}'
        matches = re.findall(pattern, request.endpoint)
        valid_params = []
        if request.consumes:
            for m in matches:
                if m in request.consumes:
                    valid_params.append(m)
        return valid_params

    def _compare_responses(self, response1, response2):
        if not response1 or not response2:
            return True 

        code1 = response1.status_code
        code2 = response2.status_code

        if code1 == code2:
            return True

        def get_category(code):
            if code == 404: return 'not_found'
            if code in [401, 403]: return 'access_denied'
            if 200 <= code < 300: return 'success'
            if 500 <= code < 600: return 'server_error'
            return 'other'

        cat1 = get_category(code1)
        cat2 = get_category(code2)

        # 泄露判定逻辑：
        # 场景: 使用低权限 Token
        # 真实资源 -> 403 Forbidden (或 200 如果权限控制太弱)
        # 假资源   -> 404 Not Found
        # 这种差异暴露了真实资源的存在
        # if (cat1 in ['success', 'access_denied']) and (cat2 == 'not_found'):
        if cat1 != cat2:
            return False
            
        return True

    def _report_bug(self, request, resp_real, resp_fake, real_vals, mixed_vals):
        additional_log = f"Resource Existence Leakage Detected (Token Swapped):\n"
        additional_log += f"Method: {request.method} {request.endpoint}\n"
        additional_log += f"Token Used: {self._token_placeholder[:5]}***\n"
        additional_log += f"[Real ID] Params: {real_vals} -> Status: {resp_real.status_code}\n"
        additional_log += f"[Mixed ID] Params: {mixed_vals} -> Status: {resp_fake.status_code}\n"
        
        bug_seq = sequences.Sequence(request)
        
        self._print_suspect_sequence(bug_seq, resp_real)
        BugBuckets.Instance().update_bug_buckets(
            bug_seq, 
            resp_real.status_code, 
            origin=self.__class__.__name__,
            additional_log_str=additional_log,
            reproduce=False
        )