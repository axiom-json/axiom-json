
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
2. Validate section payloads against schemas under `spec/v0.1.0-draft/sections/`.
3. Validate the section manifest at `spec/v0.1.0-draft/manifest.schema.json` (structure + merge metadata).
4. Assemble sections using `deep-merge-top-level-sections` into a final `axiom.json` document.
5. Validate the assembled `axiom.json` document against `spec/v0.1.0-draft/axiom.schema.json`.
6. Placeholder helper docs live in `tools/validate/README.md`.

## How to contribute
See `CONTRIBUTING.md` for issues, RFC process, and contribution expectations.

## Current top-level sections
`company`, `fundraising`, `traction`, `market`, `product`, `agentic_profile`, `capital_efficiency`, `defensibility`, `team`, `artifacts`, `diligence`, and `diligence_sharing`.

The diligence sections are optional and intended for investor-side diligence capture and controlled sharing with other funds.

## Current draft status
- Version: `v0.1.0-draft`
- Stability: draft only (not stable)
- Governance: BDFL-with-RFC for v0.x (see `GOVERNANCE.md`)
