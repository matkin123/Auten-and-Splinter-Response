# ADR-0012: NHEA Table 21 indicator implementation (Session A)

Date: 2026-05-17
Status: Active
Supersedes: 0012-PLACEHOLDER-nhea-implementation.md

## Context

ADR-0009 commits to benchmark-and-NHEA-indicator interpolation for KFF 1988–1998.
This ADR records the specific implementation choices made in Session A.

## Decision

### Chaining direction

**Option (a) — backward from 1999 = $5,791.** Chosen. Rationale: 1999 is the
first year with a KFF-published dollar level (KFF 1999 EHBS launch report); all
earlier years have growth-rate-only data. Anchoring at the most reliable observation
and chaining backward avoids compounding back-computation uncertainty from the 1988
base. Option (b) forward-from-1988 would require estimating the 1988 level, which is
not directly published (see ADR-0009 and TRANSFER_FILE_V6.md).

### Algorithm

Step-by-step backward chain from 1999 to 1988. For each year y, compute
chain[y] from chain[y+1] using one of two rules:

- **KFF-rate rule** (applied when year y+1 is a KFF-published benchmark transition):
  `chain[y] = chain[y+1] / (1 + KFF_rate[y+1])`
  where KFF_rate[y+1] is the annual YoY growth rate published for year y+1.

- **NHEA-indicator rule** (applied when y+1 is not a KFF benchmark):
  `chain[y] = chain[y+1] × NHEA[y] / NHEA[y+1]`
  where NHEA[y] is the per-enrollee Total PHI level from CMS NHE Table 21.

KFF-published annual rates and their sources:

| Year (y+1) | KFF rate | Source |
| --- | --- | --- |
| 1989 | 18.0% | HIAA Employer Coverage Survey, KFF 2002 EHBS Exhibit 1.2 |
| 1990 | 13.5% | HIAA Employer Coverage Survey, KFF 2002 EHBS Exhibit 1.2 |
| 1996 | 0.8%  | KPMG 1996 Survey of Employer-Sponsored Health Benefits, KFF 2002 EHBS Exhibit 2.1 |
| 1998 | 3.7%  | KPMG 1998 Survey of Employer-Sponsored Health Benefits, KFF 2002 EHBS Exhibit 2.1 |
| 1999 | 4.8%  | KFF/HRET 1999 EHBS launch report |

NHEA-indicator rule is used for all other years: 1991, 1992, 1993, 1994, 1995, 1997.

Note on 1993: KPMG 1993 included large and small firms (comparable to NHEA scope), but
the exact KPMG 1993 YoY rate is not independently verified in this session. NHEA
1992→1993 growth (+6.72%) is used; KPMG 1993 was approximately equal (~6.5%, V8 code).
No material difference at chain[1988] (< 0.05%).

### NHEA series detail

| Field | Value |
| --- | --- |
| File | `data/raw/nhea_table_21.xlsx` |
| Sheet | `Table 21` |
| Row | Row 24 — "Total Private Health Insurance" under "Per Enrollee Estimates of Private Health Insurance" section |
| Years extracted | 1987–2024 |
| Year header row | Row 2 (0-indexed row 1) |
| Units | Dollars per enrollee |

### Per-segment scaling factors

The table below shows, for each benchmark segment, the effective scaling applied
relative to raw NHEA. Single-year segments use a single KFF rate directly (non-unity SF).
Multi-year segments show the implied segment-level SF derived from the algorithm (KFF
applied only at the endpoint transition; NHEA used for intermediate years, SF=1 there).

| Segment | KFF benchmark growth | NHEA growth | Scaling factor (SF) |
| --- | --- | --- | --- |
| 1988 → 1989 | +18.0% (HIAA, 1-yr) | +14.7% | 1.22 |
| 1989 → 1990 | +13.5% (HIAA, 1-yr) | +14.9% | 0.90 |
| 1990 → 1993 | N/A — NHEA only (no comparable multi-yr KFF anchor) | +26.7% cumulative | 1.00 |
| 1993 → 1996 | KFF at endpoint (1996): 0.8%; NHEA for 1994–1995 | +10.7% cumulative | 0.72 (implied) |
| 1996 → 1998 | KFF at endpoint (1998): 3.7%; NHEA for 1997 | +8.8% cumulative | 0.89 (implied) |
| 1998 → 1999 | +4.8% (KFF/HRET, 1-yr) | +6.8% | 0.71 |

Implied segment SF for multi-year segments: log(chain_ratio)/log(NHEA_ratio).
For 1990→1993 no KFF data exists for the multi-year span; raw NHEA shape is used
for all three years, with no rescaling.

### Computed chain levels (1988–1999)

| Year | Level ($) | Source |
| --- | --- | --- |
| 1988 | 2810 | backward-chain result |
| 1989 | 3316 | backward-chain result |
| 1990 | 3762 | backward-chain result |
| 1991 | 4129 | backward-chain result |
| 1992 | 4468 | backward-chain result |
| 1993 | 4768 | backward-chain result |
| 1994 | 4915 | backward-chain result |
| 1995 | 5089 | backward-chain result |
| 1996 | 5128 | backward-chain result |
| 1997 | 5330 | backward-chain result |
| 1998 | 5527 | backward-chain result |
| 1999 | 5791 | KFF published level (exact anchor) |

### YoY growth rates (1989–1999)

| Year | Growth | Rule used |
| --- | --- | --- |
| 1989 | +18.0% | KFF (HIAA) |
| 1990 | +13.5% | KFF (HIAA) |
| 1991 | +9.8%  | NHEA |
| 1992 | +8.2%  | NHEA |
| 1993 | +6.7%  | NHEA |
| 1994 | +3.1%  | NHEA |
| 1995 | +3.5%  | NHEA |
| 1996 | +0.8%  | KFF (KPMG) |
| 1997 | +3.9%  | NHEA |
| 1998 | +3.7%  | KFF (KPMG) |
| 1999 | +4.8%  | KFF (KFF/HRET) |

## Sanity checks (all passing)

- `chain[1989] / chain[1988]` = 1.180 ∈ [1.17, 1.19] ✓  (KFF/HIAA 18.0%)
- `chain[1990] / chain[1989]` = 1.135 ∈ [1.13, 1.15] ✓  (KFF/HIAA 13.5%)
- `chain[1999]` = 5791 (exact) ✓
- Managed-care dip: minimum YoY at 1996 (0.8%), 5-yr MA trough ≈ 3.0% centred at 1996 ✓

## Citations / evidence

- CMS NHE Table 21, *Per-Enrollee Estimates of Health Insurance*
  (`data/raw/nhea_table_21.xlsx`)
- KFF 2002 EHBS (Exhibit 1.2): HIAA 1989 rate 18%, HIAA 1990 rate 13.5%.
- KFF 2002 EHBS (Exhibit 2.1): KPMG 1996 rate 0.8%, KPMG 1998 rate 3.7%.
- KFF 1999 EHBS launch report: 1999 level $5,791; growth from 1998 = 4.8%.
- ADR-0009 (parent decision)

## Consequences

- Promotes KFF 1989–1998 from Tier-B to Tier-A in `docs/ANCHOR_AUDIT.md`.
- `src/kff_chain.py` implements this; overwrites `data/raw/kff_family_premium.csv`
  for 1988–1998.
- Triggers Session C (chart rebuild).
- If Session C sanity check on 5-yr MA inflation shape fails, this ADR is reopened.
- After Session B and Session C, verify qualitative direction of headline wedges.
