#!/usr/bin/env python3
"""Convert a Swagger 2.0 document to OpenAPI 3.0.3.

This converter is intentionally focused on the GitLab v4 Swagger document used
by RESTGuardian. It handles the constructs present in that document: schema
definitions, apiKey security definitions, form parameters, one file upload,
and response schemas.
"""

import argparse
import copy
import json
from pathlib import Path


HTTP_METHODS = {"get", "post", "put", "patch", "delete", "head", "options"}
PRIMITIVE_SCHEMA_KEYS = {
    "type", "format", "items", "default", "enum", "minimum", "maximum",
    "pattern", "multipleOf", "uniqueItems", "minItems", "maxItems",
    "maxLength", "minLength", "exclusiveMinimum", "exclusiveMaximum",
}


def convert_ref(value):
    """Recursively convert Swagger schema references to OpenAPI 3 references."""
    if isinstance(value, list):
        return [convert_ref(item) for item in value]
    if not isinstance(value, dict):
        return value

    converted = {}
    for key, item in value.items():
        if key == "$ref" and isinstance(item, str):
            converted[key] = item.replace(
                "#/definitions/", "#/components/schemas/"
            )
        else:
            converted[key] = convert_ref(item)

    # Swagger 2 uses type=file. OpenAPI 3 represents uploaded bytes as a
    # string schema with format=binary.
    if converted.get("type") == "file":
        converted["type"] = "string"
        converted["format"] = "binary"
    return converted


def convert_security_schemes(security_definitions):
    schemes = {}
    for name, definition in (security_definitions or {}).items():
        converted = copy.deepcopy(definition)
        if converted.get("type") == "basic":
            converted["type"] = "http"
            converted["scheme"] = "basic"
        schemes[name] = converted
    return schemes


def parameter_to_schema(parameter):
    """Convert a Swagger form parameter to an OpenAPI 3 schema property."""
    schema = {
        key: convert_ref(value)
        for key, value in parameter.items()
        if key in {"type", "format", "items", "default", "enum", "minimum",
                   "maximum", "pattern", "description"}
    }
    if schema.get("type") == "file":
        schema["type"] = "string"
        schema["format"] = "binary"
    return schema


def convert_non_body_parameter(parameter):
    """Convert a Swagger path/query/header parameter to OpenAPI 3 syntax."""
    schema = {
        key: convert_ref(parameter[key])
        for key in parameter
        if key in PRIMITIVE_SCHEMA_KEYS
    }
    if schema.get("type") == "file":
        schema["type"] = "string"
        schema["format"] = "binary"

    collection_format = parameter.get("collectionFormat")
    style = None
    explode = None
    if collection_format == "multi":
        style = "form"
        explode = True
    elif collection_format == "csv":
        style = "form"
        explode = False
    elif collection_format == "ssv":
        style = "spaceDelimited"
        explode = False
    elif collection_format == "pipes":
        style = "pipeDelimited"
        explode = False

    converted = {
        key: value
        for key, value in parameter.items()
        if key not in PRIMITIVE_SCHEMA_KEYS
        and key not in {"collectionFormat", "schema"}
    }
    if schema:
        converted["schema"] = schema
    elif "schema" in parameter:
        converted["schema"] = convert_ref(parameter["schema"])
    if style is not None and converted.get("in") in {"query", "path"}:
        converted["style"] = style
    if explode is not None and converted.get("in") in {"query", "path"}:
        converted["explode"] = explode
    return converted


