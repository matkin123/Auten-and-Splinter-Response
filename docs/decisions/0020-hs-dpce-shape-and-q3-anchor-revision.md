# ADR-0020: hs[g,t] — distributional-PCE annual shape + Q3 anchor revision

Date: 2026-06-12
Status: Active
Supersedes: the bare cubic-spline interior of `build_hs` (2000–2019 segment only)
and the pre-existing Q3 2000/2019 hs anchors. The 1988 anchors, the pre-2000
spline segment, and all Q1/Q2/B50 anchors are unchanged.

## Context

`hs[g,t]` — the healthcare share of each group's consumption — multiplies the entire
healthcare basket in Step 4 of the model (`src/deflators.py`), making it the
highest-leverage weak input: three estimated anchors per group, cubic-splined, with
the 2000 base-year values Tier-C. U2 (`session_h_triage.md`) charged that a spline
through three estimated points, one self-described as "cubic-spline-friendly," fits
itself plus a smoothness prior.

Session 4 (`docs/HS_COVERAGE.md`) found exactly one source covering the full target
concept (all-payer health numerator ÷ total consumption denominator) for every
quantile, annually 2000–2023: the **BLS–BEA prototype Distribution of Personal
Consumption Expenditures** (Garner et al.). Verdict: Tier-B, SHAPE-only role —
its weak axis is the group definition (deciles of *equivalized expenditure* per
consumer unit, not income-ranked tax units; reranking is material per
Gindelsky–Martin 2024) plus prototype status and an imputation-heavy numerator.

The pre-build probe (HS_COVERAGE.md §5 item 5) surfaced a conflict that had to be
resolved before any shape could be applied: the model's Q3 anchors had the share
**falling** 18.0% → 16.5% over 2000→2019, while every observed series **rises**.

## Decision 1 — Q3 anchor revision (changes the Q3 headline wedge)

**The falling Q3 pair does not survive.** Three independent series, three ranking
bases, one sign:

| Series | Basis | 2000 → 2019 | Trend |
| --- | --- | --- | --- |
| dPCE prototype, D5–6 health-services share | expenditure-ranked CU | 17.3% → 20.6% | **+3.3pp** |
| NIPA aggregate `s_health` (in-repo, `pce_nominal_and_share.csv`) | all households | 13.6% → 17.1% | **+3.6pp** |
| CBO middle quintile (Medicare+Medicaid+ESI)/IBTT (in-repo Pub 59509 files) | income-ranked | 9.6% → 14.9% | **+5.3pp** |
| Model anchors (pre-ADR-0020) | income-ranked | 18.0% → 16.5% | **−1.5pp** |

The old pair also fails internally: the 2000 value was a Tier-C
"cubic-spline-friendly midpoint" (no citation), and the 2019 Tier-B hand-derivation
**excluded Medicaid** from the numerator — defensible pre-ACA, a concept error by
2019, when CBO imputes $3,100/hh of Medicaid+CHIP to the middle quintile (the model's
hs concept must weight the full all-payer basket, including the Medicaid-financed
admin leg).

**Both anchors re-derived with one consistent method** (the same hand-derivation
family as the old 2019 anchor, corrected and applied symmetrically):

```
hs[Q3,Y] = [ (medicare + medicaid_chip + employer_contrib_ESI) / (1 − oop_share[Q3,Y]) ]
           / inc_after_transfers_taxes[middle_quintile, Y]
```

- Components and income: CBO Pub 59509 additional-data tables 03/05/06, middle
  quintile, ranked by income before transfers and taxes (`data/raw/cbo_59509_*.csv`;
  table 03 newly registered). All values are CBO 2020 dollars; within-year ratios are
  unit-free.
- OOP gross-up: the ADR-0013 MEPS Q3 OOP shares (0.190 in 2000, 0.132 in 2019),
  converting the three non-OOP components to an all-payer total under the model's
  channel collapse (admin + commercial = non-OOP).
