# ADR-0002: Tornqvist decomposition for group deflator

Date: 2026-04 (v5)
Status: Active
Supersedes: none

## Context

Group-specific deflators must combine non-healthcare PCE prices with healthcare prices,
weighted by each group's actual consumption shares. Index-formula choice matters: a naive
Laspeyres with fixed 2019 weights overstates the wedge by 1–2 pp by holding healthcare's
share at its high 2019 value across the full 1988–2019 window.

## Decision

Use Tornqvist (chain-weighted geometric mean) decomposition. Healthcare-share weights `hs[g]`
and payer-mix weights `payer[g]` are time-varying via cubic-spline interpolation between
1988, 2000, and 2019 anchors.

## Alternatives considered

- **Laspeyres with 2019 weights.** Rejected — overstates wedge by ~1–2 pp.
- **Paasche.** Rejected — symmetric problem in reverse.
- **Fisher.** Defensible alternative; Tornqvist preferred because it matches BEA's own
  approach to PCE construction (preserves homotheticity, allows substitution).

## Citations / evidence

- BEA NIPA Methodology documents on chain-weighted price indexes.
- Diewert (1976) on superlative index numbers.

## Consequences

- Time-varying weights require anchor extraction at multiple years (the focus of
  Sessions A and B).
- The 2000 anchor for `hs[g]` is interpolated, not directly observed — a known limitation
  flagged in `docs/ANCHOR_AUDIT.md`.
- The 2000 payer-mix anchor moves from interpolated → MEPS-extracted in Session B.

## Open questions

- Test sensitivity to the spline form (cubic vs piecewise-linear) for the 1988→2000 segment,
  particularly around the 1995–96 managed-care era. Logged for post-Session C robustness work.
