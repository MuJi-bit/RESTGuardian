# restler_bin/restler/engine/core/llm_guide_module.py
#
# LLM-guided parameter correction module.
#
# When a 400 Bad Request is encountered, this module:
# 1. Matches the actual URL to an OAS endpoint template
# 2. Sends the error + OAS context to LLM to generate 5 candidate corrections
# 3. Writes candidates to learned_corrections.json
# 4. On subsequent requests, picks a random candidate from corrections
# 5. Tracks attempts/successes per candidate; prunes after 3 consecutive failures
# 6. If all candidates are exhausted, re-invokes LLM to generate 5 new ones

import os
import json
import re
import random
import threading
from typing import Any, List, Optional, Tuple
from openai import OpenAI
from urllib.parse import parse_qsl, urlencode, urlparse
from llm_config import create_openai_client, get_llm_request_options, get_llm_settings

_client = None
_client_lock = threading.Lock()
LLM_MODEL = get_llm_settings().model


def _get_client() -> OpenAI:
    """Create the configured LLM client on first use."""
    global _client
    with _client_lock:
        if _client is None:
            _client = create_openai_client()
        return _client

# Default paths are kept for imports outside a RESTler run. During fuzzing,
# paths are resolved from the grammar passed on the command line.
DEFAULT_COMPILE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "..", "Compile")
)
COMPILE_DIR = DEFAULT_COMPILE_DIR
CORRECTIONS_FILE = os.path.join(DEFAULT_COMPILE_DIR, "learned_corrections.json")
SWAGGER_DIR = os.path.join(DEFAULT_COMPILE_DIR, "preprocessed")

_swagger_cache = None
_corrections_cache = None
_corrections_cache_path = None
_corrections_lock = threading.Lock()


def _resolve_compile_dir() -> str:
    """Resolve the active compile directory from the RESTler grammar."""
    from restler_settings import Settings

    grammar_schema = Settings().grammar_schema
    if not grammar_schema:
        return DEFAULT_COMPILE_DIR
    return os.path.dirname(os.path.abspath(grammar_schema))


def _corrections_file_path() -> str:
    return os.path.join(_resolve_compile_dir(), "learned_corrections.json")


def _swagger_directory_path() -> str:
    return os.path.join(_resolve_compile_dir(), "preprocessed")


def _RAW_LOGGING(log_str):
    """Wrapper for the raw network logging function."""
    from utils.logger import raw_network_logging as RAW_LOGGING
    RAW_LOGGING(log_str)


# ===== Learned Corrections Management =====

def load_corrections() -> dict:
    """Load learned_corrections.json from disk (with cache)."""
    global _corrections_cache, _corrections_cache_path
    corrections_path = _corrections_file_path()
    if _corrections_cache is not None and _corrections_cache_path == corrections_path:
        return _corrections_cache
    try:
        with open(corrections_path, 'r', encoding='utf-8') as f:
            _corrections_cache = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        _corrections_cache = {}
    _corrections_cache_path = corrections_path
    return _corrections_cache


def save_corrections(data: dict) -> None:
    """Write learned_corrections.json to disk and update cache."""
    global _corrections_cache, _corrections_cache_path
    corrections_path = _corrections_file_path()
    with _corrections_lock:
        _corrections_cache = data
        _corrections_cache_path = corrections_path
        os.makedirs(os.path.dirname(corrections_path), exist_ok=True)
        with open(corrections_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)


def prune_candidates(candidates: list) -> list:
    """Remove candidates whose last 3 responses are all non-2XX (failures)."""
    pruned = []
    for c in candidates:
        recent = c.get("recent_responses", [])
        # If last 3 are all non-2XX, prune this candidate
        if len(recent) >= 3 and all(not r for r in recent[-3:]):
            _RAW_LOGGING(f"[Corrections] Pruning candidate '{c['value']}' (3 consecutive failures)")
            continue
        pruned.append(c)
    return pruned


