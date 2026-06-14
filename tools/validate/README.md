# Validation

Validation helpers for `v0.1.0-draft`.

## Quick gate used in this repo

Run:

```bash
python3 tools/validate/lint_schema.py
```

This check is intentionally lightweight and dependency-free. It verifies:
- all JSON files under `spec/` and `examples/` parse
- top-level schema refs point to existing section schema files
- section keys in `axiom.schema.json` and `manifest.schema.json` stay aligned
- manifest section counts/order metadata are internally consistent
- example documents only use known top-level section keys

## Full external validation (recommended)

Use any JSON Schema Draft 2020-12 validator to validate:
1. each section payload against `spec/v0.1.0-draft/sections/*.schema.json`
2. assembled docs against `spec/v0.1.0-draft/axiom.schema.json`
3. manifest payloads against `spec/v0.1.0-draft/manifest.schema.json`
