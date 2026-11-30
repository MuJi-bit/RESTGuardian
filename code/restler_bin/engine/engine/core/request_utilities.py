# Copyright (c) Microsoft Corporation.
# Licensed under the MIT License.

""" Collection of Request utility functions """
import hashlib
import time
import subprocess
import sys
import ast
import uuid
import types
import threading
import os
import copy
import json
import re
from urllib.parse import parse_qsl

from engine.errors import ResponseParsingException
from engine.errors import TransportLayerException
from restler_settings import Settings
from restler_settings import TokenAuthMethod
import engine.primitives as primitives
import engine.dependencies as dependencies
from engine.transport_layer.response import HttpResponse
from engine.transport_layer.response import RESTLER_BUG_CODES
from engine.transport_layer.messaging import UTF8
from engine.transport_layer.messaging import HttpSock
from engine.core.retry_handler import RetryHandler
from engine.core.llm_guide_module import (
    fix_request_with_llm_details,
    fix_url_with_llm,
    reconstruct_http_request,
    record_response,
)
from utils import import_utilities
from utils.logger import raw_network_logging as RAW_LOGGING
import utils.formatting as formatting


last_refresh = 0
latest_token_list = []  # 核心：存放所有级别的 Token
NO_TOKEN_SPECIFIED = 'NO-TOKEN-SPECIFIED\r\n'
latest_token_value = NO_TOKEN_SPECIFIED
NO_SHADOW_TOKEN_SPECIFIED = 'NO-SHADOW-TOKEN-SPECIFIED\r\n'
latest_shadow_token_value = NO_SHADOW_TOKEN_SPECIFIED

HOST_PREFIX = 'Host: '

threadLocal = threading.local()


def _set_request_header(headers_part: str, header_name: str, header_value: str) -> str:
    """Set one HTTP header, replacing an existing value or appending it."""
    pattern = re.compile(
        rf"(?im)^{re.escape(header_name)}:\s*[^\r\n]*",
        re.IGNORECASE,
    )
    replacement = f"{header_name}: {header_value}"
    if pattern.search(headers_part):
        return pattern.sub(replacement, headers_part, count=1)
    base_headers = headers_part.rstrip("\r\n")
    return base_headers + f"\r\n{replacement}"

class EmptyTokenException(Exception):
    pass

class InvalidTokenAuthMethodException(Exception):
    pass

def get_latest_token_value():
    global latest_token_value
    return latest_token_value

# [修改点 2] 静态缓存读取 (支持从 dict.json 读入任意多个 Token)
def _try_cache_static_tokens(candidate_values_pool):
    global latest_token_value, latest_token_list
    
    if latest_token_list: # 缓存命中，不再重复读
        return

    if candidate_values_pool is None:
        return
        
    try:
        shadow_values = candidate_values_pool.get_candidate_values(primitives.SHADOW_VALUES)
        if not isinstance(shadow_values, dict): return
        
        custom_payload_values = shadow_values.get(primitives.CUSTOM_PAYLOAD)
        if not isinstance(custom_payload_values, dict): return

        # 从字典中读取 "static_multi_tokens" 数组
        static_tokens = custom_payload_values.get('static_multi_tokens')
        if isinstance(static_tokens, list) and static_tokens:
            # 将所有 Token 存入列表，并规范化换行符
            latest_token_list = [f"{str(t).strip()}\r\n" for t in static_tokens]
            latest_token_value = latest_token_list[0] # 默认使用第一个 (最低权限)
            
    except Exception:
        pass
    

