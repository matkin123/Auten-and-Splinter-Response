# Healthcare share hs[g,t]: sourcing map + availability verdict (Session 4)

Date: 2026-06-12
Type: data-exploration deliverable (NEXT_SESSIONS.md Session 4). **Not an ADR, not a
build, not a tier re-assignment.** The question answered here: does any public source
give **observed health-share-of-consumption by income quintile, annual, 2000–2019**,
scored honestly on the two-axis (coverage × quality) gate — or does `hs[g,t]` stay on
its three estimated Tier-C/B spline anchors (the single weakest input in the model,
`session_h_triage.md` U2)?

**Verdict: PASS — conditional.** One source exists that covers the *full* target
concept (all-payer healthcare numerator ÷ total-consumption denominator) for *every*
quantile in *every* year 2000–2023: the **BLS–BEA prototype Distribution of Personal
Consumption Expenditures** (Garner et al.). Its weak axis is neither years nor concept
but the **group definition**: deciles of *equivalized expenditure* (consumer units),
not the income-ranked tax-unit quintiles A&S use. That mismatch plus prototype status
caps it at **Tier-B as a SHAPE input** (annual time-path), level-anchored at
income-ranked anchors — the exact ADR-0018 pattern. Every other candidate fails an
axis outright (§2). Build deferred to a follow-on session (§5); BLS bot-blocks
automated download, so the files must be pulled manually.

---

## 1. Target concept

`hs[g,t]` is the weight on the group healthcare index in the group deflator
(`src/deflators.py`: `log(alt) = hs·log(GHI) + (1−hs)·log(pce_ex_health)`). The GHI is
the *all-payer* blend (admin + commercial + OOP legs), so the concept `hs` must
measure is:

- **Numerator:** total healthcare consumed by group g — out-of-pocket **plus**
  employer-paid premiums **plus** government-financed care (Medicare/Medicaid imputed
  value). NOT household cash outlays alone.
- **Denominator:** group g's total consumption, inclusive of that imputed healthcare.
- **Group dimension:** income-ranked quintiles (Q1/Q2/Q3 of the A&S distribution),
  to match the payer-mix legs and A&S's own ranking.
- **Time dimension:** annual 2000–2019 (the ADR-0016 headline window).

Current state: 3 anchors per group (1988/2000/2019), cubic-splined; 2000 and several
others Tier-C estimates; `hs[Q3,1988]` self-identified "weakest anchor in the model"
(`docs/ANCHOR_AUDIT.md`). U2's charge — the spline fits itself plus a smoothness
prior — stands until an observed annual path exists.

## 2. Candidate map (two-axis scorecard)

Score each axis separately; tier follows the weaker axis.

| Source | Numerator concept | Denominator | Groups | Years | Quality | Weaker axis → verdict |
| --- | --- | --- | --- | --- | --- | --- |
| **BLS–BEA distributional PCE** | All-payer PCE health (OOP + employer + Medicare/Medicaid) — **exact** | Total equivalized PCE — **exact** | Deciles/quintiles of **equivalized expenditure** (CU), not income | **2000–2023 annual** | Prototype; health numerator ~80% imputed from CMS NHE + MEPS-IC (§3) | Group-ranking basis + prototype status → **Tier-B, SHAPE use** |
| Standard CEX tables (Table 1101 etc.) | OOP + household-paid premiums only — **~20% of concept** (§4) | CE total expenditures (underreported, ~60% of PCE) | **Income-before-taxes quintiles ✓** | Annual, 1984– ✓ | Tier-A survey, published SEs | Numerator concept coverage → **FAIL (coverage)** |
| MEPS-HC summary tables | All-payer payments for care (excl. premium load) — strong | **None** (family income only, not consumption) | Poverty categories ≈ ADR-0013 Q1/Q2/Q3 mapping ✓ | Annual, 1996– ✓ | Tier-A household+provider survey | Denominator → **FAIL (coverage)** |
| CBO annual files (in repo, Pub 59509/57061) | Imputed Medicare + Medicaid + employer contrib — **missing OOP** | Income (after transfers/taxes), not consumption | Income-ranked quintiles + top splits ✓ | Annual, 1979–2020 ✓ | Tier-A administrative/model | Numerator gap + denominator → **FAIL (coverage)** |
| BEA–BLS joint DPI×PCE distribution | (total PCE only) | total PCE | **Equivalized-DPI (income) deciles ✓** | 2004–2022 | Prototype | **No health category published** → FAIL |
| Aguiar–Bils; Fisher-Johnson-Smeeding; Dickman et al. 2016 | various | various | various | End ~2010 / not annual / end ~2012 | Academic one-offs | Years axis → FAIL (benchmarks only) |

