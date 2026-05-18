# Health-econ methodologist critique of the A&S deflator wedge paper

## Objection 1: KFF EHBS family premiums are not a price series, and α-blending toward BEA does not convert them into one

**Severity:** High
**Library entries cited:** 5, 7

**The argument:**
The critique paper uses the KFF EHBS family premium index (cumulative ×7.3 over 1988→2019) as its commercial-price proxy. A premium is not a price. A premium is the *expenditure-per-enrollee* that a risk pool must collect to remain solvent, and it decomposes — at minimum — into unit price × utilization × risk-pool composition × administrative load × insurer margin × benefit generosity. Each of these has moved materially over 1988→2019. Mental-health parity (2008), the ACA essential health benefits (2014), and the secular rise in specialty drug coverage all expanded the benefit denominator that premiums are paying for; the privately-insured population has aged within the working-age window; deductibles have risen sharply (changing the actuarial value being priced); and administrative load shifted with the MLR rules. None of these are "price" in the index-number sense. Treating ×7.3 as a price growth factor smuggles in roughly three decades of compounding benefit-design, risk-pool, and utilization change.

Cooper, Craig, Gaynor and Van Reenen (Entry 7) is the most direct evidence that even *within* the commercial sector, the object the critique paper is calling a "price" is not a price-in-the-economist's-sense. They show hospital prices for the privately insured vary 3× across HRRs for reasons unrelated to cost, and that roughly half of geographic spending variation is price and half is quantity. If half of cross-sectional commercial spending variation is *quantity*, then time-series commercial expenditure growth must also be substantially quantity, and the ×7.3 premium factor is a price-utilization composite, not a price series. Boskin (Entry 5) reinforces this from the measurement-theory side: a price index must hold the consumption basket and the quality of services fixed. KFF EHBS does neither.

The α blend toward BEA PCE Healthcare does not rescue this. α ∈ [0,1] is a linear combination of a non-price series (KFF) and a price-ish series (BEA). Linear combinations of non-prices and prices are still not prices. They are weighted-average composites whose units are unclear. The critique paper has effectively published a deflator whose units it cannot defend.

**What it would take to address:**
Decompose KFF EHBS premium growth into a price component before using it. The minimal exercise is: take HCCI's Health Care Cost and Utilization Reports (annual 2012 onward, with retrospective HCCUR series back to 2008) and pull the commercial price-vs-utilization decomposition for the ESI population. For pre-2008, use the BEA-MEPS reconciliation work in *Survey of Current Business* (Dunn, Liebman, Shapiro 2012 onward) and the Aizcorbe-Liebman 2015 commercial-price decomposition. Strip out the utilization-and-risk-pool component of premium growth and use only the residual unit-price growth as the "commercial price" input. The cumulative factor will be substantially below ×7.3 — plausibly ×4–5 over 1988→2019.

**If unaddressed, what's at risk:**
The entire commercial-side leg of the wedge. The B50 result is driven by the Q3/ESI population deflating at the commercial rate; if "commercial price" is in fact "commercial price × commercial-utilization × benefit-generosity × risk-pool drift," then the Q3 deflator overstates Q3 price growth, which *narrows* the wedge. The headline pp-wedge for Q3 (currently +3.8 pp) is the most exposed; the pop-weighted B50 wedge of +5.3 pp inherits the same problem proportional to ESI share.

## Objection 2: CPI Medical Care is the Boskin-canonical example of an unreformed CPI component, and using it raw for the out-of-pocket basket inherits the full Boskin bias

**Severity:** High
**Library entries cited:** 5