def _replace_auth_headers(rendered_data, token_value):
    """Replace the existing auth header value with the specified token, or inject if missing."""
    if not isinstance(token_value, str) or not token_value.strip():
        return rendered_data

    clean_token_value = token_value.strip()

    if clean_token_value.lower().startswith("authorization:"):
        target_header_line = clean_token_value
        target_pattern = r"(?im)^Authorization:[ \t]*[^\r\n]*(\r?\n)?"
        other_pattern = r"(?im)^Private-Token:[ \t]*[^\r\n]*(\r?\n)?"
    elif clean_token_value.lower().startswith("private-token:"):
        target_header_line = clean_token_value
        target_pattern = r"(?im)^Private-Token:[ \t]*[^\r\n]*(\r?\n)?"
        other_pattern = r"(?im)^Authorization:[ \t]*[^\r\n]*(\r?\n)?"
    elif clean_token_value.lower().startswith("bearer "):
        target_header_line = f"Authorization: {clean_token_value}"
        target_pattern = r"(?im)^Authorization:[ \t]*[^\r\n]*(\r?\n)?"
        other_pattern = r"(?im)^Private-Token:[ \t]*[^\r\n]*(\r?\n)?"
    else:
        target_header_line = f"Authorization: Bearer {clean_token_value}"
        target_pattern = r"(?im)^Authorization:[ \t]*[^\r\n]*(\r?\n)?"
        other_pattern = r"(?im)^Private-Token:[ \t]*[^\r\n]*(\r?\n)?"

    def replace_target_header(match):
        return target_header_line + (match.group(1) or "")

    new_rendered_data, target_count = re.subn(
        target_pattern,
        replace_target_header,
        rendered_data
    )

    other_count = 0
    if target_count:
        # A request should use only the authentication scheme selected for this token.
        new_rendered_data = re.sub(other_pattern, lambda _: "", new_rendered_data)
    else:
        new_rendered_data, other_count = re.subn(
            other_pattern,
            replace_target_header,
            new_rendered_data
        )

    if target_count == 0 and other_count == 0:
        new_rendered_data = new_rendered_data.replace(
            "\r\n\r\n",
            f"\r\n{target_header_line}\r\n\r\n",
            1
        )

    return new_rendered_data

def _normalize_token_retry_stage(token_retried):
    """Keep backward compatibility with the previous boolean retry flag."""
    if token_retried is True:
        return 2
    if token_retried in (False, None):
        return 0
    try:
        return int(token_retried)
    except (TypeError, ValueError):
        return 0
    
def _try_cache_shadow_token(candidate_values_pool):
    """Read shadow_values.static_oauth_token from the candidate pool once."""
    global latest_shadow_token_value
    if latest_shadow_token_value and latest_shadow_token_value != NO_SHADOW_TOKEN_SPECIFIED:
        return
    if candidate_values_pool is None:
        return
    try:
        shadow_values = candidate_values_pool.get_candidate_values(primitives.SHADOW_VALUES)
    except Exception:
        return
    if not isinstance(shadow_values, dict):
        return
    custom_payload_values = shadow_values.get(primitives.CUSTOM_PAYLOAD)
    if not isinstance(custom_payload_values, dict):
        return
    shadow_token = custom_payload_values.get('static_oauth_token')
    if isinstance(shadow_token, list):
        shadow_token = shadow_token[0] if shadow_token else None
    if shadow_token:
        latest_shadow_token_value = f"{str(shadow_token).strip()}\r\n"


def str_to_hex_def(val_str):
    """ Creates a hex definition from a specified string

    @param val_str: The string to convert to a hex definition
    @type  val_str: Str

    @return: The hex definition of the string
    @rtype : Int

    """
    return hashlib.sha1(val_str.encode(UTF8)).hexdigest()


