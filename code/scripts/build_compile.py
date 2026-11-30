#!/usr/bin/env python
"""Build a complete RESTler Compile directory from an OpenAPI document."""

from __future__ import annotations

import argparse
import ast
import importlib.util
import json
import os
import py_compile
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Iterable, Optional
from urllib.parse import urlsplit

try:
    import yaml
except ImportError:
    yaml = None


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_RESTLER_DIR = PROJECT_ROOT / "restler_bin" / "restler"
DEFAULT_OAS_DIR = PROJECT_ROOT / "restler_bin" / "oas_analyze"
DEFAULT_OUTPUT_DIR = PROJECT_ROOT / "restler_bin" / "Compile"
DEFAULT_DICTIONARY = PROJECT_ROOT / "restler_bin" / "DefaultCompile" / "defaultDict.json"
DEFAULT_LLM_CONFIG = PROJECT_ROOT / "restler_bin" / "engine" / "llm_config.json"

TOKEN_MODULE_TEMPLATE = '''#!/usr/bin/env python
"""Provide RESTler-compatible authentication tokens from tokens.json."""

import json
from pathlib import Path


def acquire_token(data, log):
    config_path = Path(__file__).with_name("tokens.json")
    config = json.loads(config_path.read_text(encoding="utf-8"))
    tokens = config.get("tokens", [])
    if not tokens:
        return None

    header_template = config.get("header_template") or "Authorization: Bearer {token}"
    token_headers = [
        header_template.format(token=str(item["value"]).strip())
        for item in tokens
        if isinstance(item, dict) and str(item.get("value", "")).strip()
    ]
    if not token_headers:
        return None

    metadata = {"authentication_token_tag": "refreshable authentication token"}
    return json.dumps(metadata) + "\\n" + "\\n---\\n".join(token_headers)


def main():
    result = acquire_token({}, print)
    if result is None:
        print("No authentication tokens are configured.")
        return
    print(result)


if __name__ == "__main__":
    main()
'''


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Run the Compile pipeline: RESTler compilation, optional dependency annotations, "
            "multipart patching, validation, and atomic deployment."
        )
    )
    parser.add_argument("--api-spec", required=True, type=Path, help="OpenAPI JSON/YAML file.")
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR, help="Final Compile directory.")
    parser.add_argument("--restler-dir", type=Path, default=DEFAULT_RESTLER_DIR, help="Directory containing Restler.dll.")
    parser.add_argument("--oas-dir", type=Path, default=DEFAULT_OAS_DIR, help="Directory containing oas_analyze scripts.")
    parser.add_argument("--dictionary", type=Path, default=DEFAULT_DICTIONARY, help="Custom dictionary used for compilation.")
    parser.add_argument("--python", default=sys.executable, help="Python executable for oas_analyze scripts.")
    parser.add_argument("--dotnet", default="dotnet", help="dotnet executable used to run Restler.dll.")
    parser.add_argument("--llm-config", type=Path, default=DEFAULT_LLM_CONFIG, help="Central LLM config file.")
    parser.add_argument(
        "--token-file",
        type=Path,
        default=None,
        help="JSON file containing API authentication tokens.",
    )
    parser.add_argument(
        "--dependency-analysis",
        action="store_true",
        help="Run oas_dependency_agent.py and recompile with restler_annotations.json.",
    )
    parser.add_argument("--no-llm", action="store_true", help="Use heuristic mode for annotation and multipart inference.")
    parser.add_argument("--batch-size", type=int, default=15, help="Endpoint batch size for annotation generation.")
    parser.add_argument("--patch-avatars", action="store_true", help="Also patch avatar/base64 endpoints.")
    parser.add_argument("--keep-build", action="store_true", help="Keep the intermediate build directory after success.")
    return parser.parse_args()


def resolved(path: Path) -> Path:
    return path.expanduser().resolve()


def print_command(command: Iterable[str]) -> None:
    print("+ " + " ".join(str(item) for item in command), flush=True)


def run(command: Iterable[str], cwd: Path, env: Dict[str, str]) -> None:
    command_list = [str(item) for item in command]
    print_command(command_list)
    subprocess.run(command_list, cwd=str(cwd), env=env, check=True)


