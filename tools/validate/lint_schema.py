#!/usr/bin/env python3
"""Lightweight consistency checks for axiom.json draft schemas/examples."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC_DIR = ROOT / "spec" / "v0.1.0-draft"
SECTIONS_DIR = SPEC_DIR / "sections"
EXAMPLES_DIR = ROOT / "examples"


def load_json(path: Path):
    try:
        return json.loads(path.read_text())
    except Exception as exc:  # pragma: no cover
        raise RuntimeError(f"Failed to parse JSON: {path} ({exc})") from exc


def fail(msg: str):
    print(f"ERROR: {msg}")
    sys.exit(1)


def main() -> int:
    axiom = load_json(SPEC_DIR / "axiom.schema.json")
    manifest = load_json(SPEC_DIR / "manifest.schema.json")

    # Ensure all JSON files parse.
    for path in sorted(SPEC_DIR.rglob("*.json")):
        load_json(path)
    for path in sorted(EXAMPLES_DIR.rglob("*.json")):
        load_json(path)

    props = axiom.get("properties", {})
    section_keys = [k for k in props.keys() if k != "spec_version"]

    ref_filenames = []
    for key in section_keys:
        ref = props.get(key, {}).get("$ref")
        if not ref:
            fail(f"Top-level property '{key}' is missing $ref in axiom.schema.json")
        filename = Path(ref).name
        if not (SECTIONS_DIR / filename).exists():
            fail(f"Missing section schema file referenced by '{key}': {filename}")
        ref_filenames.append(filename)

    sections_schema = manifest.get("properties", {}).get("sections", {})
    min_items = sections_schema.get("minItems")
    max_items = sections_schema.get("maxItems")
    if min_items != len(section_keys) or max_items != len(section_keys):
        fail(
            "manifest sections min/max must match axiom top-level section count "
            f"({len(section_keys)}); got min={min_items}, max={max_items}"
        )

    examples = manifest.get("examples", [])
    if not examples:
        fail("manifest.schema.json must include at least one example")
    ex_sections = examples[0].get("sections", [])
    if len(ex_sections) != len(section_keys):
        fail(
            "manifest example section count does not match top-level section count "
            f"({len(ex_sections)} vs {len(section_keys)})"
        )

    seen_orders = set()
    seen_keys = set()
    for section in ex_sections:
        order = section.get("order")
        key = section.get("key")
        filename = section.get("filename")

        if order in seen_orders:
            fail(f"Duplicate section order in manifest example: {order}")
        seen_orders.add(order)

        if key in seen_keys:
            fail(f"Duplicate section key in manifest example: {key}")
        seen_keys.add(key)

        if key not in section_keys:
            fail(f"Unknown section key in manifest example: {key}")

        expected_filename = Path(props[key]["$ref"]).name
        if filename != expected_filename:
            fail(
                f"Manifest filename mismatch for key '{key}': "
                f"expected {expected_filename}, got {filename}"
            )

    expected_orders = set(range(1, len(section_keys) + 1))
    if seen_orders != expected_orders:
        fail(
            f"Manifest example orders must be 1..{len(section_keys)}; got {sorted(seen_orders)}"
        )

    known_top_keys = set(props.keys())
    for path in sorted(EXAMPLES_DIR.rglob("axiom.json")):
        payload = load_json(path)
        unknown = sorted(set(payload.keys()) - known_top_keys)
        if unknown:
            fail(f"Unknown top-level keys in {path.relative_to(ROOT)}: {unknown}")

    print(
        "OK: schema/examples consistency checks passed "
        f"({len(section_keys)} top-level sections)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
