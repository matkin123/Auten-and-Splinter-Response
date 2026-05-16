# ADR-0005: Report two 1988-anchor scenarios for transparency

Date: 2026-04 (v5)
Status: Active
Supersedes: none

## Context

The 1988 Q1 payer-mix anchor (ADR-0004) is the single most consequential pre-2000
assumption. Reasonable reviewers may want to see results under the V5-era placeholder for
back-comparability.

## Decision

Report both scenarios in robustness panels:

- **"transfer_v5"**: V5-placeholder anchor (preserved for back-comparability)
- **"dickman_revised"**: Dickman 2016 anchor (current baseline)

## Consequences

- Charts show both lines in the robustness section.
- Headline reports `dickman_revised`; sensitivity tables include `transfer_v5`.

## Open questions

- After Session B (CBO/MEPS), should we add a third "cbo_back_extrapolated" scenario
  that uses CBO 2018 patterns scaled to 1988? Lower priority.
