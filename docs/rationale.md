
# Rationale

## Why a new format?
Company information is usually fragmented across decks, forms, docs, and ad-hoc emails. axiom.json provides one portable source of truth.

## Why now (LLMs)?
LLM-native workflows can extract richer insights from structured inputs. A consistent JSON profile reduces prompt-time normalization and improves repeatability.

## Why JSON?
JSON is ubiquitous, tool-friendly, and easy to validate with standard JSON Schema tooling.

## Why segment + manifest?
The segment-manifest pattern makes submissions modular. Founders can share partial data, while tools can deep-merge top-level sections into one axiom.json document.

## Why almost nothing required?
High required-field counts suppress participation. v0.1.0-draft optimizes for low-friction adoption and incremental completion.

## Why CC-BY for spec + MIT for tooling?
CC-BY-4.0 keeps the specification broadly reusable with attribution. MIT keeps implementation tooling straightforward for maintainers and integrators.

## What we got wrong