**The argument:**
The critique paper uses BLS CPI Medical Care (cumulative ×3.60 over 1988→2019) as the proxy for out-of-pocket price growth. The Boskin Commission (Entry 5) named medical care as one of the *most* overstated CPI components — substitution bias, outlet bias, and especially quality-change bias all compound there, and the 1996 commission report explicitly flagged that BLS's medical-care measurement had not kept up with the shift from input-cost pricing to outcome-based pricing. BLS's post-1996 reforms (PPI-based pricing, hospital service price index improvements, more frequent rebasing) did partially address this, but the Boskin literature and subsequent BEA-BLS reconciliation work (Berndt et al. 2000; *SCB* Bradley et al.) document that an unreformed-CPI-Medical series still overstates true cost-of-living growth by something on the order of 1–2 pp/yr, and the residual after reforms is still 0.5–1 pp/yr.

Cumulating a 1 pp/yr overstatement over 31 years is a factor of ~1.36; cumulating 1.5 pp/yr is ~1.58. The critique paper's CPI Medical factor of ×3.60 is therefore plausibly ×2.3–2.6 in a Boskin-corrected world — comparable to BEA PCE Healthcare's ×2.68 rather than dwarfing it. If the out-of-pocket leg's "true" cumulative price growth is in the BEA neighborhood, then the OOP slice of the basket does not contribute much wedge at all, because the difference between the OOP deflator and the BEA deflator (the Q1-relevant deflator) collapses.

This is not a side issue. The wedge framework's whole story is *gaps between price series*. If one of the three series is known to be 30–40% too high in cumulative terms by 2019 for documented measurement reasons, then a meaningful share of the wedge the paper attributes to payer mix is in fact CPI bias bleeding through.

**What it would take to address:**
Substitute a Boskin-corrected CPI Medical or, better, use the BEA PCE Healthcare deflator for the OOP component too and report the wedge under that substitution. Better still: pull the Aizcorbe-Liebman-Pack (2015) actual-mix medical CPI alternative or the BEA disease-based experimental price index for medical care and run the wedge with that as the OOP proxy. The reference point in the literature is the Berndt-Cutler-Frank-Griliches-Newhouse-Triplett survey in the Handbook of Medical Economics (2000) and BEA's *Survey of Current Business* Sept 2015 / Dec 2017 disease-based articles. A defensible critique would run the wedge under each of {raw CPI Medical, Boskin-corrected CPI Medical, BEA PCE Healthcare, BEA disease-based} for the OOP component, and show the wedge survives.

**If unaddressed, what's at risk:**
The Q1 result. Q1's basket has the heaviest OOP share among the income groups (Medicaid covers a lot, but copays/dental/uncovered services still flow through CPI Medical for the part the basket attributes to OOP). The Q1 wedge of +7.4 pp (1988→2019) is partly mechanical OOP-CPI overstatement. Replacing CPI Medical with a Boskin-corrected or actual-mix series could reduce the Q1 wedge materially — perhaps to +4–5 pp — without touching the payer-mix story at all.

## Objection 3: The hedonic / disease-based literature places the right healthcare deflator *below* the lowest of the three series used, so α blends toward a floor that is itself too high

**Severity:** High
**Library entries cited:** 4, 6

**The argument:**
Cutler, McClellan, Newhouse, and Remler (Entry 4) is the canonical demonstration that a *price* index and a *cost-of-living* index for medical care are not the same object. Their SPI for heart-attack treatment grew at roughly the standard medical-CPI rate over 1983–1994; their COL index — which prices out the bundle of *outcomes* (mortality reduction, recovered quality-adjusted life-years) the treatment delivered — grew roughly 3 pp/yr slower. The gap is not small. Over 1988→2019 a 3 pp/yr wedge cumulates to a factor of ~2.5×. Aizcorbe and Nestoriak (Entry 6) extend this to a population-wide BEA experimental disease-based price index and report it grows 0.5–1.0 pp/yr slower than standard BEA PCE Healthcare — i.e. roughly ×2.2–2.4 cumulative over 1988→2019 instead of BEA's ×2.68. BEA's own subsequent *Survey of Current Business* updates (Dunn-Rittmueller-Whitmire 2015; Dunn et al. 2018) have refined this and the gap has held.

