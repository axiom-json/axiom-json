
# Validation (placeholder)

This directory documents validation conventions for axiom.json.

No validator implementation is included in `v0.1.0-draft`.

Recommended approach:
1. Validate section payloads against section schemas.
2. Validate the manifest schema.
3. Assemble with `deep-merge-top-level-sections`.
4. Optionally validate the assembled payload against organization-specific rules.
