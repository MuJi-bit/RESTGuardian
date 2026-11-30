# LLM Configuration

All engine LLM clients read `restler_bin/engine/llm_config.json`.
Copy `llm_config.example.json` to `llm_config.json` for a new deployment; `llm_config.json` is ignored by Git so an inline API key is not accidentally committed.

## Key fields

- `api_key`: optional inline API key. Prefer leaving this null and using the environment variable.
- `api_key_env`: environment variable checked before `api_key`. `OPENAI_API_KEY` is used as a fallback.
- `base_url`: OpenAI-compatible API endpoint.
- `model`: model name sent to the provider.
- `timeout_seconds` and `max_retries`: client transport settings.
- `temperatures`: per-use temperature values. `null` uses the provider default.
- `response_format`: provider response-format option, or `null` to disable JSON mode.
- `extra_body`: provider-specific request body extensions.
- `agent_max_tokens`: token limit for the LangChain checker agent.
- `default_headers`: optional HTTP headers passed to the provider.

Override the config path with `RESTGUARDIAN_LLM_CONFIG`.

## Call sites

- `utils/readJson.py`: `clusteringAPI` and `determineAPICategory` classify Swagger operations.
- `engine/core/llm_guide_module.py`: correction generation, correction regeneration, and immediate request or URL repair.
- `checkers/upload_file_checker.py`: LangChain tool-calling agent for upload-endpoint verification.

The config loader is `llm_config.py`. Existing code should use `create_openai_client()`, `get_chat_openai_kwargs()`, or `get_llm_request_options()` rather than constructing clients directly.