The critique paper's framework uses BEA PCE Healthcare as the *low* end of its three series and blends KFF toward it via α. That treats BEA as a floor. The literature says BEA is not a floor — the disease-based index is the floor, and it is materially below BEA. If the proper administered-price proxy is the BEA disease-based index (or a heart-attack-style COL-style hedonic), then *every* group's deflator under the wedge framework is too high, but the high-administered-share groups (Q1, Medicaid-dominant) get the biggest correction. This *widens* the Q1-vs-Q3 cross-sectional wedge, not narrows it — but it also *reduces* every group's deflator in absolute terms, which means the level-of-real-income story changes, and the relationship between this paper's headline and the A&S headline is no longer a clean "5–8 pp more growth at the bottom."

This is the most consequential measurement objection because it is the one the published health-economics literature has actually settled on as the right answer. It is not merely a methodological possibility; BEA already publishes the alternative.

**What it would take to address:**
Add BEA's disease-based experimental medical-care price index (or the most recent published vintage from *SCB* — the relevant cite chain runs Aizcorbe-Nestoriak 2011 → Dunn-Rittmueller-Whitmire *SCB* Feb 2015 → Dunn-Liebman-Shapiro *SCB* updates through 2019) as a fourth basket input. Run the wedge with the administered-price proxy set to the disease-based index rather than to PCE Healthcare. Cite the gap explicitly. For the deepest version of the fix, also report a Cutler-style heart-attack-COL benchmark for a concrete service line as a sanity check on the cumulative magnitudes.

**If unaddressed, what's at risk:**
The framing that "BEA is the conservative deflator and we're being generous to A&S by using it." That framing collapses. A health-econ referee will read it as "the authors picked their administered-price proxy at the *high* end of the credible range and got a smaller wedge than they could have." This cuts both ways — it strengthens the directional finding (the wedge is real) but it also tells the reader that the paper has not done the measurement work seriously and has used round-number, well-known-to-be-flawed series rather than the experimental BEA series that exist precisely for this purpose.

## Objection 4: The three series are not measuring the same object on different parts of the distribution; they are measuring different objects, and the framework over-attributes the gap to payer mix

**Severity:** High
**Library entries cited:** 4, 5, 6, 7

**The argument:**
The wedge framework assumes a counterfactual in which, if Q1 paid Q3's payer mix, Q1 would face Q3's price growth. The three input series do not support that counterfactual cleanly. BEA PCE Healthcare is a *national accounts* deflator built from a mix of producer-price-style inputs and reflects the price faced by *all* payers in the BEA expenditure denominator, including a non-trivial commercial share. BLS CPI Medical is a *household out-of-pocket* index — it prices only the share of medical bills households pay directly. KFF EHBS is a *premium survey* of the ESI population at firms ≥3 employees, with sample selection issues (small-firm participation, plan-design changes, etc.).

The cumulative-growth gaps between BEA (×2.68), CPI Medical (×3.60), and KFF (×7.3) therefore decompose into at least three components: (a) genuine payer-side price-growth differences (Medicaid fee schedules vs Medicare PFS/PPS vs commercial negotiated rates); (b) measurement-philosophy differences (national accounts vs household OOP vs premium survey); (c) what each series *includes* beyond price (utilization, benefit design, sample selection, administrative load). The wedge framework attributes 100% of the gap to (a). The literature in Entries 4, 5, 6, 7 collectively shows that (b) and (c) are not small — each is plausibly 1–3 pp/yr of cumulative growth-rate difference for the affected series.

A defensible critique would harmonize the three series to a common measurement object before computing wedges. For example: convert KFF premiums into a price series via HCCI decomposition (Objection 1); apply a Boskin/actual-mix correction to CPI Medical (Objection 2); use the BEA disease-based index rather than PCE Healthcare for the administered-price proxy (Objection 3). The wedge computed under those harmonized series is the wedge that is interpretable as a payer-mix effect. The wedge computed under the raw series is the wedge plus measurement-philosophy noise.

