
# Changelog

## Unreleased
- Added optional `diligence` section (`axiom.11-diligence.schema.json`) for structured portfolio-company diligence data.
- Added optional `diligence_sharing` section (`axiom.12-diligence-sharing.schema.json`) for sharing/redaction/permissions and fund-facing summary metadata.
- Updated assembled schema and manifest example to include 12 sections.
- Updated docs and examples to show optional diligence usage.

## v0.1.0-draft
- Initial axiom.json scaffold.
- Preserved segment-manifest and deep-merge-top-level-sections pattern.
- Split original segment 6 into three standalone sections:
  - `agentic_profile`
  - `capital_efficiency`
  - `defensibility`
- Removed attestations from this draft.
- Removed team behavioral response fields and founder submission / competition-style video fields from this draft.
- Clarified that optional product demo video links remain allowed in artifacts (`artifacts.product_demo_video_url`).
