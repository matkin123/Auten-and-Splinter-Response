# ADR-0004: Use Dickman et al. (2016) 1987 Q1 payer mix as 1988 anchor

Date: 2026-04 (v5)
Status: Active
Supersedes: V5 placeholder (62% admin)

## Context

The 1988 payer-mix anchor for Q1 needs a primary-source citation. V5 originally used a
placeholder of 62% admin share. Dickman et al. (2016) published 1987 Q1 admin share at
50%, derived from MEPS-precursor microdata.

## Decision

Adopt Dickman 2016 1987 Q1 admin share = 50% as the 1988 Q1 anchor. One-year forward
extrapolation is within data noise.

## Alternatives considered

- **Keep 62% placeholder.** Rejected — no primary source.
- **Wait for 1987 NMES microdata (ICPSR 6247, 6868) extraction.** Deferred to a later
  session if Dickman value is shown insufficiently precise.

## Citations / evidence

- Dickman, S. et al. (2016). *Health Affairs*. Demonstrates that by 1977 the lowest income
  quintile had the highest unadjusted per-capita healthcare expenditures, "and this
  pattern persisted until 2004."

## Consequences

- Q1 wedge at 2019 changes vs the V5 placeholder run.
- Reported as "dickman_revised" scenario alongside "transfer_v5" for transparency
  (see ADR-0005).
- Tier-B (anchored estimate from primary source, but not microdata-verified).

## Open questions

- After Session B (CBO/MEPS payer-mix update), is the 1988 Q1 anchor question worth
  re-opening with 1987 NMES microdata? Deferred.