def write_json(path: Path, value: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def compiler_config(
    api_spec: Path,
    output_dir: Path,
    dictionary: Optional[Path],
    annotation_file: Optional[Path],
) -> Dict[str, Any]:
    config: Dict[str, Any] = {
        "SwaggerSpecFilePath": [str(api_spec)],
        "GrammarOutputDirectoryPath": str(output_dir),
        "IncludeOptionalParameters": True,
        "UseHeaderExamples": True,
        "UsePathExamples": False,
        "UseQueryExamples": True,
        "UseBodyExamples": True,
        "UseAllExamplePayloads": False,
        "DiscoverExamples": False,
        "ExamplesDirectory": "",
        "DataFuzzing": True,
        "ReadOnlyFuzz": False,
        "ResolveQueryDependencies": True,
        "ResolveBodyDependencies": True,
        "ResolveHeaderDependencies": False,
        "UseRefreshableToken": True,
        "AllowGetProducers": False,
        "TrackFuzzedParameterNames": False,
    }
    if dictionary is not None:
        config["CustomDictionaryFilePath"] = str(dictionary)
    if annotation_file is not None:
        config["AnnotationFilePath"] = str(annotation_file)
    return config


def load_openapi_document(api_spec: Path) -> Dict[str, Any]:
    try:
        if api_spec.suffix.lower() in {".yaml", ".yml"}:
            if yaml is None:
                raise RuntimeError("PyYAML is required to read YAML OpenAPI documents")
            document = yaml.safe_load(api_spec.read_text(encoding="utf-8"))
        else:
            document = json.loads(api_spec.read_text(encoding="utf-8"))
    except (OSError, ValueError, yaml.YAMLError if yaml is not None else ValueError) as error:
        raise RuntimeError(f"Could not read OpenAPI document {api_spec}: {error}") from error
    if not isinstance(document, dict):
        raise RuntimeError(f"OpenAPI document must contain an object: {api_spec}")
    return document


def _valid_header_name(name: str) -> bool:
    return bool(re.fullmatch(r"[!#$%&'*+.^_`|~0-9A-Za-z-]+", name))


def infer_header_template_from_spec(spec: Dict[str, Any]) -> tuple[str, Optional[str]]:
    """Infer the token header format from OpenAPI security definitions."""
    schemes: Dict[str, Dict[str, Any]] = {}

    swagger_definitions = spec.get("securityDefinitions")
    if isinstance(swagger_definitions, dict):
        for name, definition in swagger_definitions.items():
            if isinstance(name, str) and isinstance(definition, dict):
                schemes[name] = definition

    components = spec.get("components")
    if isinstance(components, dict):
        openapi_definitions = components.get("securitySchemes")
        if isinstance(openapi_definitions, dict):
            for name, definition in openapi_definitions.items():
                if isinstance(name, str) and isinstance(definition, dict):
                    schemes[name] = definition

    if not schemes:
        return "Authorization: Bearer {token}", None

    required_names: list[str] = []
    security = spec.get("security")
    if isinstance(security, list):
        for requirement in security:
            if isinstance(requirement, dict):
                for name in requirement:
                    if isinstance(name, str) and name in schemes and name not in required_names:
                        required_names.append(name)
    if not required_names:
        required_names = list(schemes)

    def scheme_priority(name: str) -> tuple[int, int]:
        definition = schemes[name]
        scheme_type = str(definition.get("type", "")).lower()
        location = str(definition.get("in", "")).lower()
        if scheme_type == "apikey" and location == "header":
            return 0, required_names.index(name)
        if scheme_type == "http" and str(definition.get("scheme", "")).lower() == "bearer":
            return 1, required_names.index(name)
        if scheme_type in {"oauth2", "openidconnect"}:
            return 2, required_names.index(name)
        return 3, required_names.index(name)

    selected_name = min(required_names, key=scheme_priority)
    definition = schemes[selected_name]
    scheme_type = str(definition.get("type", "")).lower()

    if scheme_type == "apikey":
        location = str(definition.get("in", "")).lower()
        header_name = str(definition.get("name", "")).strip()
        if location == "header" and _valid_header_name(header_name):
            return f"{header_name}: {{token}}", None
        warning = (
            f"Security scheme '{selected_name}' is an API key in '{location or 'unknown'}', "
            "which is not a header. Falling back to Authorization: Bearer."
        )
        return "Authorization: Bearer {token}", warning

    if scheme_type == "http":
        http_scheme = str(definition.get("scheme", "")).lower()
        if http_scheme == "bearer":
            return "Authorization: Bearer {token}", None
        warning = (
            f"Security scheme '{selected_name}' uses HTTP '{http_scheme or 'unknown'}' "
            "authentication. Falling back to Authorization: Bearer."
        )
        return "Authorization: Bearer {token}", warning

    if scheme_type in {"oauth2", "openidconnect"}:
        return "Authorization: Bearer {token}", None

    warning = (
        f"Security scheme '{selected_name}' has unsupported type '{scheme_type or 'unknown'}'. "
        "Falling back to Authorization: Bearer."
    )
    return "Authorization: Bearer {token}", warning


def validate_header_template(template: Any) -> str:
    if not isinstance(template, str) or not template.strip():
        raise RuntimeError("Token header_template must be a non-empty string")
    template = template.strip()
    if "\r" in template or "\n" in template:
        raise RuntimeError("Token header_template must not contain newlines")
    if "{token}" not in template:
        raise RuntimeError("Token header_template must contain the '{token}' placeholder")
    if template.count("{") != 1 or template.count("}") != 1:
        raise RuntimeError("Token header_template may only contain the '{token}' placeholder")
    if ":" not in template:
        raise RuntimeError("Token header_template must be a complete HTTP header, for example 'Authorization: Bearer {token}'")
    header_name = template.split(":", 1)[0].strip()
    if not _valid_header_name(header_name):
        raise RuntimeError(f"Token header name is invalid: {header_name}")
    return template


def validate_token_value(value: Any, index: int, role: str) -> str:
    """Reject values that would corrupt the generated HTTP header."""
    if not isinstance(value, str):
        raise RuntimeError(f"token {index} ('{role}') value must be a string")
    value = value.strip()
    if not value:
        raise RuntimeError(f"token {index} ('{role}') has an empty value")
    if not value.isascii() or any(not (32 <= ord(character) <= 126) for character in value):
        raise RuntimeError(
            f"token {index} ('{role}') must contain only printable ASCII characters"
        )
    if value == "---":
        raise RuntimeError(f"token {index} ('{role}') cannot be the RESTler delimiter '---'")
    return value


def load_token_config(token_file: Optional[Path]) -> Dict[str, Any]:
    if token_file is None:
        return {
            "tokens": [],
            "refresh_interval": 3600,
            "header_template": None,
        }

    config = validate_json_file(token_file, "token configuration")
    raw_tokens = config.get("tokens", [])
    if not isinstance(raw_tokens, list):
        raise RuntimeError("token configuration 'tokens' must contain a list")

    normalized_tokens: list[Dict[str, str]] = []
    for index, raw_token in enumerate(raw_tokens, start=1):
        if isinstance(raw_token, str):
            value = validate_token_value(raw_token, index, f"token_{index}")
            role = f"token_{index}"
        elif isinstance(raw_token, dict):
            role = str(raw_token.get("role", f"token_{index}")).strip() or f"token_{index}"
            value = validate_token_value(raw_token.get("value"), index, role)
        else:
            raise RuntimeError(f"token {index} must be a string or an object with 'value'")
        normalized_tokens.append({"role": role, "value": value})

    refresh_interval = config.get("refresh_interval", 3600)
    if isinstance(refresh_interval, bool) or not isinstance(refresh_interval, int) or refresh_interval < 1:
        raise RuntimeError("token configuration 'refresh_interval' must be a positive integer")

    header_template = config.get("header_template")
    if header_template is not None:
        header_template = validate_header_template(header_template)

    return {
        "tokens": normalized_tokens,
        "refresh_interval": refresh_interval,
        "header_template": header_template,
    }


def create_token_artifacts(
    compile_dir: Path,
    token_config: Dict[str, Any],
    spec: Dict[str, Any],
) -> None:
    """Always create the token module; tokens may be an empty list."""
    header_template = token_config.get("header_template")
    warning: Optional[str] = None
    if header_template is None:
        header_template, warning = infer_header_template_from_spec(spec)
    header_template = validate_header_template(header_template)
    if warning is not None:
        print(f"Warning: {warning}")

    token_dir = compile_dir / "token"
    token_dir.mkdir(parents=True, exist_ok=True)
    token_data = {
        "header_template": header_template,
        "tokens": token_config.get("tokens", []),
    }
    tokens_path = token_dir / "tokens.json"
    tokens_path.write_text(json.dumps(token_data, indent=2) + "\n", encoding="utf-8")
    try:
        tokens_path.chmod(0o600)
    except OSError:
        pass

    module_path = token_dir / "get_path.py"
    module_path.write_text(TOKEN_MODULE_TEMPLATE, encoding="utf-8")


def target_settings_from_spec(spec: Dict[str, Any]) -> Dict[str, Any]:
    scheme: Optional[str] = None
    host: Optional[str] = None

    servers = spec.get("servers")
    if isinstance(servers, list):
        for server in servers:
            if not isinstance(server, dict):
                continue
            server_url = server.get("url")
            if not isinstance(server_url, str) or "://" not in server_url:
                continue
            parsed = urlsplit(server_url)
            if parsed.hostname:
                scheme = parsed.scheme.lower()
                host = parsed.netloc
                break

    if host is None and isinstance(spec.get("host"), str) and spec["host"].strip():
        host = spec["host"].strip()
        schemes = spec.get("schemes")
        if isinstance(schemes, list) and schemes:
            normalized = [str(item).lower() for item in schemes]
            scheme = "https" if "https" in normalized else normalized[0]

    if host is None and isinstance(spec.get("basePath"), str):
        base_path = spec["basePath"].strip()
        if "://" in base_path:
            parsed_base_path = urlsplit(base_path)
            if parsed_base_path.hostname:
                scheme = parsed_base_path.scheme.lower()
                host = parsed_base_path.netloc

    if host is None:
        return {
            "target_ip": None,
            "target_port": None,
            "host": None,
            "use_ssl": None,
        }

    parsed_host = urlsplit(f"//{host}")
    target_ip = parsed_host.hostname
    explicit_port = parsed_host.port
    if explicit_port is not None:
        target_port: Optional[int] = explicit_port
        host_header = host
    elif scheme == "https":
        target_port = 443
        host_header = host
    elif scheme == "http":
        target_port = 80
        host_header = host
    else:
        target_port = None
        host_header = host

    return {
        "target_ip": target_ip,
        "target_port": target_port,
        "host": host_header,
        "use_ssl": True if scheme == "https" else False if scheme == "http" else None,
    }


def custom_checker_paths() -> list[Path]:
    checker_dir = PROJECT_ROOT / "restler_bin" / "engine" / "checkers"
    return [
        checker_dir / "resource_existence_checker.py",
        checker_dir / "upload_file_checker.py",
    ]


def update_engine_settings(
    engine_settings_path: Path,
    api_spec: Path,
    token_config: Dict[str, Any],
    final_output_dir: Path,
) -> None:
    settings = validate_json_file(engine_settings_path, "engine_settings.json")
    spec = load_openapi_document(api_spec)
    target = target_settings_from_spec(spec)

    settings["no_tokens_in_logs"] = False
    settings["user_agent"] = "Our_Scheme_Fuzzer"
    settings["request_throttle_ms"] = 200
    settings["monitor_port"] = 8080
    settings["max_request_execution_time"] = 10
    settings["disable_cert_validation"] = True
    settings["max_combinations"] = 20
    settings["checkers"] = {
        "namespace_rule": {
            "mode": "normal",
            "trigger_on_dynamic_objects": True,
        }
    }

    # Use RESTler's native token-module authentication. Legacy top-level token
    # settings are removed so an old Compile directory cannot leak stale paths.
    settings.pop("token_refresh_cmd", None)
    settings.pop("token_refresh_interval", None)
    settings.pop("authentication", None)
    if token_config.get("tokens"):
        settings["authentication"] = {
            "token": {
                "module": {
                    "file": str(final_output_dir / "token" / "get_path.py"),
                    "function": "acquire_token",
                },
                "token_refresh_interval": token_config["refresh_interval"],
            }
        }
    else:
        print(
            "Warning: no API tokens were provided. The token module will be generated empty "
            "and engine authentication will remain disabled."
        )

    settings["target_ip"] = target["target_ip"]
    settings["target_port"] = target["target_port"]
    settings["host"] = target["host"]
    if target["use_ssl"] is None:
        settings["no_ssl"] = None
    else:
        settings["no_ssl"] = not target["use_ssl"]

    checkers = custom_checker_paths()
    missing_checkers = [str(path) for path in checkers if not path.is_file()]
    if missing_checkers:
        print("Warning: custom checkers not found:\n  " + "\n  ".join(missing_checkers))
    settings["custom_checkers"] = [str(path) for path in checkers if path.is_file()]

    write_json(engine_settings_path, settings)


def run_restler_compile(
    dotnet: str,
    restler_dir: Path,
    config_path: Path,
    work_dir: Path,
    env: Dict[str, str],
) -> None:
    work_dir.mkdir(parents=True, exist_ok=True)
    run(
        [dotnet, "Restler.dll", "compile", config_path, "--workingDirPath", work_dir],
        restler_dir,
        env,
    )


def validate_json_file(path: Path, description: str) -> Dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as error:
        raise RuntimeError(f"{description} was not generated: {path}") from error
    except json.JSONDecodeError as error:
        raise RuntimeError(f"{description} is not valid JSON: {path}") from error
    if not isinstance(value, dict):
        raise RuntimeError(f"{description} must contain a JSON object: {path}")
    return value


def _is_header_terminator(line: str) -> bool:
    return bool(
        re.fullmatch(
            r'\s*primitives\.restler_static_string\(\s*["\']\\r\\n["\']\s*\)\s*,?\s*',
            line,
        )
    )


def _custom_payload_tags(grammar: ast.Module) -> set[str]:
    tags: set[str] = set()
    custom_payload_functions = {
        "restler_custom_payload",
        "restler_custom_payload_header",
        "restler_custom_payload_query",
    }
    for node in ast.walk(grammar):
        if not isinstance(node, ast.Call):
            continue
        function = node.func
        if not isinstance(function, ast.Attribute) or function.attr not in custom_payload_functions:
            continue
        if node.args and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str):
            tags.add(node.args[0].value)
    return tags