This is the meta-objection that subsumes 1, 2, and 3. The reason it deserves its own slot is that even if the authors only fix one of those layers, this objection survives until *all* three are harmonized. A health-econ referee will note that a "5–8 pp wedge" reported under unharmonized series is not the same number as a payer-mix wedge.

**What it would take to address:**
Document, ideally in an appendix, the measurement-object decomposition for each of the three series. Show what fraction of each cumulative growth factor is attributable to each component (utilization, benefit-design, sample selection, measurement philosophy, residual price). Then re-run the wedge under harmonized series and report the harmonized number alongside the raw number. The harmonization step is what converts the paper from "we found a number" to "we have decomposed a number into the part that means what we claim it means."

**If unaddressed, what's at risk:**
The interpretability of the headline. The headline currently reads as "5.3 pp of B50 real growth dissolves once payer mix is accounted for." Under this objection, an accurate headline would read "5.3 pp dissolves under our chosen series, of which an unknown share is payer mix and an unknown share is measurement-philosophy gap between three series that were not designed to be combined." That is a much weaker claim.

## Objection 5: BEA PCE Healthcare is the wrong proxy for administered prices; Medicare PFS/PPS and Medicaid FFS schedules are publicly available

**Severity:** Medium
**Library entries cited:** 4, 6

**The argument:**
The critique paper uses BEA PCE Healthcare as its proxy for Medicare/Medicaid administered-price growth. BEA PCE Healthcare is not an administered-price index. It is a national accounts deflator that blends administered and commercial prices on the expenditure side; commercial share of national health expenditure has run roughly 30–35% throughout the period (NHE accounts), so by construction BEA PCE Healthcare is a weighted average that *includes* commercial price growth. Using it as the administered proxy biases the administered price growth *up*, which mechanically *narrows* the wedge between the Q1 (Medicaid-heavy) deflator and the Q3 (ESI-heavy) deflator.

The right administered-price proxies are public and well-documented. For Medicare, the CMS Office of the Actuary publishes the Medicare Economic Index annually and the Medicare PFS conversion factor history is in the annual PFS final rule. The Medicare PPS updates are in the IPPS and OPPS annual rules. For Medicaid, MACPAC publishes annual reports on state Medicaid fee-for-service rates (the "MACPAC Payment Index"), and Zuckerman, Skopec, and Epstein at Urban Institute have published Medicaid-to-Medicare physician fee ratios at multiple points (2014, 2017, 2019, 2021) that give the time-series. A composite Medicare-PFS + Medicare-PPS + Medicaid-FFS administered price index over 1988→2019 grows materially slower than BEA PCE Healthcare — probably ×1.9–2.2 cumulatively rather than ×2.68. That widens the wedge in the direction of the paper's thesis but lowers the absolute level of every group's deflator.

Cutler et al. (Entry 4) and Aizcorbe-Nestoriak (Entry 6) reinforce the methodological point: administered prices have grown slower than commercial prices, and the way to demonstrate that quantitatively is to use the actual administered fee schedules, not a national accounts deflator that has commercial pricing baked in.

**What it would take to address:**
Build an administered-price composite from: (a) MEI for the physician-services component, (b) IPPS market basket for inpatient hospital, (c) OPPS conversion factor for outpatient hospital, (d) the Zuckerman et al. Medicaid-to-Medicare physician fee ratio applied to the Medicare PFS series for the Medicaid component, weighted by NHE service-mix. The CMS NHE Table 21 and 22 series the project already has identified (per the Session A note in CLAUDE.md) provide the spending weights. This is a 1–2 day data assembly; everything is on CMS, MACPAC, or Urban's site as a published table.

**If unaddressed, what's at risk:**
The administered-vs-commercial gap looks smaller than it is. A health-econ referee will point out that the paper picked the *highest* defensible administered-price proxy and got a wedge that survives anyway — they will read this as evidence of robustness in one direction, but also as evidence that the authors did not do the obvious data work and so the magnitude is not pinned down. Q1 is most affected: a slower administered-price proxy reduces the Q1 deflator and widens the Q1 wedge, possibly substantially.

