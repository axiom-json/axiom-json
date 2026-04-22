# axiom.json — Recommended Next Steps Plan

_Date: 2026-04-22_

## Executive summary

axiom.json has the bones of a credible open standard, but right now it is still closer to a **well-structured draft spec** than a **usable industry standard**.

The strongest next move is **not** broad public evangelism yet. The strongest next move is to make the standard usable in a real workflow and prove value with a **closed pilot led by eLab Ventures and Grand Ventures**.

The recommended strategy is:

1. **Productize the current draft enough to use**
2. **Run a 2-firm pilot with real startup submissions**
3. **Use that evidence to harden the spec, governance, and tooling**
4. **Then recruit additional design partners and expand adoption**

The right positioning is:

> **A portable, machine-readable company profile that founders can reuse and investors can ingest into internal workflows quickly.**

Not yet:

> “the universal fundraising standard for everyone.”

That broader positioning can come later if the workflow proves itself.

---

## What is already strong

The project already has several things right:

- Clean repo structure with clear draft posture
- Modular JSON Schema design using JSON Schema Draft 2020-12
- Lightweight minimum required fields (`company.name` and `company.one_liner`)
- Strong founder-adoption instinct: low friction, incremental completion
- Good section split for modern AI companies:
  - `company`
  - `fundraising`
  - `traction`
  - `market`
  - `product`
  - `agentic_profile`
  - `capital_efficiency`
  - `defensibility`
  - `team`
  - `artifacts`
- Sound licensing posture:
  - spec license separate from tooling
- Good early documentation:
  - founder-facing rationale
  - investor-facing rationale
  - governance and RFC scaffolding

These are the ingredients of a serious standard effort.

---

## Main gaps to address next

### 1. The project is still a spec scaffold, not a usable product
The biggest current weakness is practical: there is no reference validator/assembler/tooling yet, and the validation tooling is still placeholder-level.

That means there is no easy way for a founder, fund, or integrator to actually use axiom.json in production-like workflows.

### 2. The repo lacks the workflow layer needed to hit the stated goals
The current repo models founder/company data well enough for a draft, but several target outcomes require additional structures that do not yet exist in a clean way:

- structured VC feedback
- investor review metadata
- deal forwarding / syndication metadata
- sharing permissions / consent boundaries
- import/export examples for investor workflows

### 3. Governance is still too centralized for “community-led” positioning
The current BDFL-with-RFC setup is okay for fast drafting, but not yet persuasive if the goal is ecosystem adoption by multiple firms and partners.

### 4. Some vocabularies feel too source-specific
Your own decision log already flags this. Several enums and labels may be too narrow or competition-context-derived to serve as a broad industry format.

### 5. The domain/release posture is incomplete
The placeholder `$id`/hosting note and lack of canonical packaged release artifacts reduce credibility for outside adopters.

---

## Key design recommendation

## Keep the core schema lean

This is the most important strategic choice.

The core schema should stay focused on the **portable company profile**.

That means the core should remain founder-first and lightweight:

- easy to create
- easy to validate
- easy to reuse across firms
- easy for agents to help populate

Do **not** overload the core with every investor workflow object.

## Add profiles and extensions for workflow-specific use cases

Instead of bloating the base schema, define profiles and extensions.

Recommended shape:

### Core profile
Portable company profile for broad reuse.

### Fundraise profile
Adds recommended fundraising, traction, team, and artifacts fields for actual fundraising use.

### Agentic company profile
Adds `agentic_profile` and related modern AI-company fields.

### Investor review profile
Adds fund-side review metadata, questions, decisions, and follow-up structures.

### Syndication profile
Defines the safe subset and packaging rules for forwarding deals between firms.

This approach preserves adoption while still enabling depth.

---

## Separate founder-owned data from investor-owned data

This should become an explicit architectural principle.

### Founder-owned data
Data the company provides and controls:

- company
- fundraising
- traction
- market
- product
- team
- artifacts
- consent / permissions declared by the company

### Investor-owned data
Data created by the receiving fund or by a multi-firm workflow:

- intake metadata
- reviewer assignments
- internal status
- structured questions
- decision metadata
- feedback objects
- syndication forwarding notes
- co-investor sharing metadata

This boundary matters for trust.

Founders will be more willing to adopt the format if it is obvious that:
- their company profile is portable
- investor annotations are separate
- internal fund workflow data is not silently mixed into the founder record

