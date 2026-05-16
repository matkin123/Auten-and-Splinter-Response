# ADR-0008: KFF data-lineage question resolved

Date: 2026-05-14 (v8)
Status: Active (foundational; supports ADR-0009 and ADR-0011)
Supersedes: none

## Context

V7 audit could not distinguish "KFF-published values" from "values derived from KFF
inputs." Without that distinction, the citation hard rule (later ADR-0011) cannot be
enforced.

## Decision

Verified via direct reading of KFF EHBS reports (1999, 2002, 2017, 2023, 2024, 2025):

- **KFF-canonical pre-2000 observations:** 1988, 1989, 1990, 1993, 1996, 1998, 1999.
  Values for 1988–1990 are growth rates only (KFF 2002 EHBS Exhibit 1.2, sourced from
  HIAA).
- **Not comparable:** 1991, 1992, 1994, 1995, 1997 (large-firm-only or unavailable).
- **KFF-published levels begin in 1999.** $5,791 in 1999.

## Citations / evidence

- KFF 1999 EHBS launch report (methodological-comparability statement).
- KFF 2002 EHBS Exhibit 1.2 (1988–1990 growth rates).
- KFF 2017, 2023, 2024, 2025 EHBS (confirms pre-2000 comparable years).

## Consequences

- Triggers ADR-0009 (NHEA-indicator interpolation method).
- Triggers ADR-0011 (citation hard rule).
- Any prior "1988 = $X" or "1990 = $Y" labeled "from KFF" is now provenance-flagged as
  external construct.