def get_correction_value(endpoint_key: str, param_name: str) -> Optional[str]:
    """Pick a random candidate value for an endpoint+parameter from corrections.

    Prunes candidates with 3 consecutive failures before selection.
    Returns None if no valid candidates exist.
    """
    corrections = load_corrections()
    if endpoint_key not in corrections:
        return None
    if param_name not in corrections[endpoint_key]:
        return None

    candidates = prune_candidates(corrections[endpoint_key][param_name])
    if not candidates:
        # All candidates pruned, remove this param from corrections
        corrections[endpoint_key].pop(param_name, None)
        if not corrections[endpoint_key]:
            corrections.pop(endpoint_key, None)
        save_corrections(corrections)
        return None

    # Update corrections after pruning
    corrections[endpoint_key][param_name] = candidates
    save_corrections(corrections)

    # Random selection to increase mutation diversity
    chosen = random.choice(candidates)
    chosen["attempts"] = chosen.get("attempts", 0) + 1
    chosen["recent_responses"] = chosen.get("recent_responses", [])
    chosen["recent_responses"].append(False)  # Default: assume failure until confirmed
    save_corrections(corrections)
    return chosen["value"]


def record_response(endpoint_key: str, param_name: str, value: str, is_success: bool) -> None:
    """Record whether a correction value led to a 2XX response or not.

    Updates the candidate's recent_responses list and successes counter.
    """
    corrections = load_corrections()
    if endpoint_key not in corrections or param_name not in corrections[endpoint_key]:
        return

    candidates = corrections[endpoint_key][param_name]
    for c in candidates:
        if c["value"] == value:
            if is_success:
                c["successes"] = c.get("successes", 0) + 1
            # Update the last entry in recent_responses (the one we set to False in get_correction_value)
            recent = c.get("recent_responses", [])
            if recent:
                recent[-1] = is_success
            else:
                c["recent_responses"] = [is_success]
            save_corrections(corrections)
            return


def write_candidates(endpoint_key: str, param_name: str, values: list) -> None:
    """Write LLM-generated candidate values to corrections for an endpoint+param."""
    corrections = load_corrections()
    if endpoint_key not in corrections:
        corrections[endpoint_key] = {}

    new_candidates = []
    for val in values:
        # Skip if already exists (avoid duplicates)
        existing = corrections[endpoint_key].get(param_name, [])
        if any(c["value"] == val for c in existing):
            continue
        new_candidates.append({
            "value": val,
            "attempts": 0,
            "successes": 0,
            "recent_responses": [],
        })

    if param_name not in corrections[endpoint_key]:
        corrections[endpoint_key][param_name] = new_candidates
    else:
        corrections[endpoint_key][param_name].extend(new_candidates)

    save_corrections(corrections)
    _RAW_LOGGING(f"[Corrections] Added {len(new_candidates)} candidates for {endpoint_key}/{param_name}")


# ===== Swagger/OAS Context =====

def find_preprocessed_json_files(directory: str) -> dict:
    """Find and load the first *_preprocessed.json file in the directory."""
    try:
        for filename in os.listdir(directory):
            if filename.endswith('_preprocessed.json'):
                filepath = os.path.join(directory, filename)
                with open(filepath, 'r', encoding='utf-8') as file:
                    return json.load(file)
    except FileNotFoundError:
        _RAW_LOGGING(f"[LLM Guide] Directory {directory} does not exist")
    return {}


