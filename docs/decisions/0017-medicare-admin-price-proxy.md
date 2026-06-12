# ADR-0017: Medicare-specific administered-price proxy (critiques U10/U18)

Date: 2026-06-10 (drafted); 2026-06-12 (published, Session 3-B, with primary-series δ_Medicare)
Status: Active
Supersedes: none

## Context

The administered leg of each group's healthcare basket (the Medicare/Medicaid
fee-schedule portion of spending) is priced in the model with **BEA PCE-Healthcare**
(`prices_real.pce_health`, FRED DHLCRG3A086NBEA, ×2.68 over 1988→2019). Round-2
adversarial review raised two linked objections:

- **U10:** BEA PCE-Healthcare is an **all-payer** chain-type price index. It blends
  Medicare, Medicaid, commercial, and OOP transaction prices. Using it as the
  *administered* proxy imports commercial price growth into the admin leg, so the
  admin leg is biased **up** — genuinely administered prices grew slower.
- **U18:** The α blend (ADR-0015) discounts the *commercial* leg toward a price
  concept but leaves the admin leg raw. If the admin proxy is itself an all-payer
  index, the correction is asymmetric: we shrink commercial growth but not the
  commercial growth that is hiding inside "admin."

Why this matters for the narrative: at α=0.5 the cross-group GHI multipliers are
nearly identical (commercial √7.33 ≈ ×2.71 vs admin ×2.68 is a numerical
coincidence), so the headline spread is driven almost entirely by healthcare
*share* (Tier-C), not by payer mix. Opening a genuine commercial-vs-administered
**growth gap** is what activates the payer-mix mechanism — the mechanism the whole
critique rests on.

## Decision

Add a Medicare-specific administered-price path = **BEA discounted by a constant
differential δ pp/yr**, holding 2019 anchored at 100:

    medicare_admin[y] = pce_health[y] · exp((δ/100)·(2019 − y))

Scenarios δ ∈ {0.25, 0.5, 0.8} pp/yr; **δ = 0.25 is central** (the primary-series
Medicare estimate — see the identification section below); δ = 0 reproduces BEA
exactly. **Keep BEA (δ = 0) as the headline baseline.** Report Medicare as a
**named sensitivity**, not a silent headline swap.

Wiring:
- `prices_real.medicare_admin_price(delta_pp=0.25)` — returns the discounted series.
- `deflators.build_deflators(admin_price_source='bea'|'medicare', medicare_delta_pp=0.25)`.
  The Medicare path replaces the admin leg in **Step 3 (GHI) only**. Step 1
  (`pce_ex_health`) keeps BEA PCE-Health because it is a national-accounts identity
  (PCE-total minus PCE-health), independent of the group admin proxy.

### Why δ stays Tier-C — but δ_Medicare is now computed from primary series

This section was rewritten on publication (Session 3-B). The draft justified δ as
*literature-anchored* throughout. The Session 3 coverage exploration
(`docs/ADMIN_PRICE_COVERAGE.md`) changed that for the **Medicare half**: it found a
near-comprehensive set of primary administered-price series for Medicare, so the
Medicare portion of δ is no longer literature-anchored — it is computed. The
**Medicaid half** remains unidentified (no national annual price series), which is
why the leg as a whole is still Tier-C.

**δ_Medicare = ~0.25 pp/yr, computed (`scripts/medicare_delta_primary.py`).** A
2000→2019 Medicare administered-price composite was built from primary series:
- **Hospital (IPPS + OPPS), 59% of the priced legs** — CMS "Actual Regulation
  Market Basket Updates" (final-rule payment updates): raw market-basket update
  pre-FY2012, "Market Basket Update less Productivity Adjustment" from FY2012 (ACA
  §3401) onward, with documented forecast-error finals. Composite hospital path
  ×1.68 (2.72%/yr) — *faster* than BEA all-payer.