---

## Best near-term wedge

The first use case should be narrow and real:

> **A founder submits one axiom.json package, and eLab Ventures + Grand Ventures can ingest it into their review workflows and optionally send structured follow-up or feedback.**

This is the right initial wedge because it directly advances the stated goals while staying realistic.

It proves:
- founder submission reuse
- investor ingestion
- optional feedback return
- early multi-firm interoperability

It also naturally opens the door to syndication later.

---

## Recommended priorities

## Priority 0 — Make the draft usable (next 2–4 weeks)

### 1. Ship a reference validator + assembler
Must-have functionality:
- validate section files
- validate manifest
- assemble top-level `axiom.json`
- validate assembled file
- validate all provided examples in CI

This is the single highest-leverage step.

Without this, adoption conversations are premature.

### 2. Publish a canonical release package
Add:
- canonical `manifest.json` instance, not just a schema
- downloadable/spec release bundle
- versioned release notes
- clear install/use instructions

### 3. Define compatibility policy
Publish explicit rules for:
- what counts as breaking vs non-breaking
- how draft fields evolve
- deprecation expectations
- extension/profile naming rules
- vocabulary evolution rules

### 4. Resolve standard identity details
Complete:
- domain/hosting for canonical schema IDs
- release hosting conventions
- public artifact URLs that feel permanent and real

---

## Priority 1 — Add the workflow pieces needed for the stated goals (next 30–60 days)

### 5. Add a structured feedback schema
This directly supports one of the strongest differentiators.

Recommended initial fields:
- `feedback.status`
- `feedback.questions`
- `feedback.follow_up_requests`
- `feedback.decline_reason_category`
- `feedback.recommendations`
- `feedback.notes`
- `feedback.updated_at`

Keep it optional.

VCs should be able to provide structured feedback if they want to, not be forced into it.

### 6. Add a syndication / sharing schema
This supports deal sharing between firms.

Recommended initial fields:
- share status
- forwarding fund
- recipient fund
- founder consent / sharing permission
- visibility scope
- what subset of the package is shareable
- notes / intro context

### 7. Add submission metadata and consent objects
Important for trust and operational clarity.

Recommended fields:
- submission timestamp
- submission channel
- package completeness
- founder consent for sharing
- consent for feedback return
- consent for agent-assisted completion if relevant

### 8. Add field provenance support for agent-assisted preparation
If one goal is founder preparation via agents, provenance will matter.

Useful concepts:
- source of each field where feasible
- confidence or verification status
- human-reviewed vs agent-drafted indicators

This does not need to be heavy at first, but it should be part of the architecture.

---

## Priority 2 — Create practical adoption surfaces (next 30–60 days)

### 9. Ship templates
At minimum:
- minimal founder template
- pre-seed founder template
- seed company template
- AI/agentic company template

### 10. Ship a human-readable renderer
Create a reference summary output that turns an axiom.json submission into:
- a one-page investment summary
- an analyst/partner screening memo

This is a major adoption unlock.

Why? Because even if the canonical source is JSON, humans still need an easy review artifact.

### 11. Ship VC ingestion examples
At minimum provide:
- CSV export mapping
- JSON webhook example
- field mapping examples for common internal workflows

Practical mapping targets:
- Airtable-style workflow
- Notion-style workflow
- HubSpot/Affinity-like CRM shapes

Even a few examples make the project much more real.

### 12. Add reusable code for human and agent submission
This should become a first-class part of the project, not an afterthought.

Recommended reusable components:

#### Submission SDKs
Create a small reference SDK in at least JavaScript/TypeScript, and possibly Python after that.

Core capabilities:
- load a template/profile
- validate partial and complete payloads
- assemble sectioned documents into a final `axiom.json`
- attach provenance / confidence / human-reviewed markers
- export share packages for investors
- render human-readable summaries

This SDK should be designed so both:
- human-facing apps
- agent-driven workflows

can use the exact same core logic.

#### Reference submission API shape
Define a simple reference API contract, even if only as docs/examples at first.

Suggested operations:
- `createSubmission()`
- `updateSubmissionSection()`
- `validateSubmission()`
- `finalizeSubmission()`
- `renderSubmissionSummary()`
- `prepareInvestorSharePackage()`
- `recordInvestorFeedback()`

