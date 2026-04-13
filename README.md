
# axiom.json

the way package.json describes a software project, axiom.json describes a company.

## Problem
Founders are repeatedly asked for the same company context in different formats, and investors spend time re-structuring that information before they can evaluate it.

## Who it’s for
- Founders who want one structured, reusable company profile
- Investors and analyst workflows that need consistent, machine-readable inputs
- Tools and platforms that want interoperable company metadata

## 30-second minimal example
```json
{
  "spec_version": "v0.1.0-draft",
  "company": {
    "name": "Acme AI",
    "one_liner": "AI copilots for insurance claims."
  }
}
```

## How to validate
1. Use any JSON Schema Draft 2020-12 validator.
2. Validate each section against its schema under `spec/v0.1.0-draft/sections/`.
3. Validate the segment manifest at `spec/v0.1.0-draft/manifest.schema.json`.
4. Apply the `deep-merge-top-level-sections` strategy to assemble the final axiom.json payload.
5. Placeholder helper docs live in `tools/validate/README.md`.

## How to contribute
See `CONTRIBUTING.md` for issues, RFC process, and contribution expectations.

## Current draft status
- Version: `v0.1.0-draft`
- Stability: draft only (not stable)
- Governance: BDFL-with-RFC for v0.x (see `GOVERNANCE.md`)