- **Physician (PFS conversion factor), 30%** — the **actual CF updates** (AMA
  *History of the Medicare Conversion Factor Under the SGR*, Table 10-3 + narrative;
  −5.4% in 2002, 0–1.6% SGR patches, MACRA +0.5%/yr 2016–19), **not the MEI**
  (the MEI is the input-cost index and overstates the administered price). CF path
  ×1.11 (0.54%/yr) — nearly flat for two decades.
- **SNF (nursing, 6%) and HHA (home health, 6%)** — SNF/HHA PPS actual updates,
  same MB-less-productivity convention; ×1.58 and ×1.66.
- **Weights:** NHE2024 Medicare-by-setting shares (`ADMIN_PRICE_COVERAGE.md` §1),
  four priced legs renormalized, **Part D excluded** (see the Part D flag below).

The composite grows **×1.475 (2.05%/yr)** vs BEA PCE-Health **×1.548 (2.30%/yr)**,
so **δ_Medicare = 0.25 pp/yr** (robust to weighting: 0.24 on 2000 weights, 0.26 on
2019 weights). This is a **lower bound** on the realized gap: update factors track
the administered price of a payment unit, while realized price-per-service can drift
*up* via case-mix/coding (DRG creep), so realized Medicare price growth ≥ the
update-factor composite and the realized δ_Medicare ≤ 0.25.

**This is materially below the draft's literature-anchored central of 0.5 — and
below the old {0.3, 0.5, 0.8} floor.** The reason is conceptual: the RAND/HCCI
evidence concerns the *commercial-vs-Medicare* level gap (commercial ≈ 240–250% of
Medicare, widening), but BEA PCE-Health is *all-payer* and already blends in the
slow Medicare path, so the *Medicare-vs-all-payer* gap is much smaller than the
commercial-vs-Medicare gap. The primary series corrects the draft's overstatement.

**δ_Medicaid stays bracketed (Tier-C, the binding constraint).** ≥85% of Medicaid
PHC has no national annual price series for 2000→2019, and ~69% MCO penetration
makes provider prices structurally unobservable (`ADMIN_PRICE_COVERAGE.md` §3). The
one observable component — physician fees, ~14% of Medicaid PHC — sits at ~0.66–0.75
of Medicare in 8 survey-year snapshots with no sustained catch-up, which bounds
*levels* but not *growth*. So the Medicaid growth differential is unidentified.

**Combined admin-leg δ band, re-anchored on the primary series.** The model's admin
leg prices Medicare + Medicaid jointly, so the applied δ is a blended differential.
With δ_Medicare ≈ 0.25 (Medicare ≈ 57.5% of the admin leg):
- **δ = 0.25 (central, default):** Medicaid assumed to track the computed Medicare
  path — the best-identified scenario.
- **δ = 0.5:** moderate extra Medicaid-specific discount (implies δ_Medicaid ≈ 0.85).
- **δ = 0.8:** large Medicaid discount and/or realized-vs-update drift upper bound.

The band now brackets the *Medicaid* uncertainty (plus the realized-price caveat)
rather than the Medicare differential, which is pinned. Per ADR-0011 the leg stays
flagged **Tier-C (estimate)** because its central value rests on the unidentified
Medicaid half. A future Tier-A promotion still requires a Medicaid price series
(T-MSIS-based work begins ~2016) and/or a payer-split PPI extraction (BLS WPU5121*
begins ~2005).

### Part D is not administered (flag)

~14% of 2019 Medicare PHC is retail prescription drugs (Part D), whose prices are
negotiated by private plan sponsors, not administered fee schedules — a *concept*
exclusion, not a data hole. It is **excluded from the δ_Medicare composite** above.
It also means that treating the entire Medicare share of a group's basket as
"administered" in the payer mix slightly **overstates** the administered share in
later years (Part D did not exist before 2006). This is small at the group level but
should be carried into the payer-mix discussion and the Session 6 narrative.

### Sensitivity results (α=0.5, dickman_revised; `scripts/medicare_admin_sensitivity.py`)

δ=0.25 is the primary-series Medicare central; 0.5 / 0.8 are Medicaid-discount
sensitivities. Admin multiplier 1988→2019: δ0.0 ×2.68 · δ0.25 ×2.48 · δ0.5 ×2.29 ·
δ0.8 ×2.09. (Commercial @α=0.5 ×2.71; OOP/CPI-Med ×3.60.)