def validate_upload_artifacts(grammar_path: Path, dictionary: Dict[str, Any]) -> None:
    grammar_text = grammar_path.read_text(encoding="utf-8")
    lines = grammar_text.splitlines()
    errors: list[str] = []

    multipart_lines = [
        index
        for index, line in enumerate(lines)
        if "primitives.restler_multipart_formdata(" in line
    ]
    for index in multipart_lines:
        if index + 1 >= len(lines) or not _is_header_terminator(lines[index + 1]):
            errors.append(
                "Every restler_multipart_formdata primitive must be immediately followed by "
                'primitives.restler_static_string("\\r\\n").'
            )
            break

    try:
        grammar = ast.parse(grammar_text, filename=str(grammar_path))
    except SyntaxError as error:
        raise RuntimeError(f"Generated grammar.py has invalid Python syntax: {error}") from error

    custom_tags = _custom_payload_tags(grammar)
    custom_section = dictionary.get("restler_custom_payload")
    if custom_tags:
        if not isinstance(custom_section, dict):
            errors.append("grammar uses restler_custom_payload but dict.json has no valid section")
        else:
            missing_tags = sorted(tag for tag in custom_tags if tag not in custom_section)
            if missing_tags:
                errors.append(
                    "dict.json is missing restler_custom_payload tags: " + ", ".join(missing_tags)
                )
            for tag in sorted(custom_tags & set(custom_section)):
                values = custom_section[tag]
                if not isinstance(values, list) or not values:
                    errors.append(f"restler_custom_payload tag '{tag}' must have a non-empty list")

    multipart_section = dictionary.get("restler_multipart_formdata", {})
    if multipart_section is None:
        multipart_section = {}
    if not isinstance(multipart_section, dict):
        errors.append("restler_multipart_formdata in dict.json must be an object")
    else:
        for field_name, payload_strings in multipart_section.items():
            if not isinstance(payload_strings, list):
                errors.append(f"restler_multipart_formdata field '{field_name}' must contain a list")
                continue
            for payload_string in payload_strings:
                if not isinstance(payload_string, str):
                    errors.append(f"multipart payload for '{field_name}' must be a JSON string")
                    continue
                try:
                    payloads = json.loads(payload_string)
                except json.JSONDecodeError:
                    errors.append(f"multipart payload for '{field_name}' is not valid JSON")
                    continue
                if not isinstance(payloads, list):
                    errors.append(f"multipart payload for '{field_name}' must decode to a list")
                    continue
                for payload in payloads:
                    if not isinstance(payload, dict):
                        errors.append(f"multipart payload item for '{field_name}' must be an object")
                        continue
                    content_disposition = payload.get("content-disposition")
                    datastream = payload.get("datastream")
                    if not isinstance(content_disposition, str) or not content_disposition:
                        errors.append(f"multipart payload for '{field_name}' lacks content-disposition")
                    if not isinstance(datastream, str) or not datastream:
                        errors.append(f"multipart payload for '{field_name}' lacks datastream")
                        continue
                    datastream_path = Path(datastream)
                    if not datastream_path.is_absolute():
                        datastream_path = grammar_path.parent / datastream_path
                    if not datastream_path.is_file():
                        errors.append(
                            f"multipart datastream does not exist for '{field_name}': {datastream}"
                        )

    if errors:
        raise RuntimeError("Upload artifact validation failed:\n  " + "\n  ".join(errors))