- Denominator: income after transfers and taxes as the consumption proxy. The 2019
  value ($76,200) matches the published report exhibit ("Average Household Income,
  Means-Tested Transfers, and Federal Taxes, by Income Group, 2019 and 2020")
  exactly.

| Anchor | Old | New | Computation |
| --- | --- | --- | --- |
| hs[Q3,2000] | 0.180 (Tier-C) | **0.140 (Tier-B)** | (3100+2800+900)/0.810 / 60,100 = 13.97% |
| hs[Q3,2019] | 0.165 (Tier-B) | **0.187 (Tier-B)** | (5200+4100+3100)/0.868 / 76,200 = 18.75% |

New trend +4.8pp — between the expenditure-ranked +3.3pp and the no-OOP CBO +5.3pp.

**Named caveats (why this stays Tier-B, not A):** premium/contribution-basis CBO
components grossed up by an expenditure-basis MEPS OOP share (the ADR-0013 ±20pp
basis caveat, partially absorbed because numerator and denominator both carry CBO's
in-kind valuations); income-after-T&T as a consumption proxy (defensible for the
middle quintile where saving is small — and *only* there: applied to Q1/Q2 the income
denominator collapses below consumption and the method overstates hs, which is why it
is NOT extended to them); CBO values rounded to $100 (±0.3pp on the ratio).

**Q1/Q2/B50 anchors survive.** Their trends are corroborated by the observed shape
(anchor vs observed: Q1 +6.7 vs +7.6pp, Q2 +5.2 vs +4.9pp, B50 +6.5 vs +5.4pp), and
the same CBO derivation applied to Q2 as a probe lands within ~1pp of the 2019 anchor
(26.7% vs 27.7%). Levels are not comparable across ranking bases, so no level claim
is made either way; the Tier-C Q1/Q2 2000 levels remain Tier-C, now with a
trend-corroboration note in `docs/ANCHOR_AUDIT.md`.

### Headline consequence (narrative discipline — reported, not preserved)

All price indexes are rebased 2019 = 100, so the endpoint wedge depends on hs only at
the **base** year; the 2019 anchor revision moves no endpoint wedge, and the entire
effect is hs[Q3,2000] 0.18 → 0.14:

| Group | Wedge (pre-0020) | Wedge (ADR-0020) | % dissolved |
| --- | --- | --- | --- |
| Q1 | 3.16 | 3.16 | 13.8% |
| Q2 | 3.17 | 3.17 | 15.5% |
| Q3 | 2.81 | **1.79** | **9.1%** |
| B50 | 3.10 | 3.10 | 14.5% |

The Q3 wedge **shrinks**. The "middle-squeeze / Q3-hardest" reframe anticipated in
NEXT_SESSIONS.md does **not** emerge from this correction — the opposite: on current
inputs Q3 is now clearly the *smallest* wedge and the cross-group spread re-opens
with Q1/Q2 at the top (~1.4pp spread vs the ~0.37pp uniform collapse reported at
ADR-0016). Whether the Session-5 commercial-leg work (time-varying α, RAND-ratio)
revives a Q3 squeeze is an open empirical question; this ADR does not prejudge it.
The legacy 1988-base wedge is unchanged (it depends on the untouched 1988 anchors).

## Decision 2 — dPCE annual shape, level-anchored (wedge-neutral by construction)

**The dPCE prototype supplies the SHAPE (annual time-path) of hs[g,t] over
2000–2019; the income-ranked anchors keep the LEVELS.** Mechanics, per group
(`src/shares_and_payer.py`):

1. **Observed share**: from `table1data`, health = line 16 ("Health care",
   **services only**), total PCE = line 1; decile columns are shares of the
   category's national total, `Total` is national $B. For group g over deciles D:
   `obs[g,y] = (Σ_D h_d · H) / (Σ_D p_d · P)`.
2. **Decile→group mapping**: Q1 = D1–2, Q2 = D3–4, Q3 = D5–6, B50 = D1–5 — the
   same construction as the model's income groups, but **expenditure-ranked
   quantiles are never relabeled as income quantiles**; the ranking-basis caveat
   travels with every use.
3. **Offset re-level (ADR-0018 pattern)**: `hs[g,y] = obs[g,y] + δ(y)` with δ
   piecewise-linear between knots δ(2000) = anchor₂₀₀₀ − obs₂₀₀₀ and
   δ(2019) = anchor₂₀₁₉ − obs₂₀₁₉. Exact at both anchors, so anchor-year values —
   and hence the endpoint wedge — equal the anchor dicts to machine precision; only
   the interior path changes.
4. **Pre-2000**: the legacy 1988→2000 segment stays on the cubic spline through the
   three anchors (the prototype starts at 2000; the 1988 window gains nothing).

Offsets are stable and same-signed at both knots for every group (Q1 +8.7→+7.8pp,
Q2 +3.2→+3.5pp, Q3 −3.3→−1.9pp, B50 +4.3→+5.4pp) — the post-revision anchor trends
and the observed trends are mutually consistent, which is what Decision 1 bought.
Had the shape been forced through the old sign-opposite Q3 anchors, the offset would
have drifted −0.7→−4.1pp, warping the observed rise into a fall — manufacturing
exactly the U2 artifact.

### Two-axis data audit (NEXT_SESSIONS.md governing principle)

- **Coverage axis — strong**: the full concept (all-payer numerator including
  imputed Medicare/Medicaid/employer premiums ÷ total consumption), every decile,
  every year 2000–2023. One named coverage limit: **drugs are not separable**
  (pharma sits inside line 12 "Other nondurable goods" with no health split), so the
  shape is the health-*services* share (~88% of PCE health). No drug allocation is
  approximated.
- **Quality / concept-fit axis — caveated**: deciles of equivalized *expenditure*
  per CU, not income-ranked tax units (only ~50% of households share an income and
  consumption decile; Gindelsky–Martin 2024); prototype/research status; numerator
  ~80% imputed from CMS NHE + MEPS-IC.

Tier follows the weaker axis → **Tier-B, SHAPE role only**. Adopting the prototype's
*levels* would swap correctly-ranked estimates for wrongly-ranked observations; the
offset construction rejects that trade, exactly as ADR-0018 did for CBO payer levels.

### U2 robustness (the spline-fits-itself charge, answered)

`scripts/hs_shape_verify.py` §4 reports the interior deviation of the legacy
quadratic-through-anchors and a linear interpolation from the observed re-levelled
path, 2001–2018: the quadratic missed by up to **4.2pp (Q1)** / 3.7pp (Q3) — e.g.
the observed Q1 path is flat-to-falling 2001–2013 and jumps +2.4pp across 2014–15
(ACA Medicaid expansion), a shape no 3-knot interpolation can produce. The endpoint
wedge is identical under all three paths by construction; what the upgrade buys is
an honest interior for the annual charts and the removal of the U2 attack surface.

## Alternatives considered

- **Keep the spline, add the dPCE as a sensitivity only.** Rejected: U2 stands as
  long as the *default* interior is a smoothness prior; the observed path is
  strictly better information in the SHAPE role and is wedge-neutral.
- **Adopt dPCE levels.** Rejected (two-axis): wrong ranking basis — see above.
- **Force the shape through the old Q3 anchors.** Rejected: manufactures the U2
  artifact (offset drift −0.7→−4.1pp inverts the observed trend).
- **Keep hs[Q3,2019]=16.5 and only lower the 2000 anchor.** Rejected: the 16.5
  derivation excludes Medicaid (concept error post-ACA) and is inconsistent with
  the method used for the revised 2000 anchor; symmetric re-derivation is the only
  defensible pairing.
- **Extend the CBO re-derivation to Q1/Q2 levels.** Rejected: income-after-T&T is
  a usable consumption proxy only where saving ≈ 0 and income ≥ consumption holds;
  at the bottom of the distribution the denominator fails (negative saving,
  underreported income) and the method overstates hs. Q1/Q2 keep their anchors with
  trend corroboration noted.
- **Proportional (ratio) offset instead of additive.** Considered; additive matches
  ADR-0018, offsets are small and stable, and bounds are enforced by the existing
  clip. A ratio offset gave indistinguishable interiors. Deferred.

## Verification (pytest blocked)

`pytest` cannot run: the conda env NumPy 2.4.4 ABI break takes down pandas/scipy
(standing blocker, NEXT_SESSIONS.md). Verified instead by
**`scripts/hs_shape_verify.py`** (stdlib + openpyxl only), which independently
re-implements the extraction and build math and asserts:

1. Extraction matches HS_COVERAGE.md §5 (Q1 16.80/24.36, Q2 19.29/24.18,
   Q3 17.27/20.60, B50 18.16/23.59, percent, 2000/2019).
2. Re-levelled path == anchors at 2000/2019 to 1e-12, every group.
3. Headline: Q1/Q2/B50 wedges byte-identical to the committed table; Q3
   2.81 → 1.79pp, traced entirely to hs[Q3,2000].
4. The U2 interior-deviation table above.

`scripts/window_shift_verify.py` (HS dict updated to the ADR-0020 anchors)
reproduces the same headline and confirms the 1988 legacy rows are unchanged.

## Tests changed (CLAUDE.md rule 3 — ADR justification)

- **Added** `tests/test_hs_shape.py`: extraction locks, anchor exactness for both
  scenarios, ADR-0020 Q3 anchor values, shape-firing (interior ≠ linear/spline),
  pre-2000 spline regression. Runs when the env is repaired.
- `src/shares_and_payer.verify_time_varying`: the interior-within-anchor-interval
  assertion was removed — the observed Q1 path legitimately dips below its 2000
  value mid-decade, so the old assert encoded the spline's monotonicity, not a
  model invariant. Replaced with anchor-exactness + non-constancy.
- No other existing verified value changed. `tests/test_payer_mix.py` and
  `tests/test_anchors.py` do not lock hs values.

## Citations / evidence

- BLS, *Distribution of Personal Consumption Expenditures* (prototype, 2000–2023),
  March 2025 version, NIPA vintage 2024-09-26; `table1data`, lines 1 and 16.
  Landing: https://www.bls.gov/cex/pce-ce-distributions.htm (manual download —
  BLS bot-blocks scripted access). File:
  `data/raw/distributional-pce-2000-2023.xlsx` (gitignored).
