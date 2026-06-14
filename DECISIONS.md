
# Decisions

## Version and schema baseline
- Spec version is `v0.1.0-draft`.
- JSON Schema dialect is Draft 2020-12.

## Segment and merge pattern
- Keep segment-manifest + `deep-merge-top-level-sections` pattern from the source kit.

## Required fields policy
- Default policy: no required fields unless justified.
- Exception for minimum viable submission: `company.name` and `company.one_liner` are required.

## Source-kit exclusions applied
- Omitted all `team.behavioral_*` content.
- Omitted all attestations and `axiom.11-attestations.schema.json`.
- Omitted founder submission / competition-style video fields.
- Kept optional product demo video support in artifacts via `artifacts.product_demo_video_url`.

## Section split rationale
- Original source segment 6 is split into `agentic_profile`, `capital_efficiency`, and `defensibility` for clearer ownership and selective reuse.

## Diligence extension
- Added optional `diligence` and `diligence_sharing` top-level sections for investor-side diligence storage and controlled inter-fund sharing.
- Backward compatibility policy for this change: additive only, no new required top-level fields.

## Placeholder IDs and domain note
- Current `$id` values use placeholder URLs under `https://axiomjson.org/spec/v0.1.0-draft/sections/...`.
- Domain registration and hosting configuration must be completed before release.

## Competition-specific items flagged for human review
The following source-derived fields/enums appear competition/event-specific and should be reviewed before wider release:
- `company.sector` enum values may reflect original event taxonomy.
- `company.stage` enum includes event-era stage buckets.
- `product.product_status` enum may be tuned for competition intake.
- `market.top_competitors[].type` enum includes `Foundation Model Vendor` label from source context.
- `agentic_profile.agent_owned_workflows[].automation_level` enum labels may need broader standardization.
