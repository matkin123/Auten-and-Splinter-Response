# Tornqvist with constant weights collapses to Laspeyres

Status: Resolved (ADR-0002)
Severity: High (pre-fix)
Source: V5 self-audit; reiterated in V6.

## Claim

A Tornqvist index computed with constant healthcare-share and payer-mix weights is
arithmetically equivalent to a Laspeyres with those weights. If 2019 weights are used,
the wedge is overstated by 1–2 pp because healthcare's share is held at its high 2019
value across the full 1988–2019 window.

## Stakes

B50 wedge at 2019: overstated by ~1.5 pp with constant 2019 weights.

## Resolution path

Implement cubic-spline interpolation between 1988, 2000, and 2019 anchors for both the
healthcare-share series `hs[g]` and the payer-mix series `payer[g]`.

## Status detail

ADR-0002 documents the Tornqvist choice and the time-varying-weights requirement.
Sessions A (KFF chain) and B (CBO/MEPS) further harden the underlying anchors that the
spline interpolates between.