def get_swagger_context(method: str, url: str) -> Tuple[str, Optional[str]]:
    """Match an actual URL to an OAS endpoint template and extract parameter info.

    Returns: (swagger_context_json, endpoint_template_path)
    - swagger_context_json: JSON string with endpoint description, params, body schema
    - endpoint_template_path: The OAS template path (e.g. /api/v1/repos/{owner}/{repo}/issues)
      Used as the key for learned_corrections.json
    """
    global _swagger_cache
    if _swagger_cache is None:
        _swagger_cache = find_preprocessed_json_files(_swagger_directory_path())

    if not _swagger_cache or "paths" not in _swagger_cache:
        return "Swagger documentation not available.", None

    parsed_url = urlparse(url)
    concrete_path = parsed_url.path
    method_lower = method.lower()

    base_path = ""
    if "servers" in _swagger_cache and isinstance(_swagger_cache["servers"], list):
        server_url = _swagger_cache["servers"][0].get("url", "")
        base_path = urlparse(server_url).path
    elif "basePath" in _swagger_cache:
        base_path = _swagger_cache.get("basePath", "")
    base_path = base_path.rstrip("/")

    for template_path, methods in _swagger_cache.get("paths", {}).items():
        if not template_path.startswith("/"):
            template_path = "/" + template_path
        full_template_path = base_path + template_path
        regex_path = re.sub(r'\{[^}]+\}', r'[^/]+', full_template_path)

        if re.match(f"^{regex_path}$", concrete_path):
            if method_lower in methods:
                endpoint_def = methods[method_lower]
                desc = endpoint_def.get("description", endpoint_def.get("summary", "No description."))
                params = endpoint_def.get("parameters", [])
                request_body = endpoint_def.get("requestBody", {})
                content = request_body.get("content", {}) if isinstance(request_body, dict) else {}
                if not isinstance(content, dict):
                    content = {}
                json_schema = content.get("application/json", {}).get("schema", {})
                form_media = content.get("application/x-www-form-urlencoded", {})
                form_schema = form_media.get("schema", {}) if isinstance(form_media, dict) else {}
                form_params = [p for p in params if p.get("in") == "formData"]
                content_types = endpoint_def.get("consumes", list(content.keys()))

                context_dict = {
                    "Endpoint_Description": desc,
                    "Parameters_Info": params,
                    "Body_Schema": json_schema,
                    "Form_Params": form_params,
                    "Form_Body_Schema": form_schema,
                    "Content_Types": content_types,
                }
                context_json = json.dumps(context_dict, separators=(',', ':'))
                # Return the template path as the corrections key
                endpoint_key = f"{method.upper()} {template_path}"
                return context_json, endpoint_key

    return "No matching endpoint found in Swagger.", None


# ===== LLM Correction Generation =====

def generate_body_corrections_with_llm(request_body: str, error_message: str, method: str, url: str) -> Optional[dict]:
    """When a 400 is encountered on a POST/PUT/PATCH, ask LLM to generate 5 candidate corrections.

    Returns: dict mapping param_name -> list of 5 candidate values, or None on failure.
    Also writes candidates to learned_corrections.json.
    """
    swagger_context, endpoint_key = get_swagger_context(method, url)
    if endpoint_key is None:
        return None

    prompt = f"""You are an expert API vulnerability researcher.
The following JSON payload caused a "400 Bad Request" error during fuzzing testing.

Original Request Body:
{request_body}

Error Message returned by server:
{error_message}

Swagger API Documentation for this endpoint:
{swagger_context}

Please analyze the error and generate at least 5 different corrected versions of the problematic fields.
For each field that needs correction, provide 5 candidate values that would satisfy the API constraints.
If fields like 'email' or 'username' need to be unique, append random strings or timestamps.
You may also remove unnecessary fields based on the error message.

Return JSON in this exact format:
{{"corrections": {{"<field_name>": ["value1", "value2", "value3", "value4", "value5"]}}}}

Output ONLY valid JSON. Do not include markdown formatting, code blocks, or explanations."""

    try:
        request_options = get_llm_request_options(
            temperature_key="body_correction",
            use_response_format=True
        )
        response = _get_client().chat.completions.create(
            **request_options,
            messages=[
                {"role": "system", "content": "You are a professional cloud service API developer. Generate diverse candidate parameter values for fuzzing."},
                {"role": "user", "content": prompt}
            ]
        )

        content = response.choices[0].message.content.strip()
        if content.startswith("```"):
            lines = content.split("\n")
            if len(lines) >= 2:
                content = "\n".join(lines[1:-1]).strip()

        result = json.loads(content)
        corrections_dict = result.get("corrections", {})
        if not corrections_dict:
            # Fallback: try to extract from the full fixed body
            _RAW_LOGGING("[LLM Guide] No 'corrections' key in LLM response, trying fallback extraction")
            return None

        # Write all candidates to learned_corrections.json
        for param_name, values in corrections_dict.items():
            if isinstance(values, list) and len(values) > 0:
                write_candidates(endpoint_key, param_name, values)

        _RAW_LOGGING(f"[LLM Guide] Generated {sum(len(v) for v in corrections_dict.values())} candidates for {endpoint_key}")
        return corrections_dict

    except Exception as e:
        _RAW_LOGGING(f"[LLM Guide] Error generating corrections: {e}")
        return None