def execute_token_refresh(token_dict):
    """ Executes token refresh based on parameters in token_dict.
    @param token_dict: Dictionary containing data required to fetch token
    @type: token_dict: Dict

    @return: None. Updates global latest_token_value and latest_shadow_token_value
    @type: None
    """
    global latest_token_value, latest_shadow_token_value
    ERROR_VAL_STR = 'ERROR\r\n'
    result = None
    token_auth_method = token_dict["token_auth_method"]

    retry_handler = RetryHandler()

    while retry_handler.can_retry():
        try:
            if token_auth_method == TokenAuthMethod.LOCATION:
                result = execute_location_token_refresh(
                    token_dict["token_location"])
            elif token_auth_method == TokenAuthMethod.CMD:
                result = execute_token_refresh_cmd(
                    token_dict["token_refresh_cmd"])
            elif token_auth_method == TokenAuthMethod.MODULE:
                result = execute_token_refresh_module(
                    token_dict["token_module_file"],
                    token_dict["token_module_function"],
                    token_dict["token_module_data"])

            _, latest_token_value, latest_shadow_token_value = parse_authentication_tokens(
                result)
            break
        except EmptyTokenException:
            error_str = "Error: Authentication token was empty."
            print(error_str)
            _RAW_LOGGING(error_str)
            sys.exit(-1)
        except InvalidTokenAuthMethodException as exc:
            error_str = f"Error: Invalid token authentication mechanism. \n Failed with {exc}"
            print(error_str)
            _RAW_LOGGING(error_str)
            sys.exit(-1)
        except Exception as error:
            error_str = f"Authentication failed when refreshing token:\n\nUsing Token authentication method: \n{token_auth_method} \n with error {error}"
            print(f'\n{error_str}')
            latest_token_value = ERROR_VAL_STR
            latest_shadow_token_value = ERROR_VAL_STR
            _RAW_LOGGING(error_str)
            retry_handler.wait_for_next_retry()

def execute_location_token_refresh(location):
    """ Executes token refresh by attempting to read a token from a file path.
    @param location: File path to a text file containing token
    @type: location: string (filepath)

    @return: token
    @type: Str:
    """
    try:
        with open(location,"r") as f:
            token_result = f.read()
            return token_result
    except FileNotFoundError:
        error_str = f"Could not find token file at {location}. Please ensure that you've passed a valid path"
        _RAW_LOGGING(error_str)
        raise InvalidTokenAuthMethodException(error_str)

def execute_token_refresh_module(module_path, function, data):
    """ Executes token refresh by attempting to execute a user provided auth module
    @param: module_path: Path to auth module
    @type:  module_path: Str (filepath)

    @param: function: function to call in auth module to retrieve a token
    @type:  function: Str

    @param: data: Data to pass to authentication module
    @type:  data: Dict

    @return: token
    @type: string:
    """
    try:
        token_refresh_function = import_utilities.import_attr(module_path, function)
        token_result = token_refresh_function(data, _AUTH_LOGGING)
        return token_result
    except FileNotFoundError:
        error_str = f"Could not find token module file at {module_path}. Please ensure that you've passed a valid path"
        _RAW_LOGGING(error_str)
        raise InvalidTokenAuthMethodException(error_str)
    except AttributeError:
        error_str = f"Could not execute token refresh function {function} in module {module_path}. Please ensure that you've passed a valid function"
        _RAW_LOGGING(error_str)
        raise InvalidTokenAuthMethodException(error_str)


def execute_token_refresh_cmd(cmd):
    """ Forks a subprocess to execute @param cmd to refresh token.

    @param cmd: The user-provided command to refresh the token.
    @type  cmd: Str

    @return: The result of the command
    @rtype : Str

    """
    global latest_token_value, latest_shadow_token_value
    _RAW_LOGGING(f"Will refresh token: {cmd}")
    if sys.platform.startswith('win'):
        cmd_result = subprocess.getoutput(str(cmd).split(' '))
    else:
        cmd_result = subprocess.getoutput([cmd])
    return cmd_result


