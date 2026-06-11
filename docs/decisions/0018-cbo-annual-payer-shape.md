# ADR-0018: CBO annual income distribution as the payer-mix shape, MEPS-anchored

Date: 2026-06-11 (Session 2)
Status: Active
Supersedes: none — promotes the CBO files from the *cross-validation* role assigned in
ADR-0013 to a *model shape input*, and replaces the bare cubic-spline interior of the
payer-mix series mandated by ADR-0002. ADR-0013's MEPS anchors and channel collapse are
unchanged and still govern the levels.

## Context

The payer mix (admin / commercial / OOP share of each group's healthcare spending) had
Tier-A MEPS *levels* at 1988/2000/2019 (ADR-0013) but the **interior** years 2001–2018
were a bare cubic spline through those three points. That is the single weakest part of
the payer series: it invents a smooth monotone path between anchors and cannot see what
actually happened to the payer split during the dot-com ESI peak, the Great Recession, or
the ACA Medicaid expansion. The headline window is now 2000→2019 (ADR-0016), so the
interior shape is exactly the span the diagnostic charts (Session 6) will draw.

The data to fix this is already in the repo. CBO's *Distribution of Household Income*
(Pub 59509, 1979–2020) reports, by income quintile **and** top-1% (and the within-top
splits 81–90 / 91–95 / 96–99), every year: imputed Medicare benefits, Medicaid+CHIP
benefits, and employer-paid health-insurance premiums. ADR-0013 used it only to
cross-validate the MEPS anchors because the two sources measure conceptually different
things — CBO is a **premiums/contributions** basis (input to insurance), MEPS is a
**provider-payment / expenditure** basis (output). ADR-0013 quantified that gap on the
admin/(admin+commercial) ratio at 2019: +8.9pp (Q1), +11.3pp (Q2), +19.7pp (Q3), and
bounded it at ±20pp. That gap is real and must not be ignored — but it is a *level*
disagreement that drifts slowly, while CBO's *year-to-year movement* is exactly the
signal the cubic spline is missing.

This is the Session-2 task in `NEXT_SESSIONS.md`.

## Decision

**CBO Pub 59509 supplies the SHAPE (annual time-path) of the admin-vs-commercial split;
MEPS supplies the LEVELS at the 2000 and 2019 anchors (and the legacy 1988 anchor). A
piecewise-linear offset re-levels the CBO path onto MEPS at each anchor, exactly.**

Mechanics, per core group g ∈ {Q1, Q2, Q3} (`src/shares_and_payer.build_payer`):

1. **CBO admin-fraction** (premium basis):
   `f_cbo[g,y] = (medicare + medicaid_and_chip) / (medicare + medicaid_and_chip + employer_contrib_health_ins)`.
2. **MEPS target ratio** at each anchor: `r_meps[g,Y] = admin/(admin+commercial)` from the
   ADR-0013 anchor dict, for Y ∈ {1988, 2000, 2019}.
3. **Offset** `δ[g,Y] = r_meps[g,Y] − f_cbo[g,Y]` — this is exactly the basis gap ADR-0013
   measured. Interpolate δ piecewise-linearly between the anchor knots.
4. **Anchored ratio** `r[g,y] = clip(f_cbo[g,y] + δ(y), 0, 1)`. At an anchor year δ cancels
   the basis gap and `r = r_meps` **exactly**; in between, r carries the CBO movement on a
   smoothly-shifting basis correction.
5. **OOP** is interpolated on the MEPS-anchored cubic spline, unchanged — **CBO does not
   measure OOP** (it is outside CBO's income concept; ADR-0013), so CBO informs only the
   division of the *insured* portion. `non_oop = 1 − oop`; `admin = non_oop·r`;
   `commercial = non_oop·(1−r)`; renormalize to 1.
6. **B50** = the ADR-0013 pop-weighted blend `0.4·Q1 + 0.4·Q2 + 0.2·Q3` of the *annual*
   series (component-wise), which reproduces the B50 anchor dict at the anchors.

Because step 4 is exact at the anchors and OOP is unchanged there, **every anchor-year
share equals the MEPS value to machine precision, so the headline 2000→2019 wedge,
`window_shift_verify.py`, and the ADR-0013 anchor-derivation tests are all unchanged.**
Only the interior (2001–2018) moves. Verified by `scripts/cbo_payer_verify.py`.

### Two-axis data audit (the governing principle, NEXT_SESSIONS §1)

- **Coverage axis — strong.** CBO is annual, every year 2000–2019, every quintile *plus*
  the top-1% and the within-top splits. It covers 100% of the admin-vs-commercial split
  concept over the whole window.
- **Quality / concept-fit axis — caveated.** CBO is a premiums/contributions basis ~9–20pp
  off the MEPS expenditure basis (ADR-0013), and it does not measure OOP at all.

The tier follows the **weaker axis**, so CBO is used **only for what it is good at**: the
*shape* of the admin/commercial split. Its level disagreement is absorbed by the offset
(MEPS keeps the levels), and OOP is left to MEPS. Under this split the interior shape is
Tier-A; the endpoint *levels* inherit the MEPS Tier-A. No claim is made that CBO's
*levels* are correct — the opposite; the offset exists precisely because they are not.

### Bonus: the all-quintiles + top-1% panel (`build_payer_extended`)

CBO resolves the whole distribution, so the same machinery yields Q4, Q5, the within-top
splits (P81_90 / P91_95 / P96_99) and Top1 for free, 2000–2019. **Two-axis caveat, stated
plainly:** MEPS resolves the top of the distribution only to a single "High income"
(~top-40%) bucket. So Q4 and above share **one** MEPS level anchor (the High-income ratio
and OOP), and CBO supplies both their time-path **and the spread between them**. The
inter-group spread among Q4 / Q5 / Top1 is therefore on the CBO premium basis and is **not
MEPS-validated** — it is honest for the distributional *gradient* (admin-heavy bottom →
commercial-heavy top), not as per-group Tier-A levels above Q3. The extended-panel re-level
is anchored on the CBO Q4+Q5 aggregate matched to MEPS High income, exact at 2000/2019.

## Alternatives considered

- **Keep the bare cubic spline (status quo).** Rejected: invents a monotone interior and
  discards observed annual movement that exists in-repo. The whole point of Session 2.
- **Use CBO levels directly (drop MEPS anchoring).** Rejected: that would silently ship the
  +9–20pp premium-vs-expenditure basis error into the levels — exactly the dishonest
  "stellar source on the wrong concept" failure the two-axis principle forbids.
- **Multiplicative / log-ratio offset instead of additive-in-ratio.** Considered; the
  additive-in-ratio offset matches ADR-0013's framing (the gap is reported in percentage
  points of the ratio) and is monotone and bounded over the observed range. A log-odds
  blend gave indistinguishable interiors (gap < 0.3pp) and added opacity. Deferred.
- **CBO for OOP too.** Impossible — CBO has no OOP series; OOP stays on the MEPS spline.
- **Per-group MEPS anchors for Q4/Q5/Top1.** Impossible — MEPS POVCAT tops out at a single
  "High income" bucket. Hence the shared-anchor caveat above.

## Verification (pytest blocked)

`pytest` cannot run this session: the conda env has a NumPy 2.4.4 / OpenBLAS ABI break that
takes down pandas/scipy, so `import shares_and_payer` fails (Standing blocker,
`NEXT_SESSIONS.md`). Verified instead with the pure-stdlib endpoint script
`scripts/cbo_payer_verify.py` (same pattern as `window_shift_verify.py`), which
re-implements the build math from the raw CSVs + the transcribed anchor dict and asserts:

1. **Anchor exactness** — built admin:commercial ratio == MEPS at 1988/2000/2019 to 1e-9
   (Q1 .714/.851/.852, Q2 .400/.691/.692, Q3 .247/.451/.472). Headline preserved.
2. **CBO shape firing** — interior deviates from a flat MEPS-only line: max |dev| 0.020
   (Q1), 0.038 (Q2), **0.071 (Q3)**. Q3 shows the early-2000s commercial dip (r 0.451→0.391
   by 2005) and the post-2008 admin rise (→0.471 by 2010) the spline flattened.
3. Admin-ratio ∈ [0,1] for all 32 years × 3 groups.
4. B50 dict == the 0.4/0.4/0.2 blend at every anchor.
5. Extended panel re-levels onto MEPS High income exactly at 2000/2019; the admin gradient
   is monotone Q1 > Q3 > Q4 > Q5 > Top1 (2019: 0.852 / 0.472 / 0.364 / 0.233 / 0.238).

When the env is repaired, `tests/test_payer_mix.py` (new `TestCBOShapeInput` class) locks
the same invariants.

## Tests changed (CLAUDE.md rule 3 — ADR justification)

`tests/test_payer_mix.py`: **added** `TestCBOShapeInput` locking (a) anchor exactness of
the built series, (b) CBO shape firing in the interior, (c) the extended-panel High-income
re-level. **No existing verified value was changed** — the ADR-0013 raw-data, anchor-
derivation, reconciliation, and spline-envelope locks all still hold, because the anchors
are reproduced exactly. The only edit to existing tests is a docstring note pointing at
this ADR.

## Citations / evidence

- Congressional Budget Office. *The Distribution of Household Income, 2020.* Publication
  59509. November 2023. Tables 5 (composition of income before transfers and taxes:
  `employer_contrib_health_ins`, `medicare`) and 6 (means-tested transfers:
  `medicaid_and_chip`), by income group, 1979–2020. Files
  `data/raw/cbo_59509_comp_ibtt_1979_2020.csv`, `..._means_tested_transfers_1979_2020.csv`.
- Agency for Healthcare Research and Quality. *MEPS-HC Source of Payment by Poverty Status,
  2000 and 2019.* Used for the levels and the High-income extended anchor.
- ADR-0013 (MEPS anchors, channel collapse, the ±20pp basis gap this offset absorbs),
  ADR-0002 (time-varying payer mix this refines), ADR-0016 (2000→2019 headline window that
  makes the interior the relevant span), ADR-0011 (citation rule).

## Consequences

- `src/deflators.py` is unchanged in interface (`build_payer` still returns Q1/Q2/Q3/B50
  DataFrames indexed by year). Its annual GHI/alt paths now ride the CBO interior; the
  endpoint deflators and the headline wedge are byte-for-byte unchanged.
- Session 6 charts gain a true annual payer-mix path and an all-quintiles + top-1%
  distributional panel via `build_payer_extended`.
- The interior shape is now an *observed* series, not an interpolation artifact — it
  removes the "the spline invented the middle" line of attack on the diagnostic charts,
  while the offset keeps the defensible MEPS levels and the documented basis caveat.
- If a future session obtains a MEPS (or other expenditure-basis) tabulation that resolves
  Q4/Q5/Top1 individually, the extended-panel shared-anchor caveat can be retired; the core
  Q1/Q2/Q3/B50 build is unaffected.

## Open questions

- The offset is piecewise-linear in the ratio. Over a longer or more volatile window a
  Denton-style proportional benchmark could be considered; unnecessary at this drift.
- The legacy 1988→2000 segment now also rides CBO shape (CBO covers 1988), re-levelled onto
  the **Tier-B** 1988 anchor. This improves the legacy interior but does not upgrade the
  1988 anchor itself — still a candidate for the deferred 1987 NMES microdata work.