That gives builders a concrete mental model for integrating axiom.json into portals, forms, CRMs, and agentic systems.

#### Reusable UI/form components
If this project is serious about human submission, publish reference components for common field groups:
- company basics
- fundraising section
- traction metrics
- team/founder details
- artifacts/data room
- consent/sharing settings

This could start as simple JSON-driven form definitions, then later evolve into React components or another reference UI kit.

#### Agent-safe write patterns
If agents are going to help prepare submissions, define the write model clearly:
- draft mode
- suggested values mode
- verified-by-founder mode
- locked/finalized mode

That prevents confusion about whether a field is:
- human-confirmed
- inferred from source material
- suggested by an agent
- copied from existing structured systems

---

## Prompt infrastructure for AI-forward startups and VCs

This is also worth treating as product infrastructure, not just documentation.

The project should ship a reusable prompt pack that helps both sides work with axiom.json.

### Startup-side prompt pack
Use cases:
- create first draft from website, memo, deck, and data room
- convert an existing pitch deck into structured axiom.json sections
- identify missing fields and propose follow-up questions
- rewrite weak founder answers into cleaner structured responses without changing factual meaning
- prepare a fund-specific export/profile without destroying the canonical base file

Recommended prompt assets:
- system prompt for “axiom.json founder drafting assistant”
- extraction prompts by section
- missing-information interview prompts
- validation/consistency prompts
- founder review and signoff prompts

### VC-side prompt pack
Use cases:
- generate screening summaries from axiom.json
- compare multiple submissions on a common rubric
- generate follow-up questions based on gaps or inconsistencies
- propose structured feedback for pass / hold / pursue outcomes
- prepare syndication forwarding notes for another fund

Recommended prompt assets:
- system prompt for “axiom.json investor intake analyst”
- memo-generation prompts
- compare-and-rank prompts
- follow-up question prompts
- feedback-return prompts
- co-investor forwarding prompts

### Prompt design principles
The prompt pack should be opinionated about a few things:
- preserve canonical schema fidelity
- separate extraction from evaluation
- separate founder-owned facts from investor opinions
- require explicit marking of inferred vs verified values
- discourage hallucinated metrics, claims, and credentials
- produce machine-readable structured outputs wherever possible

### What to publish
At minimum, publish:
- reusable prompt templates in `/prompts/`
- sample inputs and outputs
- guidance on when to use each prompt
- recommended model-agnostic patterns
- notes on what requires human review

A very practical structure would be:
- `prompts/startups/`
- `prompts/investors/`
- `prompts/shared/`
- `prompts/examples/`

---

## Governance recommendation

## Short-term governance posture
Keep the current editor/BDFL speed for now, but stop presenting the project as fully community-led before there is a real community structure behind it.

Suggested phrasing for the next phase:

> **Editor-led draft standard with design partner review**

That is more honest and more credible.

## Create a Design Partner Council
Recommended initial composition:
- eLab Ventures
- Grand Ventures
- one accelerator or founder platform
- one legal/ecosystem advisor
- one startup tooling/operator representative

The council does not need heavy formal power yet. Its initial value is:
- legitimacy
- reality-checking the spec
- field-level feedback
- pilot participation
- early coalition formation

## Publish governance upgrades by the end of the pilot
By the end of the first pilot, publish:
- versioning policy
- compatibility policy
- RFC cadence
- maintainer/design partner roles
- criteria for stable fields vs experimental fields
- extension/profile policy

---

## How eLab Ventures and Grand Ventures should split roles

The two firms should not just co-sponsor. They should validate different parts of the problem.

### eLab Ventures
Best role:
- AI-native use cases
- agent-assisted founder preparation
- structured feedback experiments
- testing `agentic_profile` relevance and value

### Grand Ventures
Best role:
- mainstream internal VC workflow validation
- screening and partner-review usability
- syndication / sharing flow validation
- general market credibility beyond AI-native edge cases

This is a strong combination.

eLab gives frontier relevance.
Grand gives conventional VC legitimacy.

---

## 90-day plan

## Days 1–30: make it real
Goal: turn the repo into something a founder and a fund can actually use.

Deliverables:
- reference validator/assembler
- CI validation of examples
- canonical manifest instance and release packaging
- founder templates
- investor review mapping guide
- first-pass feedback schema
- first-pass sharing/syndication schema
- one-page summary renderer