def parse_authentication_tokens(cmd_result):
    """ Parses the output @param cmd_result from token scripts to refresh tokens.

    Format:
    {u'app1': {}, u'app2':{}}  // Metadata
    ApiTokenTag: 9A            // Auth header for application 1
    ApiTokenTag: ZQ            // Auth header for application 2

    Format for multiple authenication headers per request:
    {u'app1': {}, u'app2':{}}  // Metadata
    ApiTokenTag: 9A            // Auth header for application 1
    ApiTokenTag2: E8           // Auth header for application 1
    ---                        // Delimiter
    ApiTokenTag: ZQ            // Auth header for application 2
    ApiTokenTag2: UI           // Auth header for application 2

    @param cmd_result: The result of the user-provided command to refresh the token.
    @type  cmd_result: Str

    @return: Metadata, token values and shadow token values
    @rtype : Tuple[Dict, Str, Str]

    """
    global latest_token_value, latest_token_list
    
    DELIMITER = '---'
    metadata = cmd_result.split("\n")[0]
    if not metadata:
        raise EmptyTokenException
    metadata = ast.literal_eval(metadata)

    # 提取并过滤有效行
    tokens = [line.strip() for line in cmd_result.strip().split('\n')[1:] if line.strip()]

    token_blocks = []
    current_block = []
    for line in tokens:
        if line == DELIMITER:
            token_blocks.append('\r\n'.join(current_block) + '\r\n')
            current_block = []
        else:
            current_block.append(line)
    if current_block:
        token_blocks.append('\r\n'.join(current_block) + '\r\n')

    if len(token_blocks) > 0:
        latest_token_list = token_blocks # 保存所有级别的 Token 到全局列表
        latest_token_value = token_blocks[0] # 主 Token 永远是第一个
    else:
        raise EmptyTokenException

    # 保持 RESTler 原生返回格式的兼容性 (只返回前两个给外部，内部逻辑用 list)
    shadow_token_value = token_blocks[1] if len(token_blocks) > 1 else NO_TOKEN_SPECIFIED
    return metadata, latest_token_value, shadow_token_value

def replace_auth_token(data, replace_str):
    """ Replaces any authentication tokens from a data string with a
    specified @replace_str and returns the new data

    @param data: The data to replace the auth token in
    @type  data: Str
    @param replace_str: The string to replace the token with
    @type  replace_str: Str

    @return: The data with the token(s) replaced
    @rtype : Str

    """
    if data:
        if latest_token_value:
            data = data.replace(latest_token_value.strip('\r\n'), replace_str)
        if latest_shadow_token_value:
            data = data.replace(latest_shadow_token_value.strip('\r\n'), replace_str)
    return data


def resolve_dynamic_primitives(values, candidate_values_pool):
    """ Dynamic primitives (i.e., uuid4) must be filled with a new value
        each time the request is rendered.

    @param values: List of primitive type payloads. Each item is going to
                    be a string, except for dynamic primitives that will be
                    fuction pointer and will be substituted with fresh value
                    within this routine.
    @type values: List
    @param candidate_values_pool: The pool of values for primitive types.
    @type  candidate_values_pool: Dict

    @return: List of string of primitive type payloads for which any dynamic
                primitive (e.g., uuid4) with be substituted with a fresh and
                unique value.
            Note: this function will also update the values in place as a side effect.
    @rtype : List

    """
    global last_refresh, latest_token_value, latest_shadow_token_value
    from utils import logger
    # Cache the shadow token once during rendering so the 403 fallback can reuse it.
    _try_cache_shadow_token(candidate_values_pool)
    # There should only be one uuid4_suffix in the request for a given name
    current_uuid_suffixes = {}
    for i in range(len(values)):
        # Look for function pointers assigned to dynamic primitives
        if isinstance(values[i], tuple)\
        and values[i][0] == primitives.restler_fuzzable_uuid4:
            val = f'{uuid.uuid4()}'
            quoted = values[i][1]
            (writer_variable, is_quoted) = values[i][2]

            if quoted:
                values[i] = f'"{val}"'
            else:
                values[i] = val

        elif isinstance(values[i], tuple)\
        and values[i][0] == primitives.CUSTOM_PAYLOAD_UUID4_SUFFIX:
            current_uuid_type_name = values[i][1]
            writer_variable = values[i][5]
            quoted = False
            if len(current_uuid_type_name) >= 2 and current_uuid_type_name[0] == '"' and current_uuid_type_name[-1] == '"':
                quoted = True
                current_uuid_type_name = current_uuid_type_name.strip('"')
            if current_uuid_type_name not in current_uuid_suffixes:
                current_uuid_suffixes[current_uuid_type_name] =\
                    current_uuid_type_name + uuid.uuid4().hex[:10]
            if quoted:
                values[i] = f'"{current_uuid_suffixes[current_uuid_type_name]}"'
            else:
                values[i] = current_uuid_suffixes[current_uuid_type_name]

        elif isinstance(values[i], tuple)\
        and isinstance(values[i][0], types.GeneratorType):
            # Handle the case of a custom value generator.
            # The value needs to be quoted, and if a writer variable is present, it needs to be
            # set (similar to restler_fuzzable_uuid4)
            value_generator = values[i][0]
            val = str(next(value_generator))
            quoted = values[i][1]
            (writer_variable, is_quoted) = values[i][2]
            if quoted:
                values[i] = f'"{val}"'
            else:
                values[i] = val

        elif isinstance(values[i], types.FunctionType)\
        and values[i] == primitives.restler_refreshable_authentication_token:
            token_dict = candidate_values_pool.get_candidate_values(
                primitives.REFRESHABLE_AUTHENTICATION_TOKEN
            )
            if not isinstance(token_dict, dict):
                raise Exception("Refreshable token was not specified as a setting, but a request was expecting it.")
            if "token_auth_method" in token_dict and token_dict["token_auth_method"]:
                token_refresh_interval = token_dict['token_refresh_interval']
                if int(time.time()) - last_refresh > token_refresh_interval:
                    execute_token_refresh(token_dict)
                    last_refresh = int(time.time())
                    #print("-{}-\n-{}-".format(repr(latest_token_value),
                    #                          repr(latest_shadow_token_value)))
                values[i] = latest_token_value
            else:
                # If the dictionary is empty, there is no authentication specified.
                # Simply return the empty string.
                values[i] = ""

    return values