def generate_url_corrections_with_llm(url: str, error_message: str, method: str) -> Optional[dict]:
    """When a 400 is encountered on a GET/DELETE with query params, ask LLM for corrections.

    Returns: dict mapping query_param_name -> list of candidate values, or None.
    Also writes candidates to learned_corrections.json.
    """
    swagger_context, endpoint_key = get_swagger_context(method, url)
    if endpoint_key is None:
        return None

    prompt = f"""You are an expert API vulnerability researcher.
The following API URL with query parameters caused a "400 Bad Request" error during fuzzing testing.

Original URL:
{url}

Error Message returned by server:
{error_message}

Swagger API Documentation for this endpoint:
{swagger_context}

Please analyze the error and generate at least 5 different corrected values for each problematic query parameter.
Return JSON in this exact format:
{{"corrections": {{"<query_param_name>": ["value1", "value2", "value3", "value4", "value5"]}}}}

Output ONLY valid JSON. Do not include markdown formatting, code blocks, or explanations."""

    try:
        request_options = get_llm_request_options(
            temperature_key="url_correction",
            use_response_format=True
        )
        response = _get_client().chat.completions.create(
            **request_options,
            messages=[
                {"role": "system", "content": "You are a professional cloud service API developer. Generate diverse candidate query parameter values for fuzzing."},
                {"role": "user", "content": prompt}
            ]
        )

        content = response.choices[0].message.content.strip()
        result = json.loads(content)
        corrections_dict = result.get("corrections", {})

        for param_name, values in corrections_dict.items():
            if isinstance(values, list) and len(values) > 0:
                write_candidates(endpoint_key, param_name, values)

        return corrections_dict

    except Exception as e:
        _RAW_LOGGING(f"[LLM Guide] Error generating URL corrections: {e}")
        return None


def regenerate_corrections_with_llm(endpoint_key: str, method: str, url: str) -> Optional[dict]:
    """When all existing candidates are exhausted (pruned), re-invoke LLM with:
    - The current learned_corrections content for this endpoint
    - The last 400 response
    - The OAS documentation
    To generate 5 new candidates.
    """
    corrections = load_corrections()
    existing = corrections.get(endpoint_key, {})

    swagger_context, _ = get_swagger_context(method, url)

    # Collect recent failure info from pruned candidates
    failed_values = []
    for param_name, candidates in existing.items():
        for c in candidates:
            if c.get("attempts", 0) > 0 and c.get("successes", 0) == 0:
                failed_values.append(f"{param_name}={c['value']}")

    prompt = f"""You are an expert API vulnerability researcher.
Previous candidate parameter values for endpoint {endpoint_key} all failed during fuzzing.

Failed attempts:
{json.dumps(failed_values, ensure_ascii=False)}

Current learned corrections for this endpoint:
{json.dumps(existing, ensure_ascii=False)}

Swagger API Documentation:
{swagger_context}

The previous values did not work. Please generate 5 NEW and DIFFERENT candidate values for each parameter.
Try different patterns, formats, or approaches than the failed ones.

Return JSON in this exact format:
{{"corrections": {{"<param_name>": ["value1", "value2", "value3", "value4", "value5"]}}}}

Output ONLY valid JSON."""

    try:
        request_options = get_llm_request_options(
            temperature_key="regeneration",
            use_response_format=True
        )
        response = _get_client().chat.completions.create(
            **request_options,
            messages=[
                {"role": "system", "content": "You are a professional cloud service API developer. Generate novel candidate parameter values, avoiding previously failed patterns."},
                {"role": "user", "content": prompt}
            ]
        )

        content = response.choices[0].message.content.strip()
        result = json.loads(content)
        corrections_dict = result.get("corrections", {})

        # Clear old exhausted entries and write new candidates
        if endpoint_key in corrections:
            corrections[endpoint_key] = {}
        save_corrections(corrections)

        for param_name, values in corrections_dict.items():
            if isinstance(values, list) and len(values) > 0:
                write_candidates(endpoint_key, param_name, values)

        _RAW_LOGGING(f"[LLM Guide] Regenerated {sum(len(v) for v in corrections_dict.values())} candidates for {endpoint_key}")
        return corrections_dict

    except Exception as e:
        _RAW_LOGGING(f"[LLM Guide] Error regenerating corrections: {e}")
        return None


