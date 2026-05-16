# ADR-0013: CBO 2018 DHI + MEPS HC payer-mix anchors

Date: <TBD — Session B>
Status: **Proposed (placeholder)** — Session B will finalize
Supersedes: V5/V6 Tier-C 2000 and 2019 payer-mix anchors

## Context

ADR-0002 requires time-varying payer-mix anchors at 1988, 2000, 2019. The 1988 anchor is
Tier-B (Dickman 2016, ADR-0004). The 2000 and 2019 anchors are currently Tier-C estimates
inherited from earlier sessions, not directly extracted.

## Decision (Session B to fill in)

**2019 anchor source:**

- CBO 2018 Distribution of Household Income, Exhibit 3 / 3-3
  (URL: https://www.cbo.gov/publication/57061)
- Use CBO 2018 values as the 2019 anchor (CBO publishes with ~2-year lag; 2019 not
  separately available; cross-check via MEPS 2019).

**2000 anchor source:**

- AHRQ MEPS HC Source-of-Payment by Income Quintile, year 2000
  (URL: https://meps.ahrq.gov/mepsweb/)

**Per-quintile values (filled in after extraction):**

| Quintile | Medicaid | Medicare | ESI imputed | OOP | Source |
| --- | --- | --- | --- | --- | --- |
| Q1, 2000 |  |  |  |  | MEPS HC |
| Q2, 2000 |  |  |  |  | MEPS HC |
| Q3, 2000 |  |  |  |  | MEPS HC |
| Q1, 2019 |  |  |  |  | CBO + MEPS |
| Q2, 2019 |  |  |  |  | CBO + MEPS |
| Q3, 2019 |  |  |  |  | CBO + MEPS |

## Sanity checks (must pass before commit)

- CBO 2019 vs MEPS 2019 agree within ±5pp on each Q × (Medicaid / Medicare / ESI / OOP)
  cell.
- MEPS 2000 anchor sits within the cubic-spline envelope between Dickman 1988 anchor and
  CBO 2019 anchor (sanity bound, not exact equality).

## Reconciliation rule (CBO 2018 vs MEPS 2019 disagreement)

If CBO and MEPS disagree by >5pp on any cell:

- Default to **CBO** for ESI imputed value (their core methodological strength).
- Default to **MEPS** for Medicaid / Medicare (household-survey strength).
- Document the divergence in `docs/ANCHOR_AUDIT.md`.
- If divergence >10pp, downgrade the affected cell to Tier-B with reconciliation note.

## Citations / evidence

- CBO Publication 57061, *The Distribution of Household Income, 2018*.
- AHRQ MEPS Household Component, *Source of Payment by Income*, 2000 and 2019.
- ADR-0002 (parent), ADR-0004 (1988 anchor), ADR-0011 (citation rule).

## Consequences

- Promotes 2019 payer-mix Tier-C → Tier-A.
- Promotes 2000 payer-mix Tier-C → Tier-A (or Tier-B if reconciliation triggered).
- Triggers Session C (rebuild).
- Cubic-spline interpolation between 1988 (Dickman), 2000 (MEPS), 2019 (CBO+MEPS) now
  spans only Tier-A and Tier-B anchors.

## Open questions

After Session C, are any quintile-year cells still Tier-B/C such that further extraction
work is warranted? Logged for post-v9 review.
