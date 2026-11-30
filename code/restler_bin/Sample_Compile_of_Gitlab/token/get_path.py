#!/usr/bin/env python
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
    return json.dumps(metadata) + "\n" + "\n---\n".join(token_headers)


def main():
    result = acquire_token({}, print)
    if result is None:
        print("No authentication tokens are configured.")
        return
    print(result)


if __name__ == "__main__":
    main()
