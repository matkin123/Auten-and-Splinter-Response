# ADR-0009: Benchmark-and-NHEA-indicator method for KFF 1988–1998

Date: 2026-05-14 (v8)
Status: Active
Supersedes: ADR-0007 (V7 literature-shaped chain)

## Context

KFF EHBS publishes annual family-premium *levels* only from 1999 forward. For 1988–1998,
KFF reports only *growth rates* at irregular benchmark years (1988, 1989, 1990, 1993,
1996, 1998, 1999), and large-firm-only or unavailable for 1991, 1992, 1994, 1995, 1997
(per ADR-0008).

V7's literature-shaped chain (ADR-0007) was an improvement over the phantom $2,200
anchor, but its $2,930 1988 level is itself not KFF-published — it's an external
construct. Per the citation hard rule (ADR-0011), this is unacceptable.

## Decision

Adopt "Option 2" benchmark-and-indicator interpolation (per senior-economist external review):

- **Benchmarks:** 1988, 1989, 1990, 1993, 1996, 1998, 1999 = $5,791
  (Tier-A from KFF Exhibit 1.2 of 2002 EHBS for growth rates; 1999 level from KFF 1999
  launch report).
- **Indicator series:** CMS NHE Table 21, *Per-Enrollee Estimates of Private Health
  Insurance (PHI)* — YoY growth rates as the indicator for unobserved years.
- **Method:** Within each benchmark segment (e.g., 1990→1993), apply NHEA YoY growth
  scaled by a per-segment factor chosen so the chain hits each benchmark exactly.
  Standard PSZ-tradition approach.

The 1988 base year is retained (see ADR-0010). The 1988–1998 segment is flagged in
charts and methodology as "benchmark-and-indicator-constructed."

## Alternatives considered

- **Move base year to 1999.** Rejected — loses 11 years of the 1988–2019 window, weakens
  the headline, can't be directly compared to A&S's 1988-base reporting.
- **Drop 1988–1998 entirely.** Rejected — same loss-of-window problem; also gives up the
  managed-care era narrative.
- **Continue with V7 literature-shaped chain.** Rejected — fails ADR-0011 citation rule;
  also produces a visibly wrong 5-yr MA inflation chart shape.

## Citations / evidence

- KFF 2002 EHBS Exhibit 1.2 (benchmark growth rates 1988–1999).
- KFF 1999 EHBS launch report (1999 level $5,791, methodological-comparability statement).
- KFF 2017, 2023, 2024, 2025 EHBS (confirms 1988, 1993, 1996, 1998, 1999 as comparable
  pre-2000 observations).
- CMS NHE Table 21, *Per-Enrollee Estimates of Health Insurance* — the indicator series.
- Senior-economist external review (v8 chat).

## Consequences

- Session A implements this.
- ADR-0012 (placeholder, finalized in Session A) records the specific chaining direction
  (forward from 1988 vs backward from 1999) and the per-segment scaling factors.
- Robustness panels accompany the headline (see ADR-0010):
  - 1999-base-only as fully-observed sanity check
  - Log-linear interpolation as stress test
- 1988–1998 segment moves Tier-B → Tier-A only after Session A and ADR-0012 are committed.

## Open questions

Chaining direction — backward from 1999 is preferred to avoid circularity in the 1988
base. Locked in ADR-0012 before code is written.