def get_replay_blocks(req_definition, rendered_values):
    """ After dynamic primitives are resolved, get the blocks that should be saved for replay.
        The following modifications should be made to the original request definition:
        - all primitives must be replaced with a static string containing the payload value.
        In particular, values obtained from value generators should be constants,
        since those specific values may have triggered bugs that are being reproduced.
        - dynamic objects must be tracked (to enable generating unique IDs and in
        order for GC to work).

    @param req_definition: The pool of values for primitive types.
    @type  req_definition: List [Tuple]
    @param rendered_values: List of primitive type payloads.
    @type rendered_values: List

    @return: List of definition blocks that should be used for replay.
    @rtype : List [Tuple]

    """
    # Only generate the replay blocks if writing the trace database
    if not Settings().use_trace_database:
        return None

    if len(rendered_values) != len(req_definition):
        raise Exception("The value list does not match the request definition.")

    req_definition_copy = copy.copy(req_definition)
    for i in range(len(rendered_values)):
        request_block = req_definition_copy[i]
        request_block = list(request_block)
        block_value = rendered_values[i]
        primitive_type = request_block[0]

        # Handling dynamic primitives that need fresh rendering every time
        if primitive_type == primitives.FUZZABLE_UUID4:
            # No change needed - new GUID should be generated.
            pass
        # Handle enums that have a list of values instead of one default val
        elif primitive_type == primitives.FUZZABLE_GROUP:
            # replace default with concrete rendered value
            request_block[2] = [block_value]
            # Remove examples
            request_block[4] = []
        # Handle static whose value is the field name
        elif primitive_type == primitives.STATIC_STRING:
            # keep the element the same
            pass
        # Handle multipart form data
        elif primitive_type == primitives.FUZZABLE_MULTIPART_FORMDATA:
            # replace the default with the concrete rendered value
            request_block[1] = block_value
        # Handle custom (user defined) payloads
        elif primitive_type == primitives.CUSTOM_PAYLOAD or\
                primitive_type == primitives.CUSTOM_PAYLOAD_HEADER or\
                primitive_type == primitives.CUSTOM_PAYLOAD_QUERY:
            # Change it to a static string, leaving everything else the same
            request_block[0] = primitives.STATIC_STRING
            request_block[1] = block_value

        # Handle custom (user defined) static payload with uuid4 suffix
        elif primitive_type == primitives.CUSTOM_PAYLOAD_UUID4_SUFFIX:
            # Leave as is - a new unique name should be generated.
            pass
        elif primitive_type == primitives.REFRESHABLE_AUTHENTICATION_TOKEN:
            values = [primitives.restler_refreshable_authentication_token]
        # Handle all the rest
        else:
            # Make it a static string with the concrete rendered value
            request_block[0] = primitives.STATIC_STRING
            request_block[1] = block_value
            # Because the rendered value is already quoted, set 'is_quoted' to False
            request_block[2] = False

        req_definition_copy[i] = tuple(request_block)
    return req_definition_copy