# ===== Legacy Functions (still used by request_utilities.py for immediate 400 retry) =====

def _strip_json_fence(content: str) -> str:
    """Remove a markdown code fence around an LLM JSON response."""
    content = content.strip()
    if content.startswith("```"):
        lines = content.split("\n")
        if len(lines) >= 2:
            content = "\n".join(lines[1:-1]).strip()
    return content


def _is_form_urlencoded_context(context: dict) -> bool:
    """Return whether the matched OAS endpoint uses urlencoded form bodies."""
    content_types = context.get("Content_Types", [])
    if not isinstance(content_types, list):
        content_types = []
    for content_type in content_types:
        if (
            isinstance(content_type, str)
            and content_type.split(";", 1)[0].strip().lower()
            == "application/x-www-form-urlencoded"
        ):
            return True
    return bool(context.get("Form_Params")) or bool(context.get("Form_Body_Schema"))


def _normalize_form_body(body: Any) -> Optional[str]:
    """Validate an LLM-generated form body and return canonical urlencoding."""
    if not isinstance(body, str) or not body.strip():
        return None
    body = body.strip()
    if body.startswith("?"):
        body = body[1:]
    parsed = parse_qsl(body, keep_blank_values=True)
    if not parsed:
        return None
    return urlencode(parsed, doseq=True)


def fix_request_with_llm_details(
    request_body: str,
    error_message: str,
    method: str,
    url: str,
) -> Optional[dict]:
    """Generate one corrected body and its required content type.

    The returned dictionary has ``body`` and ``content_type`` keys. Form endpoints
    receive a canonical ``application/x-www-form-urlencoded`` body; JSON endpoints
    retain the legacy raw-JSON response format.
    """
    swagger_context, endpoint_key = get_swagger_context(method, url)
    try:
        context = json.loads(swagger_context)
    except (json.JSONDecodeError, TypeError):
        context = {}

    original_body = request_body if request_body.strip() else "<empty>"

    try:
        if _is_form_urlencoded_context(context):
            prompt = f"""You are an expert API vulnerability researcher.
The following application/x-www-form-urlencoded request body caused a "400 Bad Request" error during testing.

Original Request Body:
{original_body}

Error Message returned by server:
{error_message}

Swagger API Documentation for this endpoint:
{swagger_context}

Create a corrected request body containing every required field and valid values.
Use unique, plausible values when the field must be unique.
Return JSON in this exact format:
{{"content_type":"application/x-www-form-urlencoded","body":"name=value&other=value"}}

The body value must be a URL-encoded form string, not a JSON object.
Output ONLY valid JSON. Do not include markdown formatting, code blocks, or explanations."""

            request_options = get_llm_request_options(
                temperature_key="immediate_fix",
                use_response_format=True
            )
            response = _get_client().chat.completions.create(
                **request_options,
                messages=[
                    {"role": "system", "content": "You are a professional cloud service API developer. Fix API request forms."},
                    {"role": "user", "content": prompt}
                ]
            )
            fixed_content = (response.choices[0].message.content or "").strip()
            result = json.loads(_strip_json_fence(fixed_content))
            new_body = _normalize_form_body(result.get("body"))
            if new_body is None:
                _RAW_LOGGING("[LLM Guide] LLM returned an invalid urlencoded form body")
                return None

            if endpoint_key is not None:
                for field_name, field_value in parse_qsl(new_body, keep_blank_values=True):
                    write_candidates(endpoint_key, field_name, [field_value])

            return {
                "content_type": "application/x-www-form-urlencoded",
                "body": new_body,
            }

        prompt = f"""You are an expert API vulnerability researcher.
The following JSON payload caused a "400 Bad Request" error during testing.

Original Request Body:
{original_body}

Error Message returned by server:
{error_message}

Swagger API Documentation for this endpoint:
{swagger_context}

Please fix the Original Request Body to satisfy the constraints.
If fixing fields like 'email' or 'username' (e.g., for user creation), ensure they are unique by appending random strings or timestamps.
Based on the error message, some fields may not be necessary, and you can choose to delete these fields.
Output ONLY the fixed valid JSON. Do not include markdown formatting, code blocks, or explanations."""

        request_options = get_llm_request_options(
            temperature_key="immediate_fix",
            use_response_format=True
        )
        response = _get_client().chat.completions.create(
            **request_options,
            messages=[
                {"role": "system", "content": "You are a professional cloud service API developer. Fix API request payloads."},
                {"role": "user", "content": prompt}
            ]
        )

        fixed_content = (response.choices[0].message.content or "").strip()
        fixed_content = _strip_json_fence(fixed_content)
        fixed_json = json.loads(fixed_content)

        if endpoint_key is not None and isinstance(fixed_json, dict):
            for key, value in fixed_json.items():
                write_candidates(endpoint_key, key, [str(value)])

        return {
            "content_type": "application/json",
            "body": fixed_content,
        }

    except Exception as e:
        _RAW_LOGGING(f"[LLM Guide] Error in fix_request_with_llm: {e}")
        return None