- Garner, T. et al., BLS Working Paper ec220120 (methodology; CE/PCE health
  ratios and NHE/MEPS-IC imputation), and FESAC deck 2022-06-10 — see
  `docs/HS_COVERAGE.md` §6 for the full source list.
- Gindelsky, M. & Martin, R. (BEA ACM 2024) — income-vs-consumption reranking
  magnitudes (the ranking-basis caveat).
- Congressional Budget Office, *The Distribution of Household Income, 2020*
  (Pub 59509, Nov 2023): additional-data-for-researchers tables 03 (average
  household income, incl. `inc_after_transfers_taxes`), 05 (IBTT components:
  `medicare`, `employer_contrib_health_ins`), 06 (means-tested transfers:
  `medicaid_and_chip`), households ranked by income before transfers and taxes.
  Files `data/raw/cbo_59509_avg_household_income_1979_2020.csv` (new, this ADR)
  and `cbo_59509_comp_ibtt_1979_2020.csv` / `cbo_59509_means_tested_transfers_1979_2020.csv`
  (ADR-0018). cbo.gov bot-blocks scripted access; table 03 was retrieved from the
  Internet Archive snapshot (2025-02-22) of
  https://www.cbo.gov/system/files/2023-11/59509-additional-data-for-researchers.zip
  — same zip the ADR-0018 files came from. The report-exhibit cross-check
  (middle-quintile income after transfers and taxes 2019 = $76,200) is from the
  published report PDF, table "Average Household Income, Means-Tested Transfers,
  and Federal Taxes, by Income Group, 2019 and 2020."