def convert_parameters(parameters, consumes):
    """Return remaining parameters and an OpenAPI 3 request body."""
    remaining = []
    form_parameters = []
    body_parameters = []

    for parameter in parameters or []:
        location = parameter.get("in")
        if location == "formData":
            form_parameters.append(parameter)
        elif location == "body":
            body_parameters.append(parameter)
        else:
            remaining.append(convert_non_body_parameter(parameter))

    request_bodies = []
    if form_parameters:
        has_file = any(parameter.get("type") == "file" for parameter in form_parameters)
        media_type = "multipart/form-data" if has_file else "application/x-www-form-urlencoded"
        properties = {
            parameter["name"]: parameter_to_schema(parameter)
            for parameter in form_parameters
        }
        required = [
            parameter["name"]
            for parameter in form_parameters
            if parameter.get("required")
        ]
        schema = {"type": "object", "properties": properties}
        if required:
            schema["required"] = required

        form_descriptions = [
            parameter["description"]
            for parameter in form_parameters
            if parameter.get("description")
        ]
        request_body = {
            "required": bool(required),
            "content": {
                media_type: {"schema": schema}
            },
        }
        if form_descriptions:
            request_body["description"] = form_descriptions[0]
        request_bodies.append(request_body)

    if body_parameters:
        body = body_parameters[0]
        media_types = consumes or ["application/json"]
        schema = convert_ref(body.get("schema", {"type": "object"}))
        request_bodies.append({
            "required": bool(body.get("required", True)),
            "content": {
                media_type: {"schema": schema}
                for media_type in media_types
            },
        })

    if len(request_bodies) > 1:
        raise ValueError("Swagger operation contains both form and body parameters")

    return remaining, (request_bodies[0] if request_bodies else None)


def convert_responses(responses, produces):
    converted_responses = {}
    for status, response in (responses or {}).items():
        converted = {}
        if isinstance(response, dict):
            for key, value in response.items():
                if key == "schema":
                    media_types = produces or ["application/json"]
                    converted["content"] = {
                        media_type: {"schema": convert_ref(value)}
                        for media_type in media_types
                    }
                else:
                    converted[key] = convert_ref(value)
        else:
            converted = response
        converted_responses[status] = converted
    return converted_responses


def convert_operation(operation, global_consumes, global_produces):
    converted = copy.deepcopy(operation)
    consumes = converted.pop("consumes", global_consumes)
    produces = converted.pop("produces", global_produces)

    parameters, request_body = convert_parameters(
        converted.pop("parameters", []), consumes
    )
    if parameters:
        converted["parameters"] = parameters
    if request_body:
        converted["requestBody"] = request_body

    if "responses" in converted:
        converted["responses"] = convert_responses(
            converted.pop("responses"), produces
        )
    if "security" in converted:
        converted["security"] = convert_ref(converted["security"])
    return converted


def build_server_url(swagger):
    schemes = swagger.get("schemes") or ["https"]
    host = swagger.get("host", "localhost")
    base_path = swagger.get("basePath", "")
    scheme = schemes[0]
    if host and ":" in host and not host.count(":") == 1:
        # IPv6 hosts are already bracketed in valid Swagger documents.
        host = host
    return f"{scheme}://{host}{base_path}"


def convert(swagger):
    if swagger.get("swagger") != "2.0":
        raise ValueError("Input is not a Swagger 2.0 document")

    global_consumes = swagger.get("consumes") or []
    global_produces = swagger.get("produces") or ["application/json"]

    paths = {}
    for path, path_item in swagger.get("paths", {}).items():
        converted_path_item = {}
        for method, value in path_item.items():
            if method in HTTP_METHODS:
                converted_path_item[method] = convert_operation(
                    value, global_consumes, global_produces
                )
            else:
                converted_path_item[method] = convert_ref(value)
        paths[path] = converted_path_item

    openapi = {
        "openapi": "3.0.3",
        "info": copy.deepcopy(swagger.get("info", {})),
        "servers": [{"url": build_server_url(swagger)}],
        "security": copy.deepcopy(swagger.get("security", [])),
        "tags": copy.deepcopy(swagger.get("tags", [])),
        "paths": paths,
    }

    components = {
        "schemas": convert_ref(swagger.get("definitions", {})),
        "securitySchemes": convert_security_schemes(
            swagger.get("securityDefinitions", {})
        ),
    }
    openapi["components"] = components
    return openapi


def main():
    parser = argparse.ArgumentParser(
        description="Convert a Swagger 2.0 JSON document to OpenAPI 3.0.3"
    )
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    with args.input.open(encoding="utf-8") as source:
        swagger = json.load(source)
    openapi = convert(swagger)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="\n") as target:
        json.dump(openapi, target, indent=2, ensure_ascii=True)
        target.write("\n")


if __name__ == "__main__":
    main()