def fix_request_with_llm(request_body: str, error_message: str, method: str, url: str) -> str:
    """Immediate fix: generate a single corrected body for the current 400 request.

    Also writes field corrections to learned_corrections.json for future use.
    """
    details = fix_request_with_llm_details(request_body, error_message, method, url)
    if details is None:
        return request_body
    return details["body"]


def fix_url_with_llm(url: str, error_message: str, method: str) -> str:
    """Immediate fix: generate a corrected URL for the current 400 request."""
    swagger_context, endpoint_key = get_swagger_context(method, url)

    prompt = f"""You are an expert API vulnerability researcher.
The following API endpoint URL caused a "400 Bad Request" error during testing due to invalid query parameters.

Original URL:
{url}

Error Message returned by server:
{error_message}

Swagger API Documentation for this endpoint:
{swagger_context}

Please fix the query parameters in the Original URL to satisfy the constraints.
Output ONLY the fixed valid URL string (starting with '/'). Do not include any JSON, markdown, or explanations."""

    try:
        request_options = get_llm_request_options(temperature_key="immediate_fix")
        response = _get_client().chat.completions.create(
            **request_options,
            messages=[
                {"role": "system", "content": "You are a professional cloud service API developer."},
                {"role": "user", "content": prompt}
            ]
        )

        fixed_url = response.choices[0].message.content.strip()
        fixed_url = re.sub(r"^`+|`+$", "", fixed_url)
        fixed_url = re.sub(r'^"+|"+$', "", fixed_url)
        fixed_url = fixed_url.strip()

        if not fixed_url.startswith("/"):
            parsed = urlparse(fixed_url)
            if parsed.path:
                fixed_url = parsed.path + ("?" + parsed.query if parsed.query else "")
            else:
                _RAW_LOGGING(f"[LLM Guide] LLM returned invalid URL: {fixed_url}")
                return url

        # Extract query param corrections and write to learned_corrections
        if endpoint_key is not None and "?" in fixed_url:
            try:
                original_params = dict(p.split("=") for p in url.split("?")[1].split("&") if "=" in p)
                fixed_params = dict(p.split("=") for p in fixed_url.split("?")[1].split("&") if "=" in p)
                for key in fixed_params:
                    if key in original_params and fixed_params[key] != original_params[key]:
                        write_candidates(endpoint_key, key, [fixed_params[key]])
            except Exception:
                pass

        return fixed_url

    except Exception as e:
        _RAW_LOGGING(f"[LLM Guide] Error in fix_url_with_llm: {e}")
        return url


def reconstruct_http_request(original_request: str, new_body: str) -> str:
    """Replace HTTP request body and update Content-Length header."""
    parts = original_request.split("\r\n\r\n", 1)
    headers_part = parts[0]
    new_length = len(new_body.encode('utf-8'))
    updated_headers = re.sub(
        r"(?i)(Content-Length:\s*)\d+",
        f"Content-Length: {new_length}",
        headers_part
    )
    return f"{updated_headers}\r\n\r\n{new_body}"
