#!/usr/bin/env python
"""Repair missing HTTP header/body delimiters in generated RESTler grammars."""

from __future__ import annotations

import argparse
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("grammar", type=Path)
    return parser.parse_args()


def repair_grammar(grammar_text: str) -> tuple[str, int, int]:
    """Repair form-urlencoded header/body delimiters in grammar source text."""
    lines = grammar_text.splitlines(keepends=True)
    repaired: list[str] = []
    inserted = 0
    replaced = 0

    index = 0
    while index < len(lines):
        line = lines[index]
        repaired.append(line)
        if "Content-Type: application/x-www-form-urlencoded" not in line:
            index += 1
            continue
        if "primitives.restler_static_string" not in line:
            index += 1
            continue

        indent = line[: len(line) - len(line.lstrip())]
        boundary = f'{indent}primitives.restler_static_string("\\r\\n"),\n'
        next_line = lines[index + 1] if index + 1 < len(lines) else ""
        if "Content-Type" not in next_line and '"\\\\r\\\\n"' in next_line:
            repaired.append(boundary)
            replaced += 1
            index += 2
            continue
        if next_line.strip() == 'primitives.restler_static_string("\\r\\n"),':
            index += 1
            continue
        repaired.append(boundary)
        inserted += 1
        index += 1

    return "".join(repaired), inserted, replaced


def main() -> int:
    args = parse_args()
    grammar_text = args.grammar.read_text(encoding="utf-8")
    repaired, inserted, replaced = repair_grammar(grammar_text)
    args.grammar.write_text(repaired, encoding="utf-8")
    print(f"inserted={inserted} replaced={replaced}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