def validate_compile(
    output_dir: Path,
    annotation_file: Optional[Path],
    python: str,
    pyc_path: Path,
    token_config: Dict[str, Any],
) -> None:
    required_files = [
        "grammar.py",
        "grammar.json",
        "dict.json",
        "engine_settings.json",
        "dependencies.json",
    ]
    missing = [name for name in required_files if not (output_dir / name).is_file()]
    if missing:
        raise RuntimeError(f"RESTler compile output is missing files: {', '.join(missing)}")

    token_module = output_dir / "token" / "get_path.py"
    token_data_path = output_dir / "token" / "tokens.json"
    if not token_module.is_file() or not token_data_path.is_file():
        raise RuntimeError("Compile output must contain token/get_path.py and token/tokens.json")

    if annotation_file is not None:
        annotations = validate_json_file(annotation_file, "restler_annotations.json")
        if "x-restler-global-annotations" not in annotations:
            raise RuntimeError(
                "restler_annotations.json must contain the top-level key "
                "'x-restler-global-annotations'."
            )
    dictionary = validate_json_file(output_dir / "dict.json", "dict.json")
    validate_upload_artifacts(output_dir / "grammar.py", dictionary)

    token_data = validate_json_file(token_data_path, "tokens.json")
    header_template = validate_header_template(token_data.get("header_template"))
    stored_tokens = token_data.get("tokens")
    if not isinstance(stored_tokens, list):
        raise RuntimeError("tokens.json 'tokens' must contain a list")
    for index, token in enumerate(stored_tokens, start=1):
        if not isinstance(token, dict) or not str(token.get("value", "")).strip():
            raise RuntimeError(f"tokens.json token {index} must contain a non-empty 'value'")

    try:
        py_compile.compile(
            str(token_module),
            cfile=str(pyc_path.with_name("token_module_validation.pyc")),
            doraise=True,
        )
    except py_compile.PyCompileError as error:
        raise RuntimeError(f"Generated token/get_path.py has invalid Python syntax: {error}") from error

    previous_dont_write_bytecode = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    module_spec = importlib.util.spec_from_file_location("restguardian_token_module", token_module)
    if module_spec is None or module_spec.loader is None:
        raise RuntimeError("Could not import generated token/get_path.py")
    token_module_loaded = importlib.util.module_from_spec(module_spec)
    try:
        module_spec.loader.exec_module(token_module_loaded)
    finally:
        sys.dont_write_bytecode = previous_dont_write_bytecode
    token_output = token_module_loaded.acquire_token({}, lambda message: None)

    if not token_config.get("tokens"):
        if token_output is not None:
            raise RuntimeError("Empty token configuration must produce no authentication token")
    else:
        if not isinstance(token_output, str):
            raise RuntimeError("Generated token module did not return a token string")
        output_lines = token_output.splitlines()
        if len(output_lines) < 2:
            raise RuntimeError("Generated token module output is incomplete")
        try:
            metadata = json.loads(output_lines[0])
        except json.JSONDecodeError as error:
            raise RuntimeError("Generated token metadata is not valid JSON") from error
        if not isinstance(metadata, dict):
            raise RuntimeError("Generated token metadata must be a JSON object")
        token_blocks = [block for block in token_output.splitlines()[1:] if block != "---"]
        expected_headers = [
            header_template.format(token=str(item["value"]).strip())
            for item in token_config["tokens"]
        ]
        if token_blocks != expected_headers:
            raise RuntimeError("Generated token module output does not match tokens.json")

    try:
        py_compile.compile(str(output_dir / "grammar.py"), cfile=str(pyc_path), doraise=True)
    except py_compile.PyCompileError as error:
        raise RuntimeError(f"Generated grammar.py has invalid Python syntax: {error}") from error


