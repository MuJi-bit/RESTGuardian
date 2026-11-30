"""Central configuration for LLM clients used by the RESTler engine."""

from __future__ import annotations

import json
import os
import threading
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Optional


DEFAULT_CONFIG_FILE = Path(__file__).with_name("llm_config.json")
CONFIG_FILE_ENV = "RESTGUARDIAN_LLM_CONFIG"
DEFAULT_API_KEY_ENV = "RESTGUARDIAN_LLM_API_KEY"


class LLMConfigError(RuntimeError):
    """Raised when the LLM configuration is missing or invalid."""


@dataclass(frozen=True)
class LLMSettings:
    api_key: Optional[str]
    api_key_env: str
    base_url: str
    model: str
    organization: Optional[str]
    timeout_seconds: float
    max_retries: int
    temperatures: Dict[str, Optional[float]]
    response_format: Optional[Dict[str, Any]]
    extra_body: Optional[Dict[str, Any]]
    default_headers: Optional[Dict[str, str]]
    agent_max_tokens: Optional[int]


_settings_lock = threading.Lock()
_cached_settings: Optional[LLMSettings] = None


def _config_path() -> Path:
    configured_path = os.environ.get(CONFIG_FILE_ENV)
    if configured_path:
        return Path(os.path.expandvars(configured_path)).expanduser()
    return DEFAULT_CONFIG_FILE


def _read_config() -> Dict[str, Any]:
    path = _config_path()
    try:
        with path.open("r", encoding="utf-8") as config_file:
            config = json.load(config_file)
    except FileNotFoundError:
        raise LLMConfigError(f"LLM config file not found: {path}") from None
    except json.JSONDecodeError as error:
        raise LLMConfigError(f"Invalid JSON in LLM config file {path}: {error}") from None

    if not isinstance(config, dict):
        raise LLMConfigError(f"LLM config file {path} must contain a JSON object")
    return config


def _required_string(config: Dict[str, Any], key: str) -> str:
    value = config.get(key)
    if not isinstance(value, str) or not value.strip():
        raise LLMConfigError(f"LLM config field '{key}' must be a non-empty string")
    return value


def _optional_string(config: Dict[str, Any], key: str) -> Optional[str]:
    value = config.get(key)
    if value is None or value == "":
        return None
    if not isinstance(value, str):
        raise LLMConfigError(f"LLM config field '{key}' must be a string or null")
    return value


def _positive_number(config: Dict[str, Any], key: str, minimum: float) -> float:
    value = config.get(key)
    if isinstance(value, bool) or not isinstance(value, (int, float)) or value < minimum:
        raise LLMConfigError(f"LLM config field '{key}' must be a number >= {minimum}")
    return float(value)


def _optional_mapping(config: Dict[str, Any], key: str) -> Optional[Dict[str, Any]]:
    value = config.get(key)
    if value is None or value == {}:
        return None
    if not isinstance(value, dict):
        raise LLMConfigError(f"LLM config field '{key}' must be an object or null")
    return value


def _temperatures(config: Dict[str, Any]) -> Dict[str, Optional[float]]:
    value = config.get("temperatures", {})
    if not isinstance(value, dict):
        raise LLMConfigError("LLM config field 'temperatures' must be an object")

    temperatures: Dict[str, Optional[float]] = {}
    for name, temperature in value.items():
        if not isinstance(name, str):
            raise LLMConfigError("Temperature names must be strings")
        if temperature is None:
            temperatures[name] = None
            continue
        if isinstance(temperature, bool) or not isinstance(temperature, (int, float)):
            raise LLMConfigError(f"Temperature '{name}' must be a number or null")
        if not 0 <= temperature <= 2:
            raise LLMConfigError(f"Temperature '{name}' must be between 0 and 2")
        temperatures[name] = float(temperature)
    return temperatures


def _resolve_api_key(config: Dict[str, Any]) -> Optional[str]:
    api_key_env = config.get("api_key_env", DEFAULT_API_KEY_ENV)
    if not isinstance(api_key_env, str) or not api_key_env:
        raise LLMConfigError("LLM config field 'api_key_env' must be a non-empty string")

    inline_key = config.get("api_key")
    if inline_key is not None and not isinstance(inline_key, str):
        raise LLMConfigError("LLM config field 'api_key' must be a string or null")

    api_key = os.environ.get(api_key_env) or inline_key or os.environ.get("OPENAI_API_KEY")
    return api_key or None