The CEX row is the trap the two-axis principle exists to catch: income-ranked, annual,
Tier-A quality — and silent on ~80% of the concept. For the record, CE-published
healthcare shares by income quintile (July 2017–June 2018) run 9.3 / 10.0 / 8.9 / 8.6
/ 6.6% (BLS Consumer Expenditures report 2019) vs the ~12–24% all-payer shares the
distributional PCE shows (§3) and the model's current 16.5–32.2% anchors. The gap *is*
the employer + government slice.

## 3. The conditional pass: BLS–BEA distributional PCE

What it is: BLS (Garner et al.), jointly with BEA, allocates **total NIPA PCE** across
CE consumer units, publishing prototype distributional statistics for **2000–2023**
(most recent update March 2025), including **PCE spending shares by decile of
equivalized total expenditure** — i.e., the published object includes healthcare share
of consumption by quantile, annually.

Health numerator construction (Garner FESAC deck, 2022-06-10; BLS WP ec220120): CE
natively captures only **0.05** (health services) to **0.16** (pharma) of PCE health.
BLS then (a) splits CE OOP premiums into PCE service categories, (b) **imputes
employer contributions and Medicare/Medicaid benefits at the CU level from CMS NHE and
MEPS-IC**, reaching CE/PCE ratios of ~0.80 (services) / 0.68 (pharma), then (c) scales
proportionally to PCE category totals (2019 PCE healthcare = $2,450,839M). So the
numerator is mostly *allocated administrative totals*, not respondent-reported
spending — the same kind of imputation `hs` requires by definition (no household
"reports" its Medicaid-financed consumption), done by BLS with microdata we cannot
access.

