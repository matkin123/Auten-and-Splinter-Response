# ADR-0012: NHEA Table 21 indicator implementation

Date: <TBD — Session A>
Status: **Proposed (placeholder)** — Session A will finalize
Supersedes: none

## Context

ADR-0009 commits to benchmark-and-NHEA-indicator interpolation for KFF 1988–1998. This
ADR records the specific implementation choices made in Session A.

## Decision (Session A to fill in)

**Chaining direction — pick ONE before writing code:**

- [ ] **(a) Backward from 1999=$5,791.** *Preferred.* Anchors at the most reliable
      observation; avoids circularity in the 1988 back-computation.
- [ ] **(b) Forward from 1988 (back-computed from 1989 published 18.0% growth).**
      Symmetric but compounds back-computation uncertainty.

**Per-segment scaling factors:** (Filled in after computation)

| Segment | KFF benchmark growth | NHEA growth | Scaling factor |
| --- | --- | --- | --- |
| 1998 → 1999 |  |  |  |
| 1996 → 1998 |  |  |  |
| 1993 → 1996 |  |  |  |
| 1990 → 1993 |  |  |  |
| 1989 → 1990 |  |  |  |
| 1988 → 1989 |  |  |  |

**NHE Table 21 source detail:**

- File path: `data/raw/<filename>.xlsx`
- Sheet name: <fill in>
- Column / row for PHI per-enrollee: <fill in>
- Years extracted: 1988–2019

## Sanity checks (must pass before commit)

- `chain[1989] / chain[1988]` ∈ [1.17, 1.19]   (KFF/HIAA 18.0%)
- `chain[1990] / chain[1989]` ∈ [1.13, 1.15]
- `chain[1999]` == 5791 (exact)
- 5-yr MA inflation series, after Session C rebuild, shows the historical shape:
  ~14% (1988–89), trough ~2–3% (1995–96), peak ~11% (2002), drift to ~4% (2019).

## Citations / evidence

- CMS NHE Table 21, *Per-Enrollee Estimates of Health Insurance*
  (`data/raw/<filename>.xlsx`)
- KFF 2002 EHBS Exhibit 1.2 (benchmark growth rates)
- ADR-0009 (parent decision)

## Consequences

- Promotes KFF 1989–1998 from Tier-B to Tier-A in `docs/ANCHOR_AUDIT.md`.
- Triggers Session C (chart rebuild).
- If sanity check on 5-yr MA inflation shape fails post-rebuild, this ADR is reopened.

## Open questions

After Session B (payer-mix update) and Session C (rebuild), do the headline wedges remain
qualitatively the same direction? Logged for Session C verification.