def load_llm_settings(force_reload: bool = False) -> LLMSettings:
    """Load settings from llm_config.json, with environment overrides."""
    global _cached_settings

    with _settings_lock:
        if _cached_settings is not None and not force_reload:
            return _cached_settings

        config = _read_config()
        response_format = _optional_mapping(config, "response_format")
        extra_body = _optional_mapping(config, "extra_body")
        default_headers = _optional_mapping(config, "default_headers")

        agent_max_tokens = config.get("agent_max_tokens")
        if agent_max_tokens is not None:
            if isinstance(agent_max_tokens, bool) or not isinstance(agent_max_tokens, int) or agent_max_tokens < 1:
                raise LLMConfigError("LLM config field 'agent_max_tokens' must be a positive integer or null")

        settings = LLMSettings(
            api_key=_resolve_api_key(config),
            api_key_env=config.get("api_key_env", DEFAULT_API_KEY_ENV),
            base_url=_required_string(config, "base_url"),
            model=_required_string(config, "model"),
            organization=_optional_string(config, "organization"),
            timeout_seconds=_positive_number(config, "timeout_seconds", 0),
            max_retries=int(_positive_number(config, "max_retries", 0)),
            temperatures=_temperatures(config),
            response_format=response_format,
            extra_body=extra_body,
            default_headers=default_headers,
            agent_max_tokens=agent_max_tokens,
        )
        _cached_settings = settings
        return settings


def get_llm_settings(force_reload: bool = False) -> LLMSettings:
    return load_llm_settings(force_reload=force_reload)


def create_openai_client():
    """Create an OpenAI-compatible client from the central LLM config."""
    settings = get_llm_settings()
    if not settings.api_key:
        raise LLMConfigError(
            "No LLM API key configured. Set 'api_key' in llm_config.json or export "
            f"{settings.api_key_env} (or OPENAI_API_KEY)."
        )

    from openai import OpenAI

    client_options = {
        "api_key": settings.api_key,
        "base_url": settings.base_url,
        "timeout": settings.timeout_seconds,
        "max_retries": settings.max_retries,
    }
    if settings.organization:
        client_options["organization"] = settings.organization
    if settings.default_headers:
        client_options["default_headers"] = dict(settings.default_headers)

    return OpenAI(**client_options)


def get_chat_openai_kwargs() -> Dict[str, Any]:
    """Return LangChain ChatOpenAI constructor arguments from central config."""
    settings = get_llm_settings()
    if not settings.api_key:
        raise LLMConfigError(
            "No LLM API key configured. Set 'api_key' in llm_config.json or export "
            f"{settings.api_key_env} (or OPENAI_API_KEY)."
        )

    options: Dict[str, Any] = {
        "model": settings.model,
        "api_key": settings.api_key,
        "base_url": settings.base_url,
        "timeout": settings.timeout_seconds,
        "max_retries": settings.max_retries,
    }
    if settings.organization:
        options["organization"] = settings.organization
    if settings.default_headers:
        options["default_headers"] = dict(settings.default_headers)
    if settings.agent_max_tokens is not None:
        options["max_tokens"] = settings.agent_max_tokens
    if settings.extra_body:
        options["extra_body"] = dict(settings.extra_body)
    return options


def get_llm_request_options(
    temperature_key: Optional[str] = None,
    use_response_format: bool = False,
    include_max_tokens: bool = False,
) -> Dict[str, Any]:
    """Return shared chat.completions.create arguments from central config."""
    settings = get_llm_settings()
    options: Dict[str, Any] = {"model": settings.model}

    if temperature_key is not None:
        if temperature_key not in settings.temperatures:
            raise LLMConfigError(f"Temperature '{temperature_key}' is not configured")
        temperature = settings.temperatures[temperature_key]
        if temperature is not None:
            options["temperature"] = temperature

    if use_response_format and settings.response_format:
        options["response_format"] = dict(settings.response_format)
    if include_max_tokens and settings.agent_max_tokens is not None:
        options["max_tokens"] = settings.agent_max_tokens
    if settings.extra_body:
        options["extra_body"] = dict(settings.extra_body)
    return options


def get_config_file_path() -> Path:
    return _config_path()
