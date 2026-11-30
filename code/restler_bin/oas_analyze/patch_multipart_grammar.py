#!/usr/bin/env python
"""Patch RESTler grammar.py and dict.json for OAS upload and form endpoints.

This script:
1. Parses an OAS JSON/YAML spec and classifies upload endpoints by OAS encoding
2. Uses LLM (via OpenAI) to infer the expected file type for each endpoint
3. Generates minimal test upload files matching each inferred type
4. Patches multipart, raw-binary, JSON base64, and form-urlencoded primitives
5. Patches dict.json with the matching payload configurations
6. Optionally patches heuristic avatar/base64 endpoints

Usage:
    py -3.12 patch_multipart_grammar.py \
        --spec gitea.json \
        --grammar ../Compile/grammar.py \
        --dict ../Compile/dict.json
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import re
import struct
import sys
from pathlib import Path
from typing import Any

import yaml


HTTP_METHODS = {"get", "put", "post", "delete", "patch", "options", "head", "trace"}
ID_HINTS = ("id", "uuid", "key", "iid")

_ENGINE_DIR = Path(__file__).resolve().parents[1] / "engine"
if str(_ENGINE_DIR) not in sys.path:
    sys.path.insert(0, str(_ENGINE_DIR))

from llm_config import create_openai_client, get_llm_settings


# ===== OAS Parsing Utilities =====

def load_spec(path: str) -> dict[str, Any]:
    spec_path = Path(path)
    with spec_path.open("r", encoding="utf-8") as source:
        if spec_path.suffix.lower() in {".yaml", ".yml"}:
            return yaml.safe_load(source)
        return json.load(source)


def resolve_ref(spec: dict[str, Any], value: Any) -> Any:
    if not isinstance(value, dict) or "$ref" not in value:
        return value
    ref = value["$ref"]
    if not ref.startswith("#/"):
        return value
    current: Any = spec
    for part in ref[2:].split("/"):
        current = current[part.replace("~1", "/").replace("~0", "~")]
    return current


def dereference(spec: dict[str, Any], value: Any, depth: int = 0) -> Any:
    if depth > 20:
        return value
    value = resolve_ref(spec, value)
    if isinstance(value, dict):
        return {key: dereference(spec, item, depth + 1) for key, item in value.items()}
    if isinstance(value, list):
        return [dereference(spec, item, depth + 1) for item in value]
    return value


# ===== Upload Endpoint Detection =====

def _base_endpoint(method: str, path: str, operation: dict[str, Any]) -> dict[str, Any]:
    return {
        "method": method.upper(),
        "path": path,
        "operation_id": operation.get("operationId", ""),
        "summary": operation.get("summary", ""),
        "description": operation.get("description", ""),
        "tags": operation.get("tags", []),
    }


def _file_properties(schema: dict[str, Any]) -> list[dict[str, Any]]:
    """Return top-level schema properties that represent a binary part."""
    properties = schema.get("properties", {})
    if not isinstance(properties, dict):
        return []

    required = schema.get("required", [])
    fields = []
    for name, value in properties.items():
        if not isinstance(value, dict):
            continue
        if (
            value.get("format") in ("binary", "base64")
            or value.get("type") == "file"
            or value.get("contentEncoding") == "base64"
        ):
            fields.append({"name": name, "required": name in required})
    return fields


def _is_raw_media_type(media_type: str, schema: dict[str, Any]) -> bool:
    normalized = media_type.split(";", 1)[0].strip().lower()
    if normalized == "application/octet-stream":
        return True
    if normalized in (
        "application/json",
        "multipart/form-data",
        "application/x-www-form-urlencoded",
        "text/plain",
        "text/csv",
        "text/html",
        "text/xml",
    ):
        return False
    if normalized.startswith("image/") or normalized.startswith("audio/") or normalized.startswith("video/"):
        return True
    if normalized in {
        "application/pdf",
        "application/zip",
        "application/x-zip-compressed",
        "application/gzip",
        "application/x-gzip",
        "application/x-tar",
        "application/java-archive",
    }:
        return True
    return _is_binary_schema(schema)


def _is_binary_schema(schema: dict[str, Any]) -> bool:
    return (
        schema.get("format") in ("binary", "base64")
        or schema.get("type") == "file"
    )


def _multipart_file_fields(schema: dict[str, Any]) -> list[dict[str, Any]]:
    fields = _file_properties(schema)
    if fields:
        return fields
    if _is_binary_schema(schema):
        return [{"name": "file", "required": True}]
    return []


def _scalar_form_fields_from_schema(schema: dict[str, Any]) -> list[dict[str, Any]]:
    """Return scalar properties required by an urlencoded form schema."""
    properties = schema.get("properties", {})
    if not isinstance(properties, dict):
        return []

    required = schema.get("required", [])
    if not isinstance(required, list):
        required = []

    fields = []
    for name, value in properties.items():
        if not isinstance(value, dict) or value.get("type") in {"object", "array", "file"}:
            continue
        if name not in required:
            continue
        fields.append(
            {
                "name": str(name),
                "required": True,
                "type": value.get("type", "string"),
                "enum": value.get("enum", []),
            }
        )
    return fields


def _json_base64_fields(schema: dict[str, Any]) -> list[str]:
    fields = []
    for name, value in schema.get("properties", {}).items():
        if not isinstance(value, dict):
            continue
        if value.get("format") in ("byte", "base64") or value.get("contentEncoding") == "base64":
            fields.append(name)
    return fields


def find_upload_endpoints(spec: dict[str, Any]) -> list[dict[str, Any]]:
    """Find file-upload endpoints and classify them by their OAS encoding.

    Classification is based on the request media type, not only on the schema:
    multipart/form-data uses a multipart primitive; non-JSON binary media types
    use a raw body; JSON fields with byte/base64 format use a base64 string.
    """
    results: list[dict[str, Any]] = []
    spec_version = "swagger2" if "swagger" in spec else "openapi3"

    for path, path_item in spec.get("paths", {}).items():
        if not isinstance(path_item, dict):
            continue

        for method, operation in path_item.items():
            if method.lower() not in HTTP_METHODS or not isinstance(operation, dict):
                continue

            if spec_version == "swagger2":
                consumes = operation.get("consumes", path_item.get("consumes", spec.get("consumes", [])))
                if consumes is None:
                    consumes = []
                normalized_consumes = {
                    str(item).split(";", 1)[0].strip().lower() for item in consumes if item is not None
                }

                file_fields = []
                query_params = []
                for parameter in operation.get("parameters", []):
                    parameter = dereference(spec, parameter)
                    if parameter.get("in") == "formData" and parameter.get("type") == "file":
                        file_fields.append(
                            {
                                "name": parameter.get("name", "file"),
                                "required": parameter.get("required", False),
                            }
                        )
                    elif parameter.get("in") == "query":
                        query_params.append(
                            {
                                "name": parameter.get("name"),
                                "required": parameter.get("required", False),
                            }
                        )

                if file_fields and "multipart/form-data" in normalized_consumes:
                    endpoint = _base_endpoint(method, path, operation)
                    endpoint.update(
                        {
                            "upload_kind": "multipart",
                            "file_fields": file_fields,
                            "query_params": query_params,
                            "spec_version": "swagger2",
                            "media_type": "multipart/form-data",
                        }
                    )
                    results.append(endpoint)
                    continue

                for parameter in operation.get("parameters", []):
                    parameter = dereference(spec, parameter)
                    if parameter.get("in") != "body":
                        continue
                    schema = dereference(spec, parameter.get("schema", {}))
                    for field_name in _json_base64_fields(schema):
                        endpoint = _base_endpoint(method, path, operation)
                        endpoint.update(
                            {
                                "upload_kind": "base64_json",
                                "field_name": field_name,
                                "spec_version": "swagger2",
                                "media_type": "application/json",
                            }
                        )
                        results.append(endpoint)
                continue

            request_body = operation.get("requestBody")
            if not isinstance(request_body, dict):
                continue
            request_body = dereference(spec, request_body)
            content = request_body.get("content", {})
            if not isinstance(content, dict):
                continue

            for media_type, media_entry in content.items():
                if not isinstance(media_type, str):
                    continue
                normalized_media = media_type.split(";", 1)[0].strip().lower()
                media = dereference(spec, media_entry or {})
                schema = dereference(spec, media.get("schema", {}))

                if normalized_media == "multipart/form-data":
                    file_fields = _multipart_file_fields(schema)
                    if file_fields:
                        endpoint = _base_endpoint(method, path, operation)
                        endpoint.update(
                            {
                                "upload_kind": "multipart",
                                "file_fields": file_fields,
                                "query_params": [],
                                "spec_version": "openapi3",
                                "media_type": "multipart/form-data",
                            }
                        )
                        results.append(endpoint)
                        break
                    continue

                if normalized_media == "application/json" or normalized_media.endswith("+json"):
                    base64_fields = _json_base64_fields(schema)
                    if base64_fields:
                        for field_name in base64_fields:
                            endpoint = _base_endpoint(method, path, operation)
                            endpoint.update(
                                {
                                    "upload_kind": "base64_json",
                                    "field_name": field_name,
                                    "spec_version": "openapi3",
                                    "media_type": normalized_media,
                                }
                            )
                            results.append(endpoint)
                        break
                    continue

                if _is_raw_media_type(media_type, schema):
                    endpoint = _base_endpoint(method, path, operation)
                    endpoint.update(
                        {
                            "upload_kind": "raw_binary",
                            "file_fields": [{"name": "body", "required": True}],
                            "spec_version": "openapi3",
                            "media_type": normalized_media,
                            "schema_format": schema.get("format", ""),
                        }
                    )
                    results.append(endpoint)
                    break

    return results


def find_form_urlencoded_endpoints(spec: dict[str, Any]) -> list[dict[str, Any]]:
    """Find endpoints whose required body fields use urlencoded form encoding."""
    results: list[dict[str, Any]] = []
    spec_version = "swagger2" if "swagger" in spec else "openapi3"

    for path, path_item in spec.get("paths", {}).items():
        if not isinstance(path_item, dict):
            continue

        for method, operation in path_item.items():
            if method.lower() not in HTTP_METHODS or not isinstance(operation, dict):
                continue

            fields: list[dict[str, Any]] = []
            media_type = "application/x-www-form-urlencoded"

            if spec_version == "swagger2":
                consumes = operation.get("consumes", path_item.get("consumes", spec.get("consumes", [])))
                if consumes is None:
                    consumes = []
                normalized_consumes = {
                    str(item).split(";", 1)[0].strip().lower() for item in consumes if item is not None
                }
                if media_type not in normalized_consumes:
                    continue

                for parameter in operation.get("parameters", []):
                    parameter = dereference(spec, parameter)
                    if (
                        parameter.get("in") == "formData"
                        and parameter.get("required", False)
                        and parameter.get("type") != "file"
                    ):
                        fields.append(
                            {
                                "name": str(parameter.get("name", "")),
                                "required": True,
                                "type": parameter.get("type", "string"),
                                "enum": parameter.get("enum", []),
                            }
                        )
            else:
                request_body = operation.get("requestBody")
                if not isinstance(request_body, dict):
                    continue
                request_body = dereference(spec, request_body)
                content = request_body.get("content", {})
                media_entry = content.get(media_type)
                if not isinstance(media_entry, dict):
                    continue
                schema = dereference(spec, media_entry.get("schema", {}))
                fields = _scalar_form_fields_from_schema(schema)

            if not fields:
                continue

            endpoint = _base_endpoint(method, path, operation)
            endpoint.update(
                {
                    "form_kind": "urlencoded",
                    "fields": fields,
                    "spec_version": spec_version,
                    "media_type": media_type,
                }
            )
            results.append(endpoint)

    return results


def find_multipart_endpoints(spec: dict[str, Any]) -> list[dict[str, Any]]:
    """Compatibility wrapper returning only multipart endpoints."""
    return [endpoint for endpoint in find_upload_endpoints(spec) if endpoint["upload_kind"] == "multipart"]


def find_base64_json_endpoints(spec: dict[str, Any]) -> list[dict[str, Any]]:
    """Find JSON request bodies containing byte/base64 fields."""
    return [endpoint for endpoint in find_upload_endpoints(spec) if endpoint["upload_kind"] == "base64_json"]


def find_avatar_endpoints(spec: dict[str, Any]) -> list[dict[str, Any]]:
    """Find endpoints with JSON body containing base64-encoded fields (like avatars)."""
    results = []
    definitions = spec.get("definitions", spec.get("components", {}).get("schemas", {}))

    for path, path_item in spec.get("paths", {}).items():
        if not isinstance(path_item, dict):
            continue

        for method, operation in path_item.items():
            if method.lower() not in ("post", "put", "patch"):
                continue

            for param in operation.get("parameters", []):
                param = dereference(spec, param)
                if param.get("in") == "body":
                    schema = dereference(spec, param.get("schema", {}))
                    props = schema.get("properties", {})
                    for pname, pval in props.items():
                        pval = dereference(spec, pval)
                        desc = pval.get("description", "").lower()
                        likely_image = "image" in pname.lower() or "avatar" in pname.lower()
                        if ("base64" in desc or likely_image) and pval.get("type") == "string":
                            results.append({
                                "method": method.upper(),
                                "path": path,
                                "field_name": pname,
                                "operation_id": operation.get("operationId", ""),
                                "summary": operation.get("summary", ""),
                                "description": desc,
                            })

    return results


# ===== LLM File Type Inference =====

def infer_file_types_with_llm(endpoints: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """Use LLM to infer expected file types for each multipart or raw endpoint.

    Returns dict mapping "<METHOD> <path>::<field>" to file type information.
    """
    settings = get_llm_settings()
    if not settings.api_key:
        return fallback_file_types(endpoints)

    client = create_openai_client()

    # Batch all endpoints in one LLM call
    system = (
        "You analyze API endpoints for fuzzing purposes. Return JSON only. "
        "For each multipart or raw-binary upload endpoint, infer the expected file type "
        "(e.g. png, jpg, gif for avatars; txt, pdf, doc for attachments; "
        "zip, gz for archives; tar for bundled files). Consider the endpoint path, tags, summary, "
        "and field name to determine the most likely accepted file type. "
        "Release asset endpoints typically accept zip or gz archives. "
        "Attachment endpoints typically accept txt or pdf. "
        "Avatar endpoints typically accept png or jpg. "
        "Also suggest a filename for a minimal valid test file."
    )

    batch_info = []
    for ep in endpoints:
        for ff in ep["file_fields"]:
            key = payload_key(ep, ff)
            batch_info.append({
                "payload_key": key,
                "endpoint_key": f"{ep['method']} {ep['path']}",
                "field_name": ff["name"],
                "path": ep["path"],
                "method": ep["method"],
                "summary": ep.get("summary", ""),
                "description": ep.get("description", "")[:100],
                "tags": ep.get("tags", []),
            })

    user = json.dumps({
        "endpoints": batch_info,
        "required_output": {
            "results": [
                {"payload_key": "str", "field_name": "str", "file_type": "str (e.g. png/jpg/txt/pdf/zip/gz)",
                 "filename": "str (e.g. test_upload.png / test_upload.zip)", "reason": "str"}
            ]
        }
    }, ensure_ascii=False)

    request_options: dict[str, Any] = {
        "model": settings.model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        "temperature": settings.temperatures.get("multipart", 0),
    }
    if settings.response_format is not None:
        request_options["response_format"] = settings.response_format

    try:
        response = client.chat.completions.create(
            **request_options,
        )
        content = response.choices[0].message.content or "{}"
        result = json.loads(content)
    except Exception as e:
        print(f"LLM call failed: {e}. Using fallback defaults.")
        result = {}

    results = fallback_file_types(endpoints)
    # Fallback defaults
    default_types = {"avatar": "png", "image": "png", "photo": "jpg", "logo": "png"}

    if isinstance(result, dict) and isinstance(result.get("results"), list):
        for item in result["results"]:
            key = item.get("payload_key", "") or item.get("endpoint_key", "")
            if key:
                results[key] = {
                    "file_type": item.get("file_type", "txt"),
                    "filename": item.get("filename", "test_upload.txt"),
                    "field_name": item.get("field_name", "file"),
                }
    print(f"LLM file type inference results: {results}")
    return results


def fallback_file_types(endpoints: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    results = {}
    for endpoint in endpoints:
        media_type = endpoint.get("media_type", "").split(";", 1)[0].strip().lower()
        for field in endpoint["file_fields"]:
            if media_type in ("image/png", "png"):
                file_type = "png"
            elif media_type in ("image/jpeg", "image/jpg", "jpg", "jpeg"):
                file_type = "jpg"
            elif media_type in ("image/gif", "gif"):
                file_type = "gif"
            elif media_type in ("application/pdf", "pdf"):
                file_type = "pdf"
            elif media_type in ("application/zip", "application/x-zip-compressed", "zip"):
                file_type = "zip"
            elif media_type in ("application/gzip", "application/x-gzip", "gz", "gzip"):
                file_type = "gz"
            else:
                hint = " ".join(
                    [
                        endpoint.get("path", ""),
                        endpoint.get("summary", ""),
                        endpoint.get("description", ""),
                        " ".join(str(tag) for tag in endpoint.get("tags", [])),
                        field.get("name", ""),
                    ]
                ).lower()
                if "avatar" in hint or "image" in hint or "photo" in hint or "logo" in hint:
                    file_type = "png"
                elif "plugin" in hint and "jar" in hint:
                    file_type = "jar"
                elif "theme" in hint or "backup" in hint or "archive" in hint or "bundle" in hint:
                    file_type = "zip"
                elif "pdf" in hint:
                    file_type = "pdf"
                elif "text" in hint:
                    file_type = "txt"
                else:
                    file_type = "txt"

            results[payload_key(endpoint, field)] = {
                "file_type": file_type,
                "filename": f"test_upload.{file_type}",
                "field_name": field["name"],
            }
    return results


def payload_key(endpoint: dict[str, Any], field: dict[str, Any]) -> str:
    return f"{endpoint['method']} {endpoint['path']}::{field['name']}"


# ===== Test File Generation =====

def generate_minimal_png() -> bytes:
    """Generate a minimal valid 1x1 white PNG file."""
    # Minimal PNG: 8-byte signature + IHDR + IDAT + IEND
    signature = b'\x89PNG\r\n\x1a\n'
    # IHDR: 1x1, 8-bit RGB
    ihdr_data = struct.pack('>IIBBBBB', 1, 1, 8, 2, 0, 0, 0)  # width, height, bit_depth, color_type, compression, filter, interlace
    ihdr_crc = _crc32(b'IHDR' + ihdr_data)
    ihdr = struct.pack('>I', 13) + b'IHDR' + ihdr_data + struct.pack('>I', ihdr_crc & 0xffffffff)
    # IDAT: filter byte 0 + single white pixel RGB (255,255,255)
    raw_data = b'\x00\xff\xff\xff'
    compressed = _zlib_compress(raw_data)
    idat_crc = _crc32(b'IDAT' + compressed)
    idat = struct.pack('>I', len(compressed)) + b'IDAT' + compressed + struct.pack('>I', idat_crc & 0xffffffff)
    # IEND
    iend_crc = _crc32(b'IEND')
    iend = struct.pack('>I', 0) + b'IEND' + struct.pack('>I', iend_crc & 0xffffffff)
    return signature + ihdr + idat + iend


def _crc32(data: bytes) -> int:
    import zlib
    return zlib.crc32(data)


def _zlib_compress(data: bytes) -> bytes:
    import zlib
    return zlib.compress(data)


def safe_filename(filename: str) -> str:
    """Normalize an LLM-provided filename to a safe basename."""
    basename = Path(filename).name
    sanitized = re.sub(r"[^A-Za-z0-9_.-]+", "_", basename).strip("._")
    return sanitized or "test_upload.txt"


def generate_test_file(file_type: str, filename: str, output_dir: Path) -> Path:
    """Generate a minimal valid test file for the given type."""
    filepath = output_dir / safe_filename(filename)

    if file_type in ("png", "image/png"):
        filepath.write_bytes(generate_minimal_png())
    elif file_type in ("jpg", "jpeg", "image/jpeg"):
        # Minimal JPEG (too complex to generate manually, use a simple binary approximation)
        # Use PNG instead as it's universally accepted
        filepath = output_dir / safe_filename(
            filename.replace(".jpg", ".png").replace(".jpeg", ".png")
        )
        filepath.write_bytes(generate_minimal_png())
    elif file_type in ("gif", "image/gif"):
        # GIF87a minimal: header + LSD + GCT + image descriptor + data + trailer
        gif = b'GIF87a' + b'\x01\x00\x01\x00\x80\x00\x00\xff\xff\xff'
        gif += b'\x2c\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02\x44\x01\x00'
        gif += b'\x3b'
        filepath.write_bytes(gif)
    elif file_type in ("pdf", "application/pdf"):
        pdf = b'%PDF-1.0\n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj\n'
        pdf += b'2 0 obj<</Type/Pages/Kids[3 0 R]/Count 1>>endobj\n'
        pdf += b'3 0 obj<</Type/Page/MediaBox[0 0 1 1]>>endobj\n'
        pdf += b'xref\n0 4\n0000000000 65535 f \n'
        pdf += b'trailer<</Size 4/Root 1 0 R>>\nstartxref\n0\n%%EOF\n'
        filepath.write_bytes(pdf)
    elif file_type in ("zip", "application/zip", "application/x-zip-compressed"):
        import zipfile, io
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as zf:
            zf.writestr('test.txt', 'test file content for RESTler fuzzing\n')
        buf.seek(0)
        filepath.write_bytes(buf.read())
    elif file_type in ("jar", "application/java-archive"):
        import zipfile, io
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as zf:
            zf.writestr('META-INF/MANIFEST.MF', 'Manifest-Version: 1.0\n')
        buf.seek(0)
        filepath.write_bytes(buf.read())
    elif file_type in ("gz", "gzip", "application/gzip", "application/x-gzip"):
        import gzip
        data = gzip.compress(b'test file content for RESTler fuzzing\n')
        filepath.write_bytes(data)
    elif file_type in ("txt", "text/plain", "text", "doc", "docx"):
        filepath.write_text("test file content for RESTler fuzzing\n", encoding="utf-8")
    else:
        # Default: plain text
        filepath.write_text("test file content for RESTler fuzzing\n", encoding="utf-8")

    print(f"Generated test file: {filepath} (type={file_type})")
    return filepath


# ===== Grammar.py Patching =====

def find_request_block(grammar_text: str, endpoint_path: str, method: str) -> tuple[int, int] | None:
    """Find a request block in grammar.py by endpoint path and method.

    Returns (start_line, end_line) of the block, or None if not found.
    Line numbers are 0-indexed in the text split by lines.
    """
    lines = grammar_text.split('\n')
    # Find the comment line: # Endpoint: <path>, method: <Method>
    comment_pattern = f"# Endpoint: {endpoint_path}, method: {method.capitalize()}"
    start_idx = None
    for i, line in enumerate(lines):
        if comment_pattern in line:
            start_idx = i
            break

    if start_idx is None:
        return None

    # Find the end: req_collection.add_request(request) after this start
    end_idx = None
    for i in range(start_idx + 1, len(lines)):
        if "req_collection.add_request(request)" in lines[i]:
            end_idx = i
            break

    if end_idx is None:
        return None

    return (start_idx, end_idx)


def _find_header_end(lines: list[str], start_idx: int, end_idx: int) -> int | None:
    for i in range(start_idx, end_idx + 1):
        if "primitives.restler_static_string" in lines[i] and lines[i].strip() == 'primitives.restler_static_string("\\r\\n"),':
            return i
    return None


def _find_auth_line(lines: list[str], start_idx: int, end_idx: int) -> int | None:
    for i in range(start_idx, end_idx + 1):
        if "primitives.restler_refreshable_authentication_token" in lines[i]:
            return i
    return None


def _remove_content_type_lines(lines: list[str], start_idx: int, end_idx: int) -> int:
    """Remove compiler-generated Content-Type lines and return the adjusted end index."""
    i = start_idx
    while i < end_idx:
        line = lines[i]
        if "primitives.restler_static_string" in line and "Content-Type:" in line:
            contains_crlf = "\\r\\n" in line
            lines.pop(i)
            end_idx -= 1
            if not contains_crlf:
                while i < end_idx and "primitives.restler_static_string" in lines[i]:
                    next_line = lines[i]
                    has_crlf = "\\r\\n" in next_line
                    if (
                        "primitives.restler_refreshable_authentication_token" in next_line
                        or next_line.strip() == 'primitives.restler_static_string("\\r\\n"),'
                    ):
                        break
                    lines.pop(i)
                    end_idx -= 1
                    if has_crlf:
                        break
            continue
        i += 1
    return end_idx


def _request_body_end(lines: list[str], header_end_idx: int, end_idx: int) -> int:
    """Return the index where the request body ends (post_send object or list close)."""
    for i in range(header_end_idx + 1, end_idx + 1):
        if "'post_send'" in lines[i]:
            opening_idx = i
            while opening_idx > header_end_idx and lines[opening_idx].strip() != "{":
                opening_idx -= 1
            return opening_idx if lines[opening_idx].strip() == "{" else i
        if lines[i].strip() in {"],", "])"}:
            return i
    # Keep the request-list terminator and req_collection.add_request line intact
    # when an unrecognized grammar variant has no explicit body terminator.
    return end_idx


def _remove_lines_matching(lines: list[str], start_idx: int, end_idx: int, needle: str) -> int:
    i = start_idx
    while i < end_idx:
        if needle in lines[i]:
            lines.pop(i)
            end_idx -= 1
            continue
        i += 1
    return end_idx


def patch_grammar_multipart(
    grammar_text: str,
    endpoint_path: str,
    method: str,
    field_names: str | list[str],
) -> str | None:
    """Insert multipart primitives before the header-ending blank line."""
    block_range = find_request_block(grammar_text, endpoint_path, method)
    if block_range is None:
        print(f"Could not find request block for {method} {endpoint_path} in grammar.py")
        return None

    start_idx, end_idx = block_range
    lines = grammar_text.split('\n')

    # Repair grammars produced by older versions of this script, including a
    # multipart primitive accidentally placed after the header blank line.
    end_idx = _remove_lines_matching(
        lines, start_idx, end_idx, "primitives.restler_multipart_formdata("
    )
    end_idx = _remove_content_type_lines(lines, start_idx, end_idx)

    auth_idx = _find_auth_line(lines, start_idx, end_idx)
    header_end_idx = _find_header_end(lines, start_idx, end_idx)
    if auth_idx is None or header_end_idx is None or header_end_idx <= auth_idx:
        print(f"No authentication/header boundary found in block for {method} {endpoint_path}")
        return None

    indent = lines[auth_idx][: len(lines[auth_idx]) - len(lines[auth_idx].lstrip())]
    names = [field_names] if isinstance(field_names, str) else list(field_names)
    if not names:
        print(f"No multipart fields found in block for {method} {endpoint_path}")
        return None

    new_lines = [
        f'{indent}primitives.restler_multipart_formdata("{field_name}", quoted=False),'
        for field_name in names
    ]
    # The primitive renders "Content-Type: multipart/form-data...\r\n\r\n",
    # so it belongs immediately before the primitive that closes the headers.
    lines[header_end_idx:header_end_idx] = new_lines

    print(
        f"Patched {method} {endpoint_path}: added restler_multipart_formdata "
        f"fields={names}"
    )
    return '\n'.join(lines)


def _form_field_primitive(field: dict[str, Any]) -> str:
    """Return a grammar primitive for one scalar urlencoded form field."""
    field_name = field.get("name", "")
    enum_values = field.get("enum", [])
    if enum_values:
        rendered_values = ", ".join(repr(str(value)) for value in enum_values)
        default_value = str(enum_values[0])
        return (
            f'primitives.restler_fuzzable_group({repr(field_name)}, '
            f'[{rendered_values}], default_enum={repr(default_value)}, quoted=False)'
        )

    field_type = field.get("type", "string")
    if field_type in {"integer", "number"}:
        return 'primitives.restler_fuzzable_int("1", quoted=False)'
    if field_type == "boolean":
        return 'primitives.restler_fuzzable_bool("true")'
    return 'primitives.restler_fuzzable_string("fuzzstring", quoted=False)'


def patch_grammar_form_urlencoded(
    grammar_text: str,
    endpoint_path: str,
    method: str,
    fields: list[dict[str, Any]],
) -> str | None:
    """Insert urlencoded form fields into a grammar request block."""
    block_range = find_request_block(grammar_text, endpoint_path, method)
    if block_range is None:
        print(f"Could not find request block for {method} {endpoint_path} in grammar.py")
        return None

    start_idx, end_idx = block_range
    lines = grammar_text.split('\n')
    end_idx = _remove_content_type_lines(lines, start_idx, end_idx)

    auth_idx = _find_auth_line(lines, start_idx, end_idx)
    header_end_idx = _find_header_end(lines, start_idx, end_idx)
    if auth_idx is None or header_end_idx is None or header_end_idx <= auth_idx:
        print(f"No authentication/header boundary found in block for {method} {endpoint_path}")
        return None

    body_end_idx = _request_body_end(lines, header_end_idx, end_idx)
    if body_end_idx <= header_end_idx + 1:
        print(f"No request body slot found in block for {method} {endpoint_path}")
        return None

    indent = lines[auth_idx][: len(lines[auth_idx]) - len(lines[auth_idx].lstrip())]
    body_lines: list[str] = []
    for field_index, field in enumerate(fields):
        field_name = str(field.get("name", ""))
        if not field_name:
            continue
        if field_index:
            body_lines.append(f'{indent}primitives.restler_static_string("&"),')
        body_lines.append(
            f'{indent}primitives.restler_static_string({json.dumps(field_name + "=")}),'
        )
        body_lines.append(f'{indent}{_form_field_primitive(field)},')

    if not body_lines:
        print(f"No required scalar form fields found for {method} {endpoint_path}")
        return None

    content_type_value = json.dumps("Content-Type: application/x-www-form-urlencoded\r\n")
    content_type_line = f'{indent}primitives.restler_static_string({content_type_value}),'
    lines.insert(header_end_idx, content_type_line)
    body_end_idx += 1
    # The inserted Content-Type shifts the existing header terminator by one.
    # Keep that terminator: it is the blank line separating headers from body.
    lines[header_end_idx + 2:body_end_idx] = body_lines

    field_names = [field.get("name") for field in fields]
    print(
        f"Patched {method} {endpoint_path}: added urlencoded form fields={field_names}"
    )
    return '\n'.join(lines)


def patch_grammar_raw_binary(
    grammar_text: str,
    endpoint_path: str,
    method: str,
    media_type: str,
    payload_tag: str,
) -> str | None:
    """Replace a non-JSON binary request body with a raw custom payload."""
    block_range = find_request_block(grammar_text, endpoint_path, method)
    if block_range is None:
        print(f"Could not find request block for {method} {endpoint_path} in grammar.py")
        return None

    start_idx, end_idx = block_range
    lines = grammar_text.split('\n')
    end_idx = _remove_content_type_lines(lines, start_idx, end_idx)

    header_end_idx = _find_header_end(lines, start_idx, end_idx)
    if header_end_idx is None:
        print(f"No header boundary found in block for {method} {endpoint_path}")
        return None

    auth_idx = _find_auth_line(lines, start_idx, end_idx)
    indent_reference = auth_idx if auth_idx is not None else header_end_idx
    indent = lines[indent_reference][: len(lines[indent_reference]) - len(lines[indent_reference].lstrip())]

    body_end_idx = _request_body_end(lines, header_end_idx, end_idx)
    del lines[header_end_idx + 1:body_end_idx]

    content_type_line = (
        f'{indent}primitives.restler_static_string("Content-Type: {media_type}\\r\\n"),'
    )
    body_line = f'{indent}primitives.restler_custom_payload("{payload_tag}", quoted=False),'
    body_end_line = f'{indent}primitives.restler_static_string("\\r\\n"),'

    lines.insert(header_end_idx, content_type_line)
    header_end_idx += 1
    lines.insert(header_end_idx + 1, body_line)
    lines.insert(header_end_idx + 2, body_end_line)

    print(f"Patched {method} {endpoint_path}: raw binary body ({media_type})")
    return '\n'.join(lines)


def patch_grammar_base64(
    grammar_text: str,
    endpoint_path: str,
    method: str,
    field_name: str,
    payload_tag: str = "base64_file",
) -> str | None:
    """Replace a JSON byte/base64 field with a quoted custom payload."""
    block_range = find_request_block(grammar_text, endpoint_path, method)
    if block_range is None:
        print(f"Could not find request block for {method} {endpoint_path} in grammar.py")
        return None

    start_idx, end_idx = block_range
    lines = grammar_text.split('\n')
    for i in range(start_idx, end_idx + 1):
        if f'primitives.restler_custom_payload("{payload_tag}"' in lines[i]:
            return grammar_text

        if 'primitives.restler_fuzzable_string("fuzzstring", quoted=True)' not in lines[i]:
            continue

        # Generated JSON fields are commonly emitted as a static field name
        # immediately before the fuzzable value (sometimes with a colon).
        window = '\n'.join(lines[max(start_idx, i - 6):i + 1])
        if field_name not in window:
            continue

        lines[i] = lines[i].replace(
            'primitives.restler_fuzzable_string("fuzzstring", quoted=True)',
            f'primitives.restler_custom_payload("{payload_tag}", quoted=True)',
        )
        print(f"Patched {method} {endpoint_path}: base64 field {field_name}")
        return '\n'.join(lines)

    print(f"Could not find JSON field {field_name} in {method} {endpoint_path}")
    return None


def patch_grammar_avatar(grammar_text: str, endpoint_path: str, method: str, field_name: str) -> str | None:
    """Patch a legacy heuristic avatar field with the shared image payload."""
    return patch_grammar_base64(grammar_text, endpoint_path, method, field_name, payload_tag="image")


# ===== Dict.json Patching =====

def patch_dict_json(
    dict_path: Path,
    multipart_configs: dict[str, list[str]],
    custom_payloads: dict[str, list[str]] | None = None,
) -> None:
    """Add multipart and custom payload entries to dict.json."""
    with dict_path.open("r", encoding="utf-8") as source:
        dict_data = json.load(source)

    if not isinstance(dict_data, dict):
        raise RuntimeError(f"dict.json must contain a JSON object: {dict_path}")

    # Add restler_multipart_formdata section
    if "restler_multipart_formdata" not in dict_data:
        dict_data["restler_multipart_formdata"] = {}
    for field_name, payload_strs in multipart_configs.items():
        unique_payloads = []
        for payload_str in payload_strs:
            if payload_str not in unique_payloads:
                unique_payloads.append(payload_str)
        dict_data["restler_multipart_formdata"][field_name] = unique_payloads

    custom_payloads = custom_payloads or {}
    if custom_payloads:
        custom_section = dict_data.setdefault("restler_custom_payload", {})
        if not isinstance(custom_section, dict):
            raise RuntimeError(f"restler_custom_payload must be an object: {dict_path}")
        for tag, values in custom_payloads.items():
            existing = custom_section.setdefault(tag, [])
            for value in values:
                if value not in existing:
                    existing.append(value)

    # ensure_ascii is required for raw binary values decoded with surrogateescape.
    with dict_path.open("w", encoding="utf-8", newline="\n") as target:
        json.dump(dict_data, target, indent=2, ensure_ascii=True)
        target.write("\n")

    print(
        "Patched dict.json: "
        f"multipart fields={list(multipart_configs.keys())}, "
        f"custom payload tags={list((custom_payloads or {}).keys())}"
    )


def _payload_tag(value: str) -> str:
    sanitized = re.sub(r"[^A-Za-z0-9_.-]+", "_", value).strip("_")
    return sanitized or "upload"


def _unique_filename(filename: str, used_names: set[str]) -> str:
    """Avoid silently overwriting upload files for different endpoints."""
    basename = safe_filename(filename)
    if basename not in used_names:
        return basename

    candidate = Path(basename)
    counter = 2
    while f"{candidate.stem}_{counter}{candidate.suffix}" in used_names:
        counter += 1
    return f"{candidate.stem}_{counter}{candidate.suffix}"


def _resolve_input_path(script_dir: Path, value: str) -> Path:
    path = Path(value)
    if not path.is_absolute():
        path = script_dir / path
    return path.resolve()


def _relative_datastream(file_path: Path, dictionary_path: Path) -> str:
    try:
        return file_path.relative_to(dictionary_path.parent).as_posix()
    except ValueError:
        try:
            return Path(os.path.relpath(file_path, dictionary_path.parent)).as_posix()
        except ValueError:
            return file_path.as_posix()


# ===== Main =====

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Patch RESTler grammar and dictionary for OAS file-upload support."
    )
    parser.add_argument("spec", help="OpenAPI JSON/YAML spec file.")
    parser.add_argument("--grammar", default="../Compile/grammar.py", help="Path to compiled grammar.py.")
    parser.add_argument("--dict", default="../Compile/dict.json", help="Path to dict.json.")
    parser.add_argument("--no-llm", action="store_true", help="Skip LLM file type inference, use defaults.")
    parser.add_argument("--patch-avatars", action="store_true", help="Also patch legacy heuristic avatar/base64 endpoints.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    script_dir = Path(__file__).resolve().parent
    spec_path = _resolve_input_path(script_dir, args.spec)
    grammar_path = _resolve_input_path(script_dir, args.grammar)
    dict_path = _resolve_input_path(script_dir, args.dict)
    compile_dir = grammar_path.parent

    for required_path, description in (
        (spec_path, "OpenAPI document"),
        (grammar_path, "grammar.py"),
        (dict_path, "dict.json"),
    ):
        if not required_path.is_file():
            raise RuntimeError(f"{description} was not found: {required_path}")

    print(f"Loading spec: {spec_path}")
    spec = load_spec(str(spec_path))

    upload_endpoints = find_upload_endpoints(spec)
    multipart_endpoints = [ep for ep in upload_endpoints if ep["upload_kind"] == "multipart"]
    raw_endpoints = [ep for ep in upload_endpoints if ep["upload_kind"] == "raw_binary"]
    base64_endpoints = [ep for ep in upload_endpoints if ep["upload_kind"] == "base64_json"]
    form_endpoints = find_form_urlencoded_endpoints(spec)
    avatar_endpoints = find_avatar_endpoints(spec) if args.patch_avatars else []

    print("\n=== OAS upload classification ===")
    print(
        "Found "
        f"{len(multipart_endpoints)} multipart, "
        f"{len(raw_endpoints)} raw-binary, "
        f"{len(base64_endpoints)} base64-JSON, and "
        f"{len(form_endpoints)} required-field form-urlencoded. "
        f"{len(avatar_endpoints)} legacy avatar endpoints."
    )
    for endpoint in upload_endpoints:
        if endpoint["upload_kind"] == "base64_json":
            detail = f"field={endpoint.get('field_name')}"
        else:
            detail = f"fields={[field['name'] for field in endpoint.get('file_fields', [])]}"
        print(
            f"  {endpoint['upload_kind']}: {endpoint['method']} {endpoint['path']} "
            f"({endpoint.get('spec_version')}, {endpoint.get('media_type')}) {detail}"
        )
    for endpoint in form_endpoints:
        print(
            f"  urlencoded-form: {endpoint['method']} {endpoint['path']} "
            f"({endpoint.get('spec_version')}) fields={[field['name'] for field in endpoint['fields']]}"
        )

    if not upload_endpoints and not form_endpoints and not avatar_endpoints:
        print("No file-upload or form-urlencoded endpoints found. Nothing to patch.")
        return 0


    inference_targets = multipart_endpoints + raw_endpoints
    if inference_targets and args.no_llm:
        file_type_info = fallback_file_types(inference_targets)
    elif inference_targets:
        file_type_info = infer_file_types_with_llm(inference_targets)
    else:
        file_type_info = {}

    # A partial LLM response must not leave an endpoint without a payload.
    fallback_info = fallback_file_types(inference_targets)
    for key, info in fallback_info.items():
        file_type_info.setdefault(key, info)

    print(f"Reading grammar.py: {grammar_path}")
    grammar_text = grammar_path.read_text(encoding="utf-8")

    multipart_configs: dict[str, list[str]] = {}
    custom_payloads: dict[str, list[str]] = {}
    generated_files: dict[str, Path] = {}
    used_filenames: set[str] = set()
    patch_failures: list[str] = []

    for ep in multipart_endpoints:
        endpoint_fields = []
        for field in ep["file_fields"]:
            key = payload_key(ep, field)
            info = file_type_info.get(key)
            if info is None:
                patch_failures.append(f"missing file type for {key}")
                continue

            filename = _unique_filename(info.get("filename", ""), used_filenames)
            used_filenames.add(filename)
            filepath = generate_test_file(info.get("file_type", "txt"), filename, compile_dir)
            generated_files[key] = filepath
            field_name = field["name"]
            endpoint_fields.append(field_name)

            payload_spec = [
                {
                    "content-disposition": f'name="{field_name}"; filename="{filepath.name}"',
                    "datastream": _relative_datastream(filepath, dict_path),
                }
            ]
            multipart_configs.setdefault(field_name, []).append(
                json.dumps(payload_spec, ensure_ascii=False)
            )

        patched = patch_grammar_multipart(
            grammar_text,
            ep["path"],
            ep["method"],
            endpoint_fields or [field["name"] for field in ep["file_fields"]],
        )
        if patched is None:
            patch_failures.append(f"grammar patch failed for {ep['method']} {ep['path']}")
        else:
            grammar_text = patched

    for ep in raw_endpoints:
        field = ep["file_fields"][0]
        key = payload_key(ep, field)
        info = file_type_info.get(key)
        if info is None:
            patch_failures.append(f"missing file type for {key}")
            continue

        filename = _unique_filename(info.get("filename", ""), used_filenames)
        used_filenames.add(filename)
        filepath = generate_test_file(info.get("file_type", "txt"), filename, compile_dir)
        generated_files[key] = filepath

        payload_tag = _payload_tag(f"{ep['method']} {ep['path']}")
        payload_value = filepath.read_bytes().decode("utf-8", errors="surrogateescape")
        custom_payloads[payload_tag] = [payload_value]
        patched = patch_grammar_raw_binary(
            grammar_text,
            ep["path"],
            ep["method"],
            ep["media_type"],
            payload_tag,
        )
        if patched is None:
            patch_failures.append(f"grammar patch failed for {ep['method']} {ep['path']}")
        else:
            grammar_text = patched

    for ep in base64_endpoints:
        field_name = ep["field_name"]
        payload_tag = _payload_tag(payload_key(ep, {"name": field_name}))
        custom_payloads[payload_tag] = [
            base64.b64encode(generate_minimal_png()).decode("ascii")
        ]
        patched = patch_grammar_base64(
            grammar_text,
            ep["path"],
            ep["method"],
            field_name,
            payload_tag,
        )
        if patched is None:
            patch_failures.append(f"grammar patch failed for {ep['method']} {ep['path']}")
        else:
            grammar_text = patched

    for ep in form_endpoints:
        patched = patch_grammar_form_urlencoded(
            grammar_text,
            ep["path"],
            ep["method"],
            ep["fields"],
        )
        if patched is None:
            patch_failures.append(f"form grammar patch failed for {ep['method']} {ep['path']}")
        else:
            grammar_text = patched

    detected_base64_fields = {
        (ep["method"], ep["path"], ep["field_name"]) for ep in base64_endpoints
    }
    legacy_avatar_endpoints = [
        ep
        for ep in avatar_endpoints
        if (ep["method"], ep["path"], ep["field_name"]) not in detected_base64_fields
    ]
    if legacy_avatar_endpoints:
        custom_payloads.setdefault("image", []).append(
            base64.b64encode(generate_minimal_png()).decode("ascii")
        )
    for ep in legacy_avatar_endpoints:
        patched = patch_grammar_avatar(
            grammar_text,
            ep["path"],
            ep["method"],
            ep["field_name"],
        )
        if patched is None:
            patch_failures.append(f"legacy avatar patch failed for {ep['method']} {ep['path']}")
        else:
            grammar_text = patched

    if patch_failures:
        raise RuntimeError(
            "Could not patch one or more upload endpoints:\n  " + "\n  ".join(patch_failures)
        )

    grammar_path.write_text(grammar_text, encoding="utf-8")
    print(f"Saved patched grammar.py: {grammar_path}")
    patch_dict_json(dict_path, multipart_configs, custom_payloads)

    print("\n=== Summary ===")
    print(f"Multipart endpoints patched: {len(multipart_endpoints)}")
    print(f"Raw binary endpoints patched: {len(raw_endpoints)}")
    print(f"Base64 JSON endpoints patched: {len(base64_endpoints)}")
    print(f"Form-urlencoded endpoints patched: {len(form_endpoints)}")
    if args.patch_avatars:
        print(f"Legacy avatar endpoints patched: {len(legacy_avatar_endpoints)}")
    print(f"Test files generated: {[path.name for path in generated_files.values()]}")
    print(f"Dict.json multipart fields: {list(multipart_configs.keys())}")
    print(f"Dict.json custom payload tags: {list(custom_payloads.keys())}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
