# Administered-price index: coverage map + feasibility verdict (Session 3)

Date: 2026-06-12
Type: data-exploration deliverable (NEXT_SESSIONS.md Session 3). **Not an ADR, not an
index, not a tier assignment.** The question answered here: can a *genuinely
comprehensive* administered-price path (Medicare + Medicaid, annual, 2000–2019) be
built from primary series, scored honestly on the two-axis (coverage × quality) gate?

**Verdict: FAIL — informative.** A near-comprehensive index exists for the *Medicare*
slice. No national annual price series exists for ~86% of the *Medicaid* slice.
Roughly **44% of combined administered spend is genuinely unobtainable as a price
series**, so per the NEXT_SESSIONS.md fallback rule the model uses ADR-0017 (BEA
all-payer discounted by δ), to be published — not silently — in a follow-on session.
Details and one material upgrade to the fallback are in §5.

---

## 1. Target concept and denominator

The admin leg prices the Medicare + Medicaid share of each group's healthcare basket.
Denominator: NHE personal health care (PHC) spending by source of funds × type of
service, CMS NHE Historical (NHE2024.csv, "National Health Expenditures by Type of
Service and Source of Funds, CY 1960–2024",
https://www.cms.gov/files/zip/national-health-expenditures-type-service-source-funds-cy-1960-2024.zip).

Combined Medicare + Medicaid PHC ($M): 2000 = 403,260 (Medicare 53.6% / Medicaid
46.4%); 2019 = 1,301,897 (Medicare 57.5% / Medicaid 42.5%).

### Medicare PHC by setting (NHE2024.csv)

| Setting | 2000 $M | 2000 % | 2019 $M | 2019 % |
| --- | --- | --- | --- | --- |
| Hospital care | 123,032 | 56.9 | 337,181 | 45.0 |
| Physician & clinical | 59,549 | 27.5 | 180,861 | 24.1 |
| Retail prescription drugs | 1,564 | 0.7 | 104,586 | 14.0 |
| Home health | 8,650 | 4.0 | 43,315 | 5.8 |
| Nursing care facilities | 10,910 | 5.0 | 38,059 | 5.1 |
| Other professional | 5,127 | 2.4 | 26,323 | 3.5 |
| Durable medical equipment | 4,199 | 1.9 | 9,649 | 1.3 |
| Other health/residential/personal | 1,783 | 0.8 | 4,821 | 0.6 |
| Dental + other non-durables | 1,519 | 0.7 | 4,349 | 0.6 |
| **Total Medicare PHC** | **216,333** | 100 | **749,144** | 100 |

### Medicaid PHC by setting (NHE2024.csv)

| Setting | 2000 $M | 2000 % | 2019 $M | 2019 % |
| --- | --- | --- | --- | --- |
| Hospital care | 71,091 | 38.0 | 201,374 | 36.4 |
| Other health/residential/personal (HCBS etc.) | 32,703 | 17.5 | 129,030 | 23.3 |
| Physician & clinical | 19,181 | 10.3 | 78,650 | 14.2 |
| Nursing care facilities | 31,883 | 17.1 | 56,614 | 10.2 |
| Retail prescription drugs | 19,748 | 10.6 | 32,275 | 5.8 |
| Home health | 6,457 | 3.5 | 27,080 | 4.9 |
| Dental | 2,436 | 1.3 | 9,885 | 1.8 |
| Other professional | 1,593 | 0.9 | 9,019 | 1.6 |
| Durable medical equipment | 1,835 | 1.0 | 8,824 | 1.6 |
| **Total Medicaid PHC** | **186,927** | 100 | **552,753** | 100 |

(Rows may not sum exactly; NHE note: "numbers may not add to totals due to rounding.")

---

## 2. Medicare coverage map

Primary find: CMS OACT publishes **"Actual Regulation Market Basket Updates"** — the
final-rule payment update per setting per year — at
https://www.cms.gov/data-research/statistics-trends-and-reports/medicare-program-rates-statistics/market-basket-data
(file `actual-regulation-market-basket-updates.zip`, verified downloaded 2026-06-12).
Quarterly market-basket *index levels* are public only from 2010Q1 (summary/detailed
zips, same page), but the annual actual updates span the window:

| Setting | Series | Years available | Covers (2019 % of Medicare PHC) | Quality notes |
| --- | --- | --- | --- | --- |
| Inpatient hospital | IPPS actual update (MB, MB−productivity post-ACA) | FY2000→ | hospital 45.0% (with OPPS) | Final-rule values; input-cost MB basis pre-2012 |
| Outpatient hospital | OPPS update (hospital MB) | CY2001→ | (in hospital above) | OPPS began Aug 2000 |
| Physician | **PFS conversion factor** (actual administered price) | CY2000→ | phys & clinical 24.1% | Tier-A-quality public record (AMA "History of Medicare Conversion Factor Under the SGR"; CMS SGR/CF files). CF near-flat 2002–2019: −5.4% (2002), then 0–1.6%/yr patches, MACRA +0.5%/yr 2016–19. **MEI is the input-cost index, NOT the price** — using MEI would overstate administered physician price growth materially |
| SNF | SNF PPS actual update | FY2000→ | nursing 5.1% | Forecast-error adjustments documented per year |
| Home health | HHA PPS actual update | FY2002→ (PPS eff. Oct 2000) | home health 5.8% | CY basis from 2005 |
| Hospice | Hospital MB (statutory) | FY2000→ | (inside HH/nursing NHE lines) | — |
| IRF / LTCH / IPF | PPS actual updates | FY2003 / FY2003 / RY2007→ | (inside hospital line) | IPF pre-2007 gap |
| ESRD | Composite rate (statutory) → bundled PPS update | CY2012→ bundled; composite-rate era statutory/legislated | (inside phys/clinical + hospital) | Pre-2011 updates legislated, documented in rules |
| Part B drugs | ASP+6 pricing files | 2005→ (AWP-based before) | (inside phys & clinical) | Market-derived, not an update factor |
| DME | Fee-schedule updates (CPI-U-linked, statutory freezes), competitive bidding 2011→ | 2000→ | DME 1.3% | Statutory record, documented |
| **Part D drugs** | **none — not administered** | 2006→ | **Rx 14.0%** | Prices negotiated by private PDPs; this is a *concept* exclusion, not a data hole |
| Dental/non-durables | none | — | 0.6% | negligible |

**Medicare Advantage complication.** ~1/3 of Medicare by 2019 flows through MA, where
CMS sets benchmarks but plans negotiate provider prices. The literature shows MA
provider prices ≈ traditional-Medicare FFS prices: physician ratio ~0.97–1.01 (Trish
et al. 2017, *AJMC*/JAMA-IM line of work; Pelech 2020, *MCRR* — MA prices "close to
Medicare fee-for-service prices," well below commercial). FFS update factors are
therefore a defensible proxy for the MA slice, with citation.

**Quality caveats common to all settings (named, per the two-axis principle):**
1. An *update factor* tracks the administered price of a payment unit; realized
   price-per-service can drift via case-mix/coding (DRG creep), budget-neutrality
   and site-of-service shifts. Direction: realized Medicare price growth ≥ update
   factor.
2. Pre-2012 IPPS/SNF/HHA updates are input-cost market baskets passed through, not
   transaction prices (MedPAC, "The construct of Medicare price indexes," Mar 2002
   report App. A).
3. FY/CY mixing across settings (±1–2 quarters).

**Medicare verdict:** ~85% of 2019 Medicare PHC (and ~99% of 2000, before Part D
existed) maps to a credible primary administered-price series, annual, 2000–2019.
Coverage axis: strong. Quality axis: good with named caveats. The "Medicare
market-basket composite" lead from NEXT_SESSIONS.md is **confirmed feasible**.

---

## 3. Medicaid coverage map

| Component | 2019 % of Medicaid PHC | Best available series | Verdict |
| --- | --- | --- | --- |
| Hospital | 36.4 | MACPAC, *Medicaid Hospital Payment: A Comparison across States and to Medicare* (2017) — cross-sectional payment-index study | **No time series.** DSH/UPL/supplemental payments make a "price" ill-defined even cross-sectionally |
| Other health/residential/personal (HCBS, personal care) | 23.3 | none | **Nothing national exists.** State-set rates, 50 fee schedules |
| Physician & clinical | 14.2 | Urban Institute Medicaid-to-Medicare fee index (Zuckerman et al.; KFF State Health Facts) | Snapshot survey years only — 1993, 1998, 2003, 2008, 2012, 2014, 2016, 2019 (ratio ~0.69–0.75); physician fees only; a *level ratio*, not an annual price index |
| Nursing facility | 10.2 | ASPE *Assessing Medicaid Payment Rates and Costs of Caring* — rates collected 2017–2019 only | No 2000–2019 series |
| Rx | 5.8 | State MAC/FUL rules; no national index | Rebates make net price unobservable |
| Home health / dental / other prof / DME | 9.9 | none national | — |

**Managed-care complication, which is structural not incidental:** by 2018–2019,
~69% of Medicaid enrollees were in comprehensive risk-based MCOs (KFF, "10 Things to
Know About Medicaid Managed Care"; MACPAC Exhibit 29, July 2019). States pay
capitation; the *provider prices* inside MCOs are not administered fee schedules and
are nationally unobservable for most of the window (T-MSIS-based research begins
~2016). So even a heroic 50-state fee-schedule scrape would price a shrinking
FFS minority of Medicaid over exactly the decades the model needs.

**Medicaid verdict:** ≥85% of Medicaid PHC has **no credible national annual price
series for 2000–2019**, and the one observable component (physician fees, 14.2%) is
observable only as level-ratio snapshots in 8 survey years. Coverage axis: fail.

---

## 4. Two-axis gate verdict

Combining (2019 weights): mappable = Medicare 57.5% × ~85% ≈ 49% of combined
administered spend, plus Medicaid physician snapshots (~6% of combined, at snapshot
frequency only). **~44% of combined administered spend — concentrated in Medicaid
hospital, HCBS, and nursing care, plus Medicare Part D — cannot be priced from
primary series at annual frequency.**

Per the governing principle, a Medicare-only composite would be exactly the failure
mode Session 3 was designed to catch: Tier-A quality on ~half the concept. It must
not be called comprehensive, and it is *distributionally* most wrong where it matters
most — Q1's admin leg is majority-Medicaid, so a Medicare-priced "admin" index would
be weakest for the group whose deflator the critique most needs to get right.

**S3 therefore FAILS the comprehensive-coverage gate, informatively.** Per
NEXT_SESSIONS.md, the model falls back to ADR-0017: admin leg = BEA all-payer
discounted by constant δ — full coverage, weak identification, the opposite failure
mode, with the δ band {0.3, 0.5, 0.8} bracketing the uncertainty honestly. ADR-0017
remains on disk and uncommitted; a follow-on session publishes it as the documented
coverage-complete admin floor.

---

## 5. What this exploration adds to the fallback (input to the ADR-0017 publication session)

1. **δ for the Medicare portion is now computable, not literature-anchored.** The
   actual-updates file + PFS conversion-factor history + NHE Medicare setting weights
   support a primary-series estimate of Medicare administered price growth 2000–2019,
   hence a primary-series δ_Medicare vs BEA PCE-Health. That upgrades the
   *identification* of roughly the Medicare 57.5% of the admin leg from
   literature-anchored to computed-from-primary-series. The Medicaid portion of δ
   stays bracketed (physician snapshots + the qualitative direction that Medicaid
   fees ran at ~0.66–0.75 of Medicare with no sustained catch-up).

   **Recipe notes for the build (mechanics verified this session, data NOT yet in
   `data/raw/` — re-download from the §6 URLs and register in DATA_SOURCES.md):**
   - In `actual-regulation-market-basket-updates.zip` → `Summary Web Table -- Actual
     (YYYYQq).csv`, the administered price change per setting-year is the row
     **"Market Basket Update less Productivity Adjustment"** where present (FY2012→,
     ACA §3401), and the raw **"Market Basket Update"** row before FY2012 (no
     productivity adjustment existed; the MB update *was* the payment update).
     SNF/IPPS forecast-error adjustments are in the table footnotes — apply them
     (they are part of the actual paid update).
   - Physician leg: use the **actual CF updates** (AMA SGR-history PDF Table 10-3 +
     CMS SGR/CF page), NOT the MEI rows. The MEI series in the same zip is the
     input-cost index and runs well above the actual CF path.
   - Settings/years: IPPS+OPPS → hospital; CF → physician & clinical; SNF → nursing;
     HHA → home health (FY02 start: backfill FY01 with the hospital MB per the
     statutory basis of the era, flagged as an estimate per ADR-0011). FY vs CY
     mixing ±1–2 quarters — treat updates as the calendar year they predominantly
     cover and say so.
   - Weights: annual Medicare-by-setting NHE shares (NHE2024.csv rows extracted in
     §1), chain-weighted; exclude Part D Rx from the administered composite and
     flag it (point 3 below).
   - δ_Medicare = annualized log-difference between this composite and BEA
     PCE-Health (FRED DHLCRG3A086NBEA) over 2000→2019.
2. **The flat PFS conversion factor is a hard, citable fact** (−5.4% in 2002; ~0–1.6%
   patches; +0.5%/yr 2016–2019): nominal administered physician prices barely moved
   for two decades while BEA PCE-Health rose. This bounds the admin-vs-all-payer gap
   from below with no modeling at all, and belongs in the writeup regardless of δ.
3. **Part D should be flagged in the ADR:** ~14% of 2019 Medicare spending is not
   administered at all; treating all Medicare spending as "administered" in the payer
   mix slightly overstates the administered share in later years.

## 6. Sources (verified this session)

- CMS Market Basket Data page + 3 zips (actual updates; summary/detailed history):
  https://www.cms.gov/data-research/statistics-trends-and-reports/medicare-program-rates-statistics/market-basket-data
- CMS NHE Historical, NHE by type of service and source of funds, CY 1960–2024:
  https://www.cms.gov/data-research/statistics-trends-and-reports/national-health-expenditure-data/historical
- AMA, *History of the Medicare Conversion Factor Under the SGR*:
  https://www.ama-assn.org/system/files/history-of-medicare-conversion-factor-under-the-sgr.pdf
  (cross-check: CMS SGR/conversion-factor files, https://www.cms.gov/medicare/payment/sustainable-growth-rates-conversion-factors)
- MedPAC, *The construct of Medicare price indexes* (Mar 2002 Report, Appendix A):
  https://www.medpac.gov/wp-content/uploads/import_data/scrape_files/docs/default-source/reports/Mar02_AppA.pdf
- Urban Institute / Zuckerman et al., Medicaid-to-Medicare fee index (incl. *Health
  Affairs* 2025 update); KFF State Health Facts mirror:
  https://www.kff.org/medicaid/state-indicator/medicaid-to-medicare-fee-index/
- MACPAC, *Medicaid Hospital Payment: A Comparison across States and to Medicare* (2017):
  https://www.macpac.gov/publication/medicaid-hospital-payment-a-comparison-across-states-and-to-medicare/
- KFF, *10 Things to Know About Medicaid Managed Care*; MACPAC MACStats managed-care
  enrollment (Exhibit 29, July 2019).
- Trish et al., physician prices in MA vs commercial; Pelech (2020), *Medical Care
  Research and Review*: https://journals.sagepub.com/doi/abs/10.1177/1077558718780604
- ASPE, *Assessing Medicaid Payment Rates and Costs of Caring* (nursing facilities,
  2017–2019): https://aspe.hhs.gov/sites/default/files/documents/b0758ea351e38746025e99878d229bdc/assessing-medicaid-payment-rates-costs.pdf