Operational work:
- reconstruct 5–10 historical startup submissions into axiom.json
- stress-test the schema against those payloads
- identify repeated off-schema questions and friction points

Success metrics:
- founder can produce a usable package in under 45 minutes
- analyst prep time falls materially vs current deck/form/email workflow
- example payloads cover real seed-stage submissions cleanly

## Days 31–60: run the closed pilot
Participants:
- eLab Ventures
- Grand Ventures
- 8–15 startups
- ideally one outside observer such as an accelerator or founder platform

Pilot workflow:
1. founder creates axiom.json submission
2. package goes to both firms
3. each firm ingests into internal screening flow
4. each firm uses structured follow-up / feedback where appropriate
5. at least one deal is forwarded/shared using the draft sharing package

Measure:
- completion rate
- submission time
- analyst time saved
- fields most used by investors
- fields ignored by investors
- recurring founder confusion points
- willingness of firms to send structured feedback
- usefulness of syndication/share packaging

## Days 61–90: tighten and expand
Use pilot evidence to:
- trim weak or unused fields
- move controversial fields into optional profiles/extensions
- clean up enums and vocabularies
- improve docs and templates
- stabilize a stronger `v0.2` draft

Then recruit 3–5 more design partners:
- one accelerator/founder platform
- one angel/syndicate platform
- one startup workflow or CRM tool
- one legal or cap-table ecosystem participant
- one additional VC firm

---

## Messaging strategy

Do not lead with “new industry standard.”
That sounds abstract and premature.

Lead with the workflow benefit.

### Recommended message for founders
Fill once, reuse everywhere.

- less reformatting
- less repeated data entry
- more structured submissions
- easier agent-assisted drafting from deck, website, memo, and data room

### Recommended message for investors
Faster intake, cleaner comparisons, easier internal review.

- less manual normalization
- easier screening
- easier comparison across deals
- better optional feedback workflows
- easier forwarding to co-investors

### Recommended message for ecosystem partners
A reusable machine-readable company profile layer.

- useful for applications
- useful for review workflows
- useful for CRM enrichment
- useful for portfolio and diligence tooling

---

## Adjacent standards and lessons worth borrowing

### Open Cap Table Format / Open Cap Table Coalition
Best analog.

Key lesson:
A standard wins when it solves shared operational pain and has a visible coalition, not just a repo.

What to copy:
- coalition mindset
- real validator/tooling
- interoperability framing
- ecosystem participation from adjacent players

### Open Contracting Data Standard (OCDS)
Best process/governance analog.

Key lesson:
Strong standards pair schema with:
- guidance
- codelists/vocabulary management
- extension mechanisms
- implementation support
- release discipline

### schema.org
Useful philosophical analog.

Key lesson:
Common-denominator interoperability beats overfitted workflow complexity.

This supports keeping axiom.json core lean.

---

## Specific spec changes to prioritize soon

Recommended additions or clarifications:
- `submission_metadata`
- `consent` / `sharing_permissions`
- `investor_questions`
- `investor_feedback`
- `review_status`
- completion metadata
- extension namespace pattern
- provenance support for agent-filled fields

Recommended cleanup targets:
- sector enums
- stage enums
- product status labels
- competitor-type labels
- automation-level labels in `agentic_profile`

Where possible, prefer extensible vocabularies or profile-specific vocabularies over narrow hard-coded enums.

---

## What I would do next if this were mine

In order:

1. Ship the validator/assembler and make examples pass in CI
2. Add a small reference SDK/API model for submission, rendering, sharing, and feedback
3. Publish reusable startup-side and VC-side prompt packs
4. Define founder-owned vs investor-owned data boundaries explicitly
5. Add feedback and syndication/share extensions
6. Create 3–4 high-quality templates and a one-page renderer
7. Run a closed eLab + Grand pilot with real startups
8. Use pilot data to refine the draft and publish `v0.2`
9. Stand up a design partner council and recruit additional partners
10. Only after that, push harder on broader industry standard positioning

---

## Bottom line

axiom.json is promising.

The spec direction is good, the framing is strong, and the project has a real chance if it stays disciplined.

But the next phase should be **evidence-driven**, not rhetoric-driven.

The path to becoming a real standard is:

- first become a useful workflow
- then become a repeatable interoperability layer
- then become a coalition-backed standard

That sequence gives the project the best odds of real adoption.