def send_request_data(rendered_data, req_timeout_sec=None, reconnect=None, http_sock=None, is_checker=False, llm_retried=False, token_retried=False):
    """ Helper that sends a request's rendered data to the server
    and parses its response.

    @param rendered_data: The data to send to the server
    @type  rendered_data: Str

    @return: The response from the server
    @rtype : HttpResponse

    """
    # Set max retries and retry sleep time to be used in case
    # a status code from the retry list is encountered.
    MAX_RETRIES = 5
    custom_retry_codes = Settings().custom_retry_codes
    custom_retry_text = Settings().custom_retry_text
    custom_retry_interval_sec = Settings().custom_retry_interval_sec

    RETRY_SLEEP_SEC = 5 if custom_retry_interval_sec is None else custom_retry_interval_sec
    RETRY_CODES = ['429'] if custom_retry_codes is None else custom_retry_codes
    # Note: the default text below is specific to Azure cloud services
    # Because 409s were previously unconditionally re-tries, it is being added here
    # as a constant for backwards compatibility.  In the future, this should move into
    # a separate settings file.
    RETRY_TEXT = ['AnotherOperationInProgress'] if custom_retry_text is None else custom_retry_text
    num_retries = 0

    try:
        main_sock = threadLocal.main_sock
    except AttributeError:
        # Socket not yet initialized.
        threadLocal.main_sock = HttpSock(Settings().connection_settings)
        main_sock = threadLocal.main_sock

    while num_retries < MAX_RETRIES:
        # Send the request and receive the response
        reconnect = Settings().reconnect_on_every_request if reconnect is None else reconnect
        # The connection may have been closed as part of throttling, so re-connect when re-trying.
        if num_retries > 0:
            reconnect = True
        req_timeout_sec = Settings().max_request_execution_time if req_timeout_sec is None else req_timeout_sec
        success, response = main_sock.sendRecv(rendered_data,
            req_timeout_sec, reconnect=reconnect)

        status_code = response.status_code

        if status_code and status_code in RESTLER_BUG_CODES:
            return response

        if not success or (status_code is None):
            _RAW_LOGGING(f"Failed to receive response.  Success: {success}, status: {status_code}, Response: {response.to_str}")
            return HttpResponse()

        # Check whether a custom re-try text was provided.
        response_contains_retry_text = False
        for text in RETRY_TEXT:
            if text in response.to_str:
                response_contains_retry_text = True
                break

        if status_code in RETRY_CODES or response_contains_retry_text:
            num_retries += 1
            if num_retries < MAX_RETRIES:
                time.sleep(RETRY_SLEEP_SEC)
                _RAW_LOGGING("Retrying request")
                continue
            else:
                return response

        if status_code == '400' and not is_checker and not llm_retried:
            try:
                body_start = response.to_str.find('\r\n\r\n')
                error_msg = None
                resp_body_str = ""
                if body_start != -1:
                    resp_body_str = response.to_str[body_start+4:]

                if resp_body_str.strip():
                    try:
                        response_json = json.loads(resp_body_str)
                        # [修复4] 更强壮的错误信息提取
                        error_msg = response_json.get("message") or response_json.get("error") or response_json.get("error_description")
                        error_msg = json.dumps(error_msg) if error_msg else json.dumps(response_json)
                    except json.JSONDecodeError:
                        error_msg = resp_body_str[:500] # 如果不是严格的 JSON，截取前 500 个字符兜底
                else:
                    error_msg = f"HTTP 400 Bad Request with empty response body. Full response: {response.to_str[:200]}"
                    _RAW_LOGGING("[Auto-Fix] 400 响应体为空，使用通用错误信息尝试修复。")

                if error_msg:
                    parts = rendered_data.split("\r\n\r\n", 1)
                    headers_part = parts[0]
                    request_line = headers_part.split("\r\n")[0]

                    # [修复3] 防止 Fuzzer 在 URL 中注入空格导致 unpack 失败
                    method, rest = request_line.split(" ", 1)
                    url, http_version = rest.rsplit(" ", 1)

                    # ---------------------------------------------------
                    # 分支 A：修复 JSON 或 urlencoded Form Body (POST/PUT/PATCH)
                    # ---------------------------------------------------
                    if method in ["POST", "PUT", "PATCH"]:
                        original_body = parts[1] if len(parts) == 2 else ""
                        _RAW_LOGGING("[Auto-Fix] 400 encountered on request body. Starting LLM repair...")
                        fixed_details = fix_request_with_llm_details(
                            original_body, error_msg, method, url
                        )

                        if fixed_details is None:
                            raise ValueError("LLM did not return a valid request body")

                        new_body = fixed_details.get("body", "")
                        new_content_type = fixed_details.get("content_type", "")
                        if new_body != original_body or new_content_type:
                            new_headers_part = _set_request_header(
                                headers_part, "Content-Type", new_content_type
                            )
                            new_headers_part = _set_request_header(
                                new_headers_part,
                                "Content-Length",
                                str(len(new_body.encode("utf-8"))),
                            )
                            new_req_data = f"{new_headers_part}\r\n\r\n{new_body}"

                            _RAW_LOGGING("[Auto-Fix] Body repair complete. Resending...\n")
                            retry_response = send_request_data(
                                new_req_data,
                                req_timeout_sec=req_timeout_sec,
                                reconnect=reconnect,
                                http_sock=http_sock,
                                is_checker=False,
                                llm_retried=True,
                                token_retried=token_retried,
                            )

                            retry_status = retry_response.status_code
                            is_success = retry_status.startswith('2')
                            from engine.core.llm_guide_module import get_swagger_context
                            _, ep_key = get_swagger_context(method, url)
                            if ep_key is not None:
                                try:
                                    if new_content_type == "application/x-www-form-urlencoded":
                                        fixed_fields = parse_qsl(
                                            new_body, keep_blank_values=True
                                        )
                                    else:
                                        fixed_fields = json.loads(new_body).items()
                                    for field_name, field_value in fixed_fields:
                                        record_response(
                                            ep_key, field_name, str(field_value), is_success
                                        )
                                except (json.JSONDecodeError, TypeError, ValueError):
                                    pass

                            return retry_response

                    # ---------------------------------------------------
                    # 分支 B：修复 URL Query 参数 (GET/DELETE)
                    # ---------------------------------------------------
                    elif method in ["GET", "DELETE"] and "?" in url:
                        _RAW_LOGGING(f"[Auto-Fix] 触发 400 错误 (URL Query)。启动 LLM 修复...")
                        new_url = fix_url_with_llm(url, error_msg, method)

                        if new_url != url:
                            new_request_line = f"{method} {new_url} {http_version}"
                            new_headers_part = headers_part.replace(request_line, new_request_line, 1)
                            new_req_data = f"{new_headers_part}\r\n\r\n" + (parts[1] if len(parts) == 2 else "")

                            _RAW_LOGGING(f"[Auto-Fix] URL 修复完成，正在重发...\n")
                            retry_response = send_request_data(new_req_data, req_timeout_sec=req_timeout_sec, reconnect=reconnect, http_sock=http_sock, is_checker=False, llm_retried=True, token_retried=token_retried)

                            # Record whether the fix was successful (2XX) or not
                            retry_status = retry_response.status_code
                            is_success = retry_status.startswith('2')
                            from engine.core.llm_guide_module import get_swagger_context
                            _, ep_key = get_swagger_context(method, url)
                            if ep_key is not None and "?" in new_url:
                                try:
                                    new_params = dict(p.split("=", 1) for p in new_url.split("?")[1].split("&") if "=" in p)
                                    for param_name, param_value in new_params.items():
                                        record_response(ep_key, param_name, param_value, is_success)
                                except Exception:
                                    pass

                            return retry_response

            except Exception as e:
                err_msg = f"{formatting.timestamp()}: [Auto-Fix ERROR] LLM 或解析执行异常: {str(e)}"
                _RAW_LOGGING(err_msg)
                pass

        # [修改点 4] 403 无限顺延机制
        if status_code == '403' and not is_checker:
            # current_stage 代表当前刚刚尝试失败的是第几个 Token (从 0 开始)
            current_stage = _normalize_token_retry_stage(token_retried)
            next_stage = current_stage + 1
            
            # 如果还有更高级别的 Token 没试过，就继续升级
            if next_stage < len(latest_token_list):
                next_token = latest_token_list[next_stage].strip()
                new_rendered_data = _replace_auth_headers(rendered_data, next_token)
                
                if new_rendered_data != rendered_data:
                    _RAW_LOGGING(f"[Auto-Switch] 检测到 403 Forbidden。正在切换为第 {next_stage + 1} 级 Token ({next_token[:15]}...) 并重试...")
                    return send_request_data(
                        new_rendered_data,
                        req_timeout_sec=req_timeout_sec,
                        reconnect=reconnect,
                        http_sock=http_sock,
                        is_checker=False,
                        llm_retried=False,
                        token_retried=next_stage # 递归时将游标向后推移
                    )
        return response

