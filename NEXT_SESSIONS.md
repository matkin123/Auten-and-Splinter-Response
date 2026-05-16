# Next Sessions (A, B, C)

Each session = one Claude Code chat = one PR. Do not combine.

Sessions A and B can run in either order. Session C runs only after both A and B are merged.

---

## Session A — NHEA Table 21 → KFF 1989–1998 chain

**Implements Open Item 1 from `archive/TRANSFER_FILE_V6.md`.**

### Prerequisites

- CMS NHE Table 21 (per-enrollee PHI) xlsx file at `data/raw/`. Download from
  https://www.cms.gov/data-research/statistics-trends-and-reports/national-health-expenditure-data
  → NHE Tables ZIP → look for *"Expenditures, Enrollment and Per Enrollee Estimates of
  Health Insurance"*.

### Resume prompt

```
Task: NEXT_SESSIONS.md → Session A (NHEA Table 21).
Read CLAUDE.md, then docs/decisions/0009-nhea-indicator-method.md
and docs/decisions/0012-PLACEHOLDER-nhea-implementation.md.
Implement the benchmark-and-NHEA-indicator KFF series for 1988–1998.
Lock the chaining-direction decision in ADR-0012 BEFORE writing code.

Exit criteria below. Single commit, single PR.
Do NOT touch payer-mix anchors (Session B). Do NOT rebuild charts (Session C).
```

### Algorithm choice to lock before coding

Two options. ADR-0012 must record which is chosen and why:

- **(a) Anchor at 1999=$5,791. Chain backward.** Apply NHEA YoY growth × per-segment
  scaling. Scaling factor per benchmark segment (1998→1999, 1996→1998, 1993→1996,
  1990→1993, 1989→1990, 1988→1989) chosen so chain hits each KFF benchmark growth rate
  exactly. **Preferred** — anchors at the most reliable observation; avoids circularity
  in the 1988 back-computation.
- **(b) Anchor at 1988 (back-computed from 1989 published 18.0% growth). Chain forward.**
  Symmetric but compounds back-computation uncertainty.

### Exit criteria

1. `src/kff_chain.py` implements the chosen algorithm.
2. `docs/decisions/0012-nhea-implementation.md` written (replacing placeholder):
   chaining direction, scaling factor logic, NHEA series used, sanity-check values.
3. `tests/test_kff_chain.py` with assertions:
   - `chain[1989] / chain[1988]` ∈ [1.17, 1.19]   (KFF/HIAA 18.0%)
   - `chain[1990] / chain[1989]` ∈ [1.13, 1.15]
   - `chain[1999]` == 5791 (exact)
4. `docs/ANCHOR_AUDIT.md` updated: KFF 1989–1998 promoted Tier-B → Tier-A.
5. `pytest` green.
6. Single commit, single PR.

### Out of scope

- Payer-mix anchors (Session B).
- Chart rebuilds (Session C).
- Changes to α or any other model parameter.

---

## Session B — CBO 2018 DHI + MEPS HC → payer-mix anchors

**Implements Open Item 2 from `archive/TRANSFER_FILE_V6.md`.**

### Prerequisites

None (CBO and MEPS are public, fetchable in-session via web_fetch).

### Resume prompt

```
Task: NEXT_SESSIONS.md → Session B (CBO 2018 DHI + MEPS HC).
Read CLAUDE.md, then docs/decisions/0003-alpha-blend-kff-toward-bea.md,
docs/decisions/0004-dickman-1988-anchor.md, and docs/ANCHOR_AUDIT.md.

Extract:
  - CBO 2018 DHI (publication 57061), Exhibit 3 / 3-3: Q1 Medicaid/Medicare/ESI imputed
    values. Use as 2019 anchor.
  - AHRQ MEPS HC Source-of-Payment by Income Quintile, 2000 and 2019.
Replace Tier-C anchors in src/shares_and_payer.py with extracted Tier-A values.

Exit criteria below. Single commit, single PR.
Do NOT rebuild charts (Session C).
```

### Extractions required

1. **CBO 57061 Exhibit 3 / 3-3** — https://www.cbo.gov/publication/57061. Medicaid + Medicare
   + ESI imputed values by quintile, 2018. Use as 2019 anchor (CBO publishes with ~2-yr lag).
2. **AHRQ MEPS HC** — https://meps.ahrq.gov/mepsweb/. Source-of-Payment by Income Quintile,
   2000 (for 2000 anchor) and 2019 (cross-check against CBO).

### Exit criteria

1. `src/shares_and_payer.py` updated with new anchors. Each value has an inline citation.
2. `docs/decisions/0013-cbo-meps-anchors.md` written (replacing placeholder): source
   choices, year alignment (CBO 2018 → 2019 model anchor), cross-check rationale,
   reconciliation rule if CBO and MEPS disagree.
3. `tests/test_payer_mix.py` with assertions:
   - CBO 2019 vs MEPS 2019 agree within ±5pp on each Q × (Medicaid / Medicare / ESI / OOP)
     cell.
   - MEPS 2000 anchor falls within the cubic-spline envelope between Dickman 1988 and
     CBO 2019 (sanity bound, not exact).
4. `docs/ANCHOR_AUDIT.md` updated: 2019 payer-mix Tier-C → Tier-A; 2000 Tier-C → Tier-A
   (or Tier-B if CBO/MEPS disagreement requires manual reconciliation).
5. `pytest` green.
6. Single commit, single PR.

### Out of scope

- Chart rebuilds (Session C).
- Dickman 1988 anchor (already Tier-B; separate question, not v9).
- KFF chain (Session A).

---

## Session C — Rebuild model + charts

**Runs only after Sessions A and B are merged.**

### Resume prompt

```
Task: NEXT_SESSIONS.md → Session C (rebuild).
Read CLAUDE.md, docs/decisions/0010-1988-base-year.md, docs/STYLE_GUIDE.md.

Run make data, then make charts. Verify headline numbers against CLAUDE.md
"Headline result" table; expect drift; document the delta in ANCHOR_AUDIT.md.

Do NOT change methodology. If a test fails, fix the test only with an ADR justification.
```

### Exit criteria

1. `make data` runs clean.
2. `make charts` produces all 4 charts in `output/charts/`.
3. `pytest` green. Any updated anchor value has an ADR justification.
4. New section in `docs/ANCHOR_AUDIT.md`: *"Headline impact of v9 updates"* with
   before/after wedge values for Q1, Q2, Q3, B50.
5. **Visual sanity check on Chart 3** (5-yr MA inflation, right panel) — must show the
   historical shape:
   - ~14% in 1988–89
   - trough at ~2–3% in 1995–96 (managed-care era)
   - peak ~11% in 2002
   - drift down to ~4% by 2019

   If wrong, the KFF chain has a bug → back to Session A.
6. Single commit, single PR.

### Out of scope

- No methodology changes.
- No new ADRs (this session implements; it doesn't decide).
- No re-extraction of any anchor.

---

## After Session C

Model is review-ready. Suggested follow-ons (not v9):

- **α tightening** via HCCI commercial-vs-Medicare price-growth differential extraction.
- **1987 NMES microdata** (ICPSR 6247, 6868) → upgrade Dickman 1988 anchor Tier-B → Tier-A.
- **D6–D10 expansion** if podcast scope expands beyond B50.
- **Draft Capitalisn't write-up** — entirely separate workstream, not a Claude Code session.
