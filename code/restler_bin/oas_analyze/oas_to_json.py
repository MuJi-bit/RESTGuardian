#!/usr/bin/env python
"""Convert OpenAPI Specification files from YAML to JSON for RESTler."""

import argparse
import io
import json
import os
import shutil
import sys

try:
    import yaml
except ImportError as exc:  # pragma: no cover - depends on local environment
    raise SystemExit("PyYAML is required. Install it with: python -m pip install PyYAML")


YAML_EXTENSIONS = {".yaml", ".yml"}
JSON_EXTENSION = ".json"


def file_extension(path):
    return os.path.splitext(path)[1].lower()


def default_output_path(input_path):
    if file_extension(input_path) in YAML_EXTENSIONS:
        return os.path.splitext(input_path)[0] + JSON_EXTENSION
    return input_path


def load_yaml(input_path):
    with io.open(input_path, "r", encoding="utf-8") as source:
        data = yaml.safe_load(source)

    if data is None:
        raise ValueError("{0} is empty.".format(input_path))

    return data


def validate_json(input_path):
    with io.open(input_path, "r", encoding="utf-8") as source:
        return json.load(source)


def write_json(data, output_path, indent):
    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)

    with io.open(output_path, "w", encoding="utf-8", newline="\n") as target:
        json.dump(data, target, ensure_ascii=False, indent=indent)
        target.write(u"\n")


def convert_oas(input_path, output_path, indent):
    input_path = os.path.abspath(input_path)

    if not os.path.exists(input_path):
        raise IOError("Input file does not exist: {0}".format(input_path))

    suffix = file_extension(input_path)
    if suffix in YAML_EXTENSIONS:
        resolved_output_path = os.path.abspath(output_path or default_output_path(input_path))
        data = load_yaml(input_path)
        write_json(data, resolved_output_path, indent)
        return resolved_output_path

    if suffix == JSON_EXTENSION:
        validate_json(input_path)
        if output_path is not None:
            resolved_output_path = os.path.abspath(output_path)
            if resolved_output_path != input_path:
                output_dir = os.path.dirname(resolved_output_path)
                if output_dir and not os.path.exists(output_dir):
                    os.makedirs(output_dir)
                shutil.copyfile(input_path, resolved_output_path)
            return resolved_output_path
        return input_path

    raise ValueError(
        "Unsupported file extension '{0}'. ".format(os.path.splitext(input_path)[1])
        +
        "Expected .yaml, .yml, or .json."
    )


def parse_args():
    parser = argparse.ArgumentParser(
        description="Convert an OpenAPI YAML file to JSON for RESTler."
    )
    parser.add_argument("input", help="Path to the OAS .yaml, .yml, or .json file.")
    parser.add_argument(
        "-o",
        "--output",
        help="Output JSON path. Defaults to the input path with a .json extension.",
    )
    parser.add_argument(
        "--indent",
        type=int,
        default=2,
        help="JSON indentation width. Defaults to 2.",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    try:
        output_path = convert_oas(args.input, args.output, indent=args.indent)
    except Exception as exc:
        sys.stderr.write("Error: {0}\n".format(exc))
        return 1

    print(output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