**1988 base — wedge gap_pp:**

| group | δ0.0 | δ0.25 | δ0.5 | δ0.8 |
| --- | --- | --- | --- | --- |
| Q1  | 7.56 | 6.39 | 5.20 | 3.77 |
| Q2  | 5.26 | 4.65 | 4.04 | 3.30 |
| Q3  | 4.06 | 3.73 | 3.39 | 2.99 |
| B50 | 5.42 | 4.68 | 3.94 | 3.05 |

Q1 stays hardest-hit at every δ (its 80% admin share means a slower admin path
shrinks *its* wedge most, 7.56→3.77, but it starts so far ahead it is never
overtaken). Q3−Q1 spread narrows −3.50→−0.78pp.

**2000 base — wedge gap_pp:**

| group | δ0.0 | δ0.25 | δ0.5 | δ0.8 |
| --- | --- | --- | --- | --- |
| Q1  | 3.16 | 2.11 | 1.04 | −0.25 |
| Q2  | 3.17 | 2.46 | 1.74 | 0.87 |
| Q3  | 2.81 | 2.44 | 2.07 | 1.63 |
| B50 | 3.10 | 2.35 | 1.59 | 0.68 |

The qualitative story is window-dependent. At the **primary-series central δ=0.25**
the 2000-base middle-squeeze flip is *present but mild*: Q2 (2.46) edges out Q3
(2.44) and Q1 (2.11), Q3−Q1 = +0.33pp — the bottom is no longer hardest, but the
middle does not yet dominate decisively. The clean **"Q3/ESI middle hardest"**
ordering only emerges at δ≥0.5 (Q3−Q1 +1.03→+1.88pp), i.e. it depends on the
*Medicaid-discount* scenarios, not on the well-identified Medicare differential.
This is the honest reading: the primary series supports a real but modest
distributional tilt; the strong middle-squeeze claim is contingent on the
unidentified Medicaid half. At δ=0.25 the middle (Q3) dissolves 12.5% of its A&S
2000→2019 growth vs the bottom's 9.2%.

**Trade-off the numbers make explicit:** the Medicare correction (i) opens a
commercial-admin growth gap and so **tilts the wedge toward the working middle**,
mildly at the primary-series δ=0.25 and decisively only under the larger
Medicaid-discount scenarios, while (ii) **shrinking the aggregate B50 magnitude**
(2000-base B50 3.1→2.4pp at δ=0.25, →1.6pp at δ=0.5). It tilts the *distribution* of
the wedge toward the middle while lowering the *level* — the smaller, better-
identified δ does proportionally less of both than the draft's 0.5 assumed.

## Alternatives considered

- **Promote Medicare to baseline now (drop BEA).** Still rejected: even with
  δ_Medicare computed, the *combined* leg is Tier-C because the Medicaid half is
  unidentified, and silently swapping the headline proxy would violate the "no
  numerical claim without a citation / one logical change per PR" conventions.
  Revisit once a Medicaid price series exists.
- **Extract a true administered index for both payers** (BLS PPI payer splits +
  CMS Medicare market basket + a Medicaid price series). The Medicare half is now
  done from primary series (this ADR); the Tier-A blocker is the Medicaid half —
  BLS payer-split PPI (WPU5121*) starts ~2005 and national Medicaid prices are
  largely unobservable (T-MSIS work begins ~2016). Deferred.
- **Apply δ to the ex-health decomposition too.** Rejected: `pce_ex_health` is a
  BEA national-accounts identity; discounting it would double-count and is not
  what U10 asks for. δ touches the admin leg of GHI only.
- **Time-varying δ(t)** (front-loaded pre-ACA, larger post-2010). Plausible but
  unidentified without the payer-split series; the constant-δ band already brackets
  the headline. Deferred with the same trigger as α(t) in ADR-0015.

## Citations / evidence