def call_response_parser(parser, response, request=None, responses=None):
    """ Calls a specified parser on a response

    @param parser: The parser function to calls
    @type  parser: Func
    @param response: The response to parse
    @type  response: HttpResponse
    @param request: The request whose parser is being called
    @type  request: Request (None ok)
    @param responses: A list of responses
                     This parameter is used if the response is not specified
    @type  responses: List[HttpResponse]

    @return False if there was a parser exception
    @rtype  Boolean

    """
    from utils.logger import write_to_main
    # parse response and set dependent variables (for garbage collector)

    if responses is None:
        responses = []
        responses.append(response)

    for response in responses:
        try:
            if parser:
                parser(response.json_body, headers=response.headers_dict)
                # Print a diagnostic message if some dynamic objects were not set.
                # The parser only fails if all of the objects were not set.
                if request:
                    for producer in request.produces:
                        if dependencies.get_variable(producer) == 'None':
                            err_str = f'Failed to parse {producer}; it is now set to None.'
                            write_to_main(err_str)
                            _RAW_LOGGING(err_str)
                return True
        except (ResponseParsingException, AttributeError) as error:
            _RAW_LOGGING(f"Parser exception: {str(error)}.")

    return False

def get_hostname_from_line(line):
    """ Gets the hostname from a request definition's Host: line

    @param line: The line to extract the hostname
    @type  line: Str
    @return: The hostname or None if not found
    @rtype : Str or None

    """
    try:
        return line.split(HOST_PREFIX, 1)[1].split('\r\n', 1)[0]
    except:
        return None
        
def _RAW_LOGGING(log_str):
    """ Wrapper for the raw network logging function.
    Necessary to avoid circular dependency with logging.

    @param log_str: The string to log
    @type  log_str: Str

    @return: None
    @rtype : None

    """
    from utils.logger import raw_network_logging as RAW_LOGGING
    RAW_LOGGING(log_str)

def _AUTH_LOGGING(log_str):
    from utils.logger import auth_logging as AUTH_LOGGING
    AUTH_LOGGING(log_str)
    