def unique_backup_path(output_dir: Path, timestamp: str) -> Path:
    candidate = output_dir.with_name(f"{output_dir.name}_backup_{timestamp}")
    suffix = 1
    while candidate.exists():
        candidate = output_dir.with_name(f"{output_dir.name}_backup_{timestamp}_{suffix}")
        suffix += 1
    return candidate


def main() -> int:
    args = parse_args()
    api_spec = resolved(args.api_spec)
    output_dir = resolved(args.output_dir)
    restler_dir = resolved(args.restler_dir)
    oas_dir = resolved(args.oas_dir)
    llm_config = resolved(args.llm_config)
    dictionary = resolved(args.dictionary) if args.dictionary else None
    token_file = resolved(args.token_file) if args.token_file else None

    dependency_agent = oas_dir / "oas_dependency_agent.py"
    multipart_patch = oas_dir / "patch_multipart_grammar.py"
    restler_dll = restler_dir / "Restler.dll"

    required_paths = [api_spec, restler_dll, multipart_patch, llm_config]
    if args.dependency_analysis:
        required_paths.append(dependency_agent)
    if dictionary is not None:
        required_paths.append(dictionary)
    if token_file is not None:
        required_paths.append(token_file)
    missing_paths = [str(path) for path in required_paths if not path.is_file()]
    if missing_paths:
        raise RuntimeError("Missing required files:\n  " + "\n  ".join(missing_paths))
    if args.batch_size < 1:
        raise RuntimeError("--batch-size must be a positive integer")

    token_config = load_token_config(token_file)

    output_dir.parent.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    build_dir = output_dir.parent / f".{output_dir.name}_build_{timestamp}"
    build_dir.mkdir(parents=True)

    initial_output = build_dir / "Compile_initial"
    final_build_output = build_dir / "Compile"
    annotation_file = build_dir / "restler_annotations.json"
    initial_config = build_dir / "config.initial.json"
    annotated_config = build_dir / "config.annotated.json"
    rag_store = build_dir / ".oas_rag_store.json"
    pyc_path = build_dir / "grammar_validation.pyc"

    env = os.environ.copy()
    env["RESTGUARDIAN_LLM_CONFIG"] = str(llm_config)

    try:
        if args.dependency_analysis:
            print(f"[1/9] Initial RESTler compile: {api_spec}")
            write_json(
                initial_config,
                compiler_config(api_spec, initial_output, dictionary, None),
            )
            run_restler_compile(
                args.dotnet,
                restler_dir,
                initial_config,
                build_dir / "restler_work_initial",
                env,
            )
            if not (initial_output / "grammar.py").is_file():
                raise RuntimeError(f"Initial compile did not generate grammar.py in {initial_output}")

            print("[2/9] Generating RESTler annotations")
            dependency_command = [
                args.python,
                dependency_agent,
                api_spec,
                "--output",
                annotation_file,
                "--rag-store",
                rag_store,
                "--batch-size",
                str(args.batch_size),
            ]
            if args.no_llm:
                dependency_command.append("--no-llm")
            run(dependency_command, oas_dir, env)
            validate_json_file(annotation_file, "restler_annotations.json")

            print("[3/9] Recompiling RESTler with annotations")
            write_json(
                annotated_config,
                compiler_config(api_spec, final_build_output, dictionary, annotation_file),
            )
            run_restler_compile(
                args.dotnet,
                restler_dir,
                annotated_config,
                build_dir / "restler_work_final",
                env,
            )

            print("[4/9] Copying annotations into Compile output")
            shutil.copy2(annotation_file, final_build_output / "restler_annotations.json")
            print("[5/9] Generating authentication token module")
            create_token_artifacts(final_build_output, token_config, load_openapi_document(api_spec))
            print("[6/9] Updating engine settings")
            update_engine_settings(
                final_build_output / "engine_settings.json",
                api_spec,
                token_config,
                output_dir,
            )
        else:
            print(f"[1/5] RESTler compile: {api_spec}")
            write_json(
                initial_config,
                compiler_config(api_spec, final_build_output, dictionary, None),
            )
            run_restler_compile(
                args.dotnet,
                restler_dir,
                initial_config,
                build_dir / "restler_work_initial",
                env,
            )
            if not (final_build_output / "grammar.py").is_file():
                raise RuntimeError(f"Compile did not generate grammar.py in {final_build_output}")
            print("[2/6] Generating authentication token module")
            create_token_artifacts(final_build_output, token_config, load_openapi_document(api_spec))
            print("[3/6] Updating engine settings")
            update_engine_settings(
                final_build_output / "engine_settings.json",
                api_spec,
                token_config,
                output_dir,
            )

        if dictionary is not None:
            shutil.copy2(dictionary, final_build_output / "defaultDict.json")

        multipart_step = "[7/9]" if args.dependency_analysis else "[4/6]"
        print(f"{multipart_step} Patching OAS file-upload endpoints")
        multipart_command = [
            args.python,
            multipart_patch,
            api_spec,
            "--grammar",
            final_build_output / "grammar.py",
            "--dict",
            final_build_output / "dict.json",
        ]
        if args.no_llm:
            multipart_command.append("--no-llm")
        if args.patch_avatars:
            multipart_command.append("--patch-avatars")
        run(multipart_command, oas_dir, env)

        validation_step = "[8/9]" if args.dependency_analysis else "[5/6]"
        print(f"{validation_step} Validating generated Compile directory")
        validate_compile(
            final_build_output,
            annotation_file if args.dependency_analysis else None,
            args.python,
            pyc_path,
            token_config,
        )

        final_dictionary = output_dir / "defaultDict.json" if dictionary is not None else None
        final_annotation = (
            output_dir / "restler_annotations.json" if args.dependency_analysis else None
        )
        write_json(
            final_build_output / "config.json",
            compiler_config(
                api_spec,
                output_dir,
                final_dictionary,
                final_annotation,
            ),
        )

        deployment_step = "[9/9]" if args.dependency_analysis else "[6/6]"
        print(f"{deployment_step} Deploying final Compile directory: {output_dir}")
        backup_dir = None
        if output_dir.exists():
            backup_dir = unique_backup_path(output_dir, timestamp)
            output_dir.rename(backup_dir)
        try:
            final_build_output.rename(output_dir)
        except Exception:
            if backup_dir is not None and backup_dir.exists() and not output_dir.exists():
                backup_dir.rename(output_dir)
            raise

        print(f"Compile directory is ready: {output_dir}")
        if backup_dir is not None:
            print(f"Previous Compile directory was backed up to: {backup_dir}")

        if not args.keep_build:
            shutil.rmtree(build_dir)
        else:
            print(f"Intermediate build directory kept: {build_dir}")
        return 0
    except Exception as error:
        print(f"Build failed: {error}", file=sys.stderr)
        print(f"Intermediate files were kept for debugging: {build_dir}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