Primary series used to compute δ_Medicare (see `docs/ADMIN_PRICE_COVERAGE.md` §5–§6
and `scripts/medicare_delta_primary.py`):
- **CMS "Actual Regulation Market Basket Updates"** (final-rule payment updates by
  setting and year) — `data/raw/actual-regulation-market-basket-updates.zip`
  (extracted `data/raw/mbu_extract/`). IPPS/OPPS/SNF/HHA legs; raw MB pre-FY2012,
  MB-less-productivity from FY2012 (ACA §3401), documented forecast-error finals.
- **AMA, *History of the Medicare Conversion Factor Under the SGR*** (Table 10-3 +
  narrative) — `data/raw/ama_medicare_conversion_factor_history.pdf`. Actual PFS CF
  updates for the physician leg (NOT the MEI input-cost index).
- **CMS NHE2024** Medicare-by-setting PHC shares — weights for the composite
  (`docs/ADMIN_PRICE_COVERAGE.md` §1).
- FRED **DHLCRG3A086NBEA** (BEA PCE-Health, all-payer; `data/raw/pce_health_raw.csv`)
  — the index δ_Medicare is measured against.

Corroborating (Medicaid-side and direction-of-gap, not used for the Medicare point):
- **RAND Hospital Price Transparency** studies (Whaley et al.): commercial hospital
  prices ≈ 240–250% of Medicare, ratio widening — a *commercial-vs-Medicare* level
  gap, larger than the *Medicare-vs-all-payer* gap δ_Medicare measures.
- **HCCI** Health Care Cost & Utilization Reports; **CBO Pub 57422**: commercial
  growth outpaced Medicare price growth across the 2010s.
- **Urban Institute / Zuckerman** Medicaid-to-Medicare fee index (snapshots ~0.66–
  0.75): bounds Medicaid fee *levels*, leaving the Medicaid growth differential
  unidentified.
- **BLS PPI** WPU5121* (Medicare/commercial inpatient hospital) — payer-split
  producer prices from ~2005, a future Tier-A promotion lead, not used here.

## Consequences

- `prices_real.medicare_admin_price()` and `deflators.build_deflators(admin_price_source=, medicare_delta_pp=)`
  are the permanent wiring. Default (`'bea'`) leaves the headline byte-for-byte
  unchanged — existing tests and charts are unaffected.
- `scripts/medicare_admin_sensitivity.py` is the scipy-free endpoint verification
  artifact (exact for the headline; the spline only moves intermediate years).
- ANCHOR_AUDIT.md carries Tier-C rows for the δ differential and its band.
- `scripts/medicare_delta_primary.py` is the scipy-free artifact that computes
  δ_Medicare from the primary series; re-run it if the NHE weights or update files
  are refreshed.
- The α=0.5 "coincidental" GHI collapse (U18) is resolved as a *reported* result:
  the payer-mix mechanism is real but only visibly separates the groups once the
  admin proxy is corrected — and the primary series shows that separation is
  modest at the well-identified Medicare differential.

## Open questions

- **Promotion trigger:** the Medicare half is now primary-series; the remaining
  blocker to a Tier-A admin baseline is a national annual **Medicaid** price series
  (T-MSIS-based research begins ~2016) and/or a BLS payer-split PPI extraction
  (~2005→). When either exists, revisit promoting the corrected admin path to the
  baseline and BEA to the sensitivity.
- **Window interaction:** at the primary-series δ=0.25 the "middle hardest" flip is
  mild on the 2000 base (Q2≈Q3) and absent on the 1988 base; the decisive version
  needs δ≥0.5 (a Medicaid-discount assumption). Session 6 must state the
  hardest-hit claim as scenario-contingent, not assert it from the Medicare data
  alone (ADR-0016 window already adopted).
- **Could not run `pytest`** this session — the conda env has a NumPy 2.4.4 /
  scipy / OpenBLAS ABI break (`libopenblas.0.dylib` missing). The default-path
  invariance is argued analytically (BEA branch is unchanged code) and verified via
  the scipy-free endpoint script, but the full suite should be run once the env is
  repaired.