## Objection 6: α = 0.5 has no measurement justification and HCCI publishes the right calibration target

**Severity:** Medium
**Library entries cited:** 7

**The argument:**
ANCHOR_AUDIT.md (per the prompt) flags α = 0.5 as a "round-number default, not a directly calibrated value." That admission is correct but the resolution offered — sensitivity over α ∈ {0, 0.3, 0.5, 0.7, 1.0} — is not the right resolution. Sensitivity bounds the answer; it does not justify a central estimate. The central estimate matters because the headline is a point claim ("5.3 pp B50 wedge"), not a range.

There is a standard calibration target in the health-economics literature. HCCI (Health Care Cost Institute) publishes annual Health Care Cost and Utilization Reports decomposing commercial spending growth into price-growth and utilization-growth components. They also publish, in some vintages, a direct commercial-vs-Medicare price-growth differential. The 2019 and 2020 HCCUR have explicit price-index series for the commercial ESI population, and HCCI's earlier work (Herrera et al. 2013, the HCCI 2010 baseline report) extends the framework back further. Cooper, Craig, Gaynor, Van Reenen (Entry 7) use the HCCI HCCUR data themselves as the basis for their cross-sectional commercial-price analysis. The structural interpretation of α in the wedge framework is: α is the fraction of commercial-premium growth that is *not* genuine commercial-price growth above administered-price growth. HCCI publishes the data to back this out empirically: α_empirical = 1 − (commercial-price-growth-above-Medicare-price-growth from HCCI) / (KFF-premium-growth-above-BEA-PCE-Healthcare from this paper). A few hours of HCCI data work gives a directly calibrated α.

The result of that calibration is probably *not* 0.5. Cooper-Craig-Gaynor-Van Reenen and the HCCI evidence both suggest that commercial price growth is a meaningful but not majority share of commercial-premium growth above the administered rate — the rest is utilization, benefit-design, and risk-pool. A defensible α is likely in the 0.6–0.8 range, which would *narrow* the wedge from current values.

**What it would take to address:**
One afternoon with HCCI's published HCCUR series (2010, 2012, 2014, 2017, 2019, 2020 vintages cover most of the post-2008 window) plus the Herrera et al. (2013) decomposition for pre-2010 commercial price data. Compute α_empirical year-by-year and report a time-varying α as the baseline; keep the α ∈ {0, 0.3, 0.5, 0.7, 1.0} sweep as sensitivity around a calibrated central case.

**If unaddressed, what's at risk:**
Every reviewer will press on α because the audit document itself flags it. Leaving α = 0.5 unjustified is leaving the single most attackable parameter undefended, when the calibration target is sitting on HCCI's website. The headline magnitudes shift by perhaps 0.5–1.5 pp under a calibrated α, which is large relative to the headline of 5.3 pp.

## Summary

The most exposed series is **KFF EHBS premiums**: it is not a price series in the index-number sense and the α blend toward BEA does not convert it into one (Objection 1). A close second is **CPI Medical Care**, which the Boskin literature has documented for thirty years as the canonical example of an unfixed-quality-adjustment CPI component (Objection 2). The framework's structural choice to treat BEA PCE Healthcare as the "floor" deflator is also wrong — the disease-based BEA experimental index and the Cutler-style hedonic literature both place the right deflator materially below BEA (Objection 3). If the authors fix only one measurement layer, it should be **the KFF-to-price decomposition** via HCCI: that fix simultaneously addresses the commercial-side leg of the wedge, gives them an empirical α to replace the round-number 0.5 (Objection 6), and is one afternoon of work using published HCCUR series. Without that fix, a health-econ referee will conclude that the wedge is a composite of payer-mix differences, utilization differences, benefit-design differences, and measurement-philosophy differences across three series that were not designed to be combined, and the paper cannot defend which component of the headline number is which.