Observed gradient (2019 preliminary, health-care **services** share of each
expenditure-quintile's PCE; pharma sits in nondurables and adds a few pp):

| Eq-PCE quintile | Q1 | Q2 | Q3 | Q4 | Q5 |
| --- | --- | --- | --- | --- | --- |
| Health-care services share | 23.5% | 23.7% | 20.6% | 17.6% | 12.4% |

Declining-in-rank gradient, right level ballpark vs the model's income-ranked 2019
anchors (Q1 32.2%, Q2 27.7%, Q3 16.5%) — exact levels are NOT comparable across the
two ranking bases, which is precisely the caveat below.

**The weak axis, named plainly:**

1. **Ranking basis.** Quantiles of equivalized *expenditure* per consumer unit ≠ A&S
   income-ranked tax units. Reranking is material: in the companion joint
   distribution, only ~50% of households sit in the same decile of income and
   consumption, and ~25% are more than one quintile apart (Gindelsky & Martin, BEA ACM
   2024). Expenditure-Q1 over-samples retirees with low income but high (health-heavy)
   consumption — its health share is biased *up* relative to income-Q1.
2. **Population/unit.** CUs (civilian non-institutional) vs A&S tax units; equivalized
   vs not.
3. **Prototype status.** Research series, methodology still being revised (Dec 2022
   allocation update; Dec 2024 distributional price-index extension); no commitment to
   continuation; published as research, not a principal federal statistic.
4. **Numerator is imputation-heavy** (above) — high-quality, but model-based, and the
   within-decile allocation of Medicare/Medicaid rests on insurance status and
   demographics, not claims.

Per the two-axis rule the tier follows the weaker axis: **Tier-B at best, and only in
the SHAPE role** (annual within-window time-path of each group's health share), with
LEVELS still set by income-ranked anchors — exactly how ADR-0018 used CBO
(premium-basis shape) against MEPS (expenditure-basis levels). Adopting its *levels*
would swap an estimated-but-correctly-ranked anchor for an observed-but-wrongly-ranked
one; that trade is rejected.

## 4. Two-axis gate verdict

**Q: Does any source give full quintile × annual coverage of the target concept at
credible quality?**

**A: Yes, one — conditionally.** The distributional PCE prototype is the only
candidate with no missing piece of the *concept* (all-payer numerator, consumption
denominator) and no missing piece of the *panel* (all quantiles × 2000–2023). Its
failure mode is a definitional rotation (expenditure-ranked CUs), which is bridgeable
as a shape input and honestly nameable as such. Every alternative fails coverage
outright: CEX covers ~20% of the numerator concept; MEPS has no denominator; CBO has
no OOP and an income denominator; the income-ranked joint product publishes no health
detail.

Consequences:

- `hs[g,t]` can move from "3 estimated anchors + spline" (pure prior between anchors)
  to "anchored levels + observed annual shape" — directly answering U2's
  spline-fits-itself charge on the 2000–2019 headline window.
- The 1988 legacy window gains nothing (prototype starts 2000); 1988 anchors stay
  Tier-C/B legacy.
- This is a **methodology change → new ADR** (number = highest on disk + 1 at build
  time), with `test_payer_mix.py`-style verified values for the new loader.

## 5. Recommended build recipe (input to the Session 4-B build session)

1. **Manual download — DONE (2026-06-12).** `distributional-pce-2000-2023.xlsx`
   (March 2025 version, NIPA vintage 2024-09-26) downloaded by the user from
   https://www.bls.gov/cex/pce-ce-distributions.htm and placed in `data/raw/`
   (gitignored; BLS bot-blocks scripted access — re-download is manual). Contents
   verified: `table1data` = NIPA 2.3.5 categories (lines 1–22, 30) × decile of
   equivalized PCE × year 2000–2023; decile columns are shares of the category's
   national total (rows sum to 1); `Total` column is national $B and matches NIPA
   (PCE 2000 = 6,767; health-care services 2019 = 2,472). Also: Table 2 inequality
   metrics, Table 3 decile PCE price indexes (2017=100).
2. **Health category = line 16 "Health care" (SERVICES ONLY) — drugs are NOT
   separable.** Verified against the file: pharmaceuticals sit inside line 12
   "Other nondurable goods" with no health split at the published 2.3.5 level. The
   usable object is therefore the health-*services* share; document the drug
   exclusion (~12% of PCE health) as a named coverage limit of the shape input —
   do not approximate a drug allocation from non-health-specific nondurables.
3. **Decile→group mapping.** Map expenditure deciles to Q1/Q2/Q3/B50 the way the
   model's income groups are built (Q1 = deciles 1–2, etc.), with the ranking-basis
   caveat stated at every use. Do NOT relabel expenditure quantiles as income
   quantiles.
4. **Shape/level split (ADR-0018 pattern).** For each group: take the prototype's
   annual health-share path 2000–2019, apply a piecewise-linear (or proportional)
   offset so levels pass exactly through the existing income-ranked 2000 and 2019
   anchors. Headline wedge at the anchors is then unchanged by construction; what
   changes is the *between*-anchor path (U2's spline) and the honesty of its
   provenance.
5. **Two open anchor questions the build should also take up** (flagged, not
   resolved here): the Tier-C `hs[g,2000]` level anchor — the weakest input now
   sitting at the base year — may be upgradeable by cross-walking the prototype's
   2000 levels against CBO-2000-based hand-derivation (the method already used for
   the 2019 Q3 anchor); and B50 aggregation weights should be rebuilt from the
   decile detail rather than inherited.

   **Post-download finding (2026-06-12) that sharpens the Q3 question:** the
   observed expenditure-ranked health-services shares 2000→2019 are Q1 (D1–2)
   16.8→24.4% (+7.6pp), Q2 (D3–4) 19.3→24.2% (+4.9pp), Q3 (D5–6) 17.3→20.6%
   (+3.3pp), B50 (D1–5) 18.2→23.6% (+5.4pp); the Q1 path jumps 19.7→22.1% across
   2014–15, consistent with the ACA Medicaid expansion. Q1/Q2/B50 *trends*
   corroborate the current income-ranked anchors (+6.7/+5.2/+6.5pp). **Q3
   conflicts in sign:** the model's anchors have Q3 *falling* 18.0→16.5% while
   the observed share *rises* +3.3pp. Ranking basis explains level differences
   but a sign-opposite trend puts the Tier-B `hs[Q3,2019]=16.5%` hand-derived
   anchor (and/or the Tier-C 2000 midpoint) in question. The build session must
   resolve this before applying the shape — a shape forced through sign-opposite
   anchors would manufacture exactly the kind of artifact U2 complains about.
6. **Sensitivity to retain:** spline vs linear vs prototype-shape comparison (the U2
   robustness table), and a no-offset (raw prototype levels) line shown as a
   diagnostic only.

## 6. Sources (verified this session)

- BLS, *Distribution of Personal Consumption Expenditures* (prototype, 2000–2023):
  https://www.bls.gov/cex/pce-ce-distributions.htm (landing; data xlsx linked there —
  manual download, bot-blocked)
- BLS, *Distribution of U.S. PCE Using CE Data: Methods and Supplementary Results*:
  https://www.bls.gov/cex/pce-ce-distribution-methods.htm
- Garner, T. et al., *A Distributional Approach to U.S. PCE — A Prototype Based on CE
  Survey Data*, BLS Working Paper ec220120:
  https://www.bls.gov/osmr/research-papers/2022/pdf/ec220120.pdf
- Garner, T., *BLS Distributional Statistics*, FESAC presentation 2022-06-10
  (CE/PCE health ratios; 2019 health-share-by-quintile chart; NHE/MEPS-IC imputation):
  https://apps.bea.gov/fesac/meetings/2022-06-10/Garner.pdf
- Gindelsky, M. & Martin, R., *What Money Can Buy: A Joint Distribution of Personal
  Income and PCE*, BEA Advisory Committee, 2024-05-10 (joint DPI×PCE 2004–2022;
  PCE-health component diagram; income-vs-consumption reranking):
  https://www.bea.gov/sites/default/files/2024-05/Gindelsky_ACM.pdf
- BEA, *Distribution of Personal Income* (joint DPI–PCE–saving product, 2004–2022):
  https://www.bea.gov/data/special-topics/distribution-of-personal-income
- BLS, *Consumer Expenditures 2019* report (CE health shares by income quintile,
  Jul 2017–Jun 2018: 9.3/10.0/8.9/8.6/6.6%):
  https://www.bls.gov/opub/reports/consumer-expenditures/2019/home.htm
- BLS, CE standard tables by income quintile (Table 1101 lineage, annual; e.g. 2000:
  https://www.bls.gov/cex/2000/Standard/quintile.pdf; 2019:
  https://www.bls.gov/cex/tables/calendar-year/aggregate-group-share/cu-income-quintiles-before-taxes-2019.pdf)
- AHRQ, MEPS-HC summary tables (use/expenditures by poverty status, 1996–):
  https://meps.ahrq.gov/mepstrends/home/index.html
- CBO annual distribution files already in repo:
  `data/raw/cbo_59509_comp_ibtt_1979_2020.csv` and siblings (ADR-0018).
- BLS, *Distributional PCE Price Indexes: Initial Results* (related product,
  2000–2022): https://www.bls.gov/cex/inflation_note.htm