- AHRQ MEPS-HC source-of-payment (ADR-0013) — the Q3 OOP shares 0.190/0.132.
- ADR-0011 (citation rule), ADR-0013 (channel collapse, OOP shares), ADR-0016
  (2000→2019 window), ADR-0018 (shape/level offset pattern).

## Consequences

- The Q3 headline row moves: wedge 2.81 → 1.79pp, % dissolved 14.3 → 9.1%
  (CLAUDE.md table updated). Q1/Q2/B50 rows unchanged. The cross-group story on
  current inputs: Q1/Q2 ≈ 3.2pp, Q3 1.8pp — the uniform-wedge collapse reported at
  ADR-0016 partially re-opens, but *away* from the anticipated Q3-hardest reframe.
- The base-year exposure flagged in CLAUDE.md ("hs[g,2000] Tier-C at the base
  year") is closed for Q3 (now Tier-B, cited derivation) and reduced for the rest
  (annual observed shape + trend corroboration); Q1/Q2 2000 levels remain Tier-C.
- The 2000–2019 interior of hs is now an observed series; Session-6 charts can show
  the ACA-era inflection honestly.
- `hs[g,t]` for 2020+ is available in the source (to 2023) but unused (window ends
  2019).
- Anyone re-deriving the build needs the manually-downloaded xlsx; re-download is
  manual (BLS bot-block), documented in `docs/DATA_SOURCES.md`.
