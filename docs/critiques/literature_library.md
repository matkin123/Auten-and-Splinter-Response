# Literature library — methodological critiques bearing on the A&S healthcare deflator choice

**Purpose.** Ground the v9 adversarial-review personas (Session E) in real,
published methodology. Each entry summarizes a paper that bears on either
(a) the A&S 2024 income-inequality framework that we critique, (b) the choice
of healthcare deflator, (c) the α blend between commercial and administered
prices, or (d) the distributional welfare interpretation of healthcare
consumption. Entries are organized by the surface they attack, not by author.

**How to use.** Session E will draft three reviewer-persona prompts. Each
persona should be told to argue from specific entries here, by number. The
"What a persona grounded in this paper attacks" section under each entry maps
to the personas. The persona-to-entries mapping is at the end of this file.

**Confidence flag per entry.**
- **A — Read directly.** I (Claude) know the paper from training with high
  specificity. The argument summary, mechanism, and headline findings reflect
  the actual content of the paper.
- **B — Summarized from secondary.** I know the paper exists and its general
  thrust, but specific magnitudes or sub-claims here should be verified
  against the paper before they appear in a reviewer prompt.

Citations have been spot-checked against current bibliographic indices (NBER,
QJE, JPE, Health Affairs, Wiley, AEA) for title, year, journal, volume/issue,
and authorship. Anything cited below exists; the confidence flag refers only
to my fidelity to the paper's content.

---

## Surface 1 — The target framework and its direct rivals

### Entry 1. Auten & Splinter (2024) — the target paper

**Citation.** Gerald Auten and David Splinter, "Income Inequality in the
United States: Using Tax Data to Measure Long-Term Trends," *Journal of
Political Economy* 132(7):2179–2227, July 2024.
DOI: 10.1086/728741.

**What it argues.** Top-income shares estimated from individual tax returns
alone (the Piketty–Saez tradition) are biased by (a) tax-base changes after
TRA-86 that shifted business income onto individual returns, (b) social
changes in marriage and household structure, and (c) missing income sources
(tax-exempt benefits, transfers, undistributed corporate income). Once these
are corrected, after-tax top-1% shares are roughly flat since the 1960s and
bottom-half real after-tax income has grown substantially. The widely-cited
PSZ trend is, on their account, an artifact of methodological choices.

**Mechanism bearing on the wedge.** A&S apply a single PCE-derived deflator
to nominal income across the entire distribution. Their bottom-50% real
growth figure is the headline empirical claim we challenge. If different
parts of the income distribution face different effective healthcare price
inflations — because their healthcare consumption is paid for by different
payers with different price-growth profiles — then the single-deflator
choice mechanically over-states real growth for groups facing the
faster-growing prices (commercial) and under-states it for groups facing
slower-growing prices (administered).

**What a persona grounded in this paper attacks.** A *Chicago skeptic*
persona would defend the single-deflator choice on national-accounting
grounds (consistency with PCE construction, comparability across groups,
avoidance of definitional manipulation) and would argue that any
group-specific deflator scheme is open to the same charge A&S levels at PSZ:
arbitrary methodological choices that drive the headline result.

**Confidence.** A.

---

### Entry 2. Piketty, Saez, Zucman (2018) — the DINA framework A&S rejects

**Citation.** Thomas Piketty, Emmanuel Saez, Gabriel Zucman, "Distributional
National Accounts: Methods and Estimates for the United States," *Quarterly
Journal of Economics* 133(2):553–609, May 2018. DOI: 10.1093/qje/qjx043.

**What it argues.** Sets out the Distributional National Accounts (DINA)
framework: take 100% of national income from the NIPAs, allocate it to
individuals using tax data, survey data, and imputations. Headline result is
that pre-tax B50 real income per adult stagnated near $16,000 from 1980 to
2014 while top-1% incomes roughly doubled. DINA explicitly bundles in
non-cash items including employer-paid health insurance and Medicare/Medicaid
benefits.

**Mechanism bearing on the wedge.** PSZ's choice to impute 100% of national
income — including imputed Medicare/Medicaid premium-equivalents — forces a
position on the deflator question. They deflate everything by a single
aggregate price index. If imputed Medicaid benefits to Q1 are valued at
commercial-equivalent dollars but are administratively priced, the PSZ
bottom-50% trend has the same defect our paper attributes to A&S — though in
the opposite direction (Medicaid imputations *help* the B50 nominal trend
in DINA, then get deflated by a generic price index that does not reflect
how those dollars are priced in the market).

**What a persona grounded in this paper attacks.** A *distributional
referee* persona would point out that any deflator-aware critique of A&S
applies symmetrically to PSZ — that our wedge framework is methodologically
orthogonal to the A&S-vs-PSZ debate and could go either way. They would ask
us to report what our framework does to the PSZ trend, not just the A&S
trend.

**Confidence.** A.

---

### Entry 3. Saez & Zucman (2020) — direct rebuttal to the A&S school

**Citation.** Emmanuel Saez and Gabriel Zucman, "Trends in US Income and
Wealth Inequality: Revising After the Revisionists," NBER Working Paper
27921, October 2020. (Also published in abbreviated form as the 2020 *Journal
of Economic Perspectives* survey article on the rise of inequality.)

**What it argues.** Goes through Smith, Zidar, Zwick (2019, 2020) and the
Auten–Splinter precursor papers point by point. Concedes some methodological
improvements (e.g., better treatment of pass-through income, retirement
account flows). Rejects the core quantitative claim that bottom-half real
growth has been substantial; argues that the revisionists' results depend on
specific imputation choices for missing income, particularly for
undistributed corporate profits, retirement, and healthcare.

**Mechanism bearing on the wedge.** S&Z explicitly highlight healthcare and
retirement imputations as the load-bearing methodological choices that drive
the A&S-style B50 growth result. They argue (Section 4 in the working paper)
that A&S's choice to assign all employer-paid health insurance premium growth
to the worker overstates B50 real consumption growth, because the worker
receives the *insurance contract*, not the *premium dollars*. This is
adjacent to but distinct from the deflator critique: S&Z argue the *nominal*
imputation is too generous; we argue the *deflator* applied to that nominal
imputation is wrong.

**What a persona grounded in this paper attacks.** A *distributional
referee* persona would ask why we accept the A&S nominal income series (per
CLAUDE.md) given that S&Z reject those nominal numbers. The persona would
push us to either also flag the nominal-imputation issue or to defend the
deflator-only scope as a strategic methodological choice.

**Confidence.** A.

---

## Surface 2 — Medical price measurement (the deflators themselves)

### Entry 4. Cutler, McClellan, Newhouse, Remler (1998) — hedonic medical prices

**Citation.** David M. Cutler, Mark McClellan, Joseph P. Newhouse, Dahlia
Remler, "Are Medical Prices Declining? Evidence from Heart Attack
Treatments," *Quarterly Journal of Economics* 113(4):991–1024, November 1998.
DOI: 10.1162/003355398555801.

**What it argues.** Constructs two price indices for heart-attack treatment
1983–1994: a Service Price Index (prices on specific medical services, the
BLS approach) and a Cost-of-Living Index (quality-adjusted cost of treating
the underlying condition). The COL index grows about 3 percentage points per
year slower than the SPI. Combined with technological improvement in
heart-attack outcomes (lower mortality, shorter recovery), the quality-
adjusted real price of treating a heart attack may be *falling*, not rising.

**Mechanism bearing on the wedge.** This is the canonical critique of CPI
Medical and BEA PCE Healthcare. If the right price index for healthcare is a
disease-episode COL index, then all three of our price series (BEA ×2.68,
CPI ×3.60, KFF ×7.3) overstate real price inflation. The wedge between them
might still be informative (the *spread* between commercial and administered
prices), but the level claim — that any healthcare deflator is the right
deflator for real-consumption comparisons — is undercut.

**What a persona grounded in this paper attacks.** A *health-econ
methodologist* persona would argue that the entire deflator framework is
mis-specified for welfare analysis: 1988-era heart-attack survival and
2019-era heart-attack survival are not the same good. Q1 receiving more
expensive but more effective healthcare in 2019 may not be worse off; the
nominal price gap may be a *quality* gap, not a *cost* gap. The persona would
demand we engage with hedonic / disease-based price indices before claiming
that slow-growth-Medicaid-prices means slow-growth-Q1-real-consumption.

**Confidence.** A.

---

### Entry 5. Boskin Commission (1996) — the systematic CPI overstatement finding

**Citation.** Michael Boskin, Ellen R. Dulberger, Robert J. Gordon, Zvi
Griliches, Dale W. Jorgenson, "Toward a More Accurate Measure of the Cost of
Living: Final Report to the Senate Finance Committee from the Advisory
Commission to Study the Consumer Price Index," December 4, 1996.

**What it argues.** The CPI overstates true cost-of-living growth by
approximately 1.1 percentage points per year as of 1996 and roughly 1.3
percentage points per year before that. Sources of overstatement: substitution
bias (consumers shift to lower-priced alternatives), outlet bias (consumers
shift to discount stores), quality-change bias (BLS does not adequately
adjust for product improvements), new-product bias (BLS slow to incorporate
new goods). Medical care is called out as a particularly large source of
quality-adjustment failure — the BLS's input-cost approach for hospital
services did not reflect shortening hospital stays, outpatient substitution,
or treatment-mix changes.

**Mechanism bearing on the wedge.** Reinforces Entry 4: if CPI Medical
overstates true medical-care price inflation by something on the order of
2–3 pp/yr (a defensible reading of the Boskin findings as applied to medical
care specifically, given the Commission's own per-component decomposition),
then CPI Medical ×3.60 for 1988→2019 is far too high. The BEA PCE Healthcare
deflator (×2.68) is closer to a hedonic-adjusted index, but only partially.
Anything that uses KFF premiums (×7.3) as a price series is even more exposed
because premiums include risk-pool changes, utilization, administrative
load, and profit margins — not just prices.

**What a persona grounded in this paper attacks.** A *health-econ
methodologist* persona would argue that our model treats KFF premium growth
as if it were a price series, when in fact it is closer to a per-enrollee
expenditure series. The 1996 BLS reform Boskin pushed for explicitly tried
to move *away* from approaches like ours. The persona would demand a
decomposition of KFF premium growth into price growth vs. utilization growth
vs. risk-pool growth before our wedge can be trusted.

**Confidence.** A.

---

### Entry 6. Aizcorbe & Nestoriak (2011) — disease-based price indices

**Citation.** Ana Aizcorbe and Nicole Nestoriak, "Changing Mix of Medical
Care Services: Stylized Facts and Implications for Price Indexes," *Journal
of Health Economics* 30(3):568–574, May 2011.

**What it argues.** Documents that the mix of services used to treat a given
medical condition shifts over time (e.g., away from inpatient toward
outpatient and pharmacological treatment). Constructs two price measures:
one that tracks the expenditure on actual services delivered, one that holds
the service mix fixed. The fixed-mix index grows faster than the actual-mix
index. Conclusion: traditional medical price indices (which approximate the
fixed-mix approach by not tracking treatment substitution within a condition)
overstate price growth and therefore understate real medical-care growth.
The BEA has subsequently constructed an experimental disease-based price
index that grows roughly 0.5–1.0 pp/yr slower than the standard PCE
Healthcare deflator (subsequent BEA *Survey of Current Business* work).

**Mechanism bearing on the wedge.** Adds a third candidate deflator beyond
the three we use (BEA PCE Healthcare, CPI Medical, KFF EHBS premiums). If
the BEA disease-based index is the "correct" healthcare deflator, then even
the BEA PCE Healthcare deflator (×2.68 over 1988→2019) is too high. Our wedge
analysis assumes that the three deflators we use bound the truth; the
disease-based literature suggests the truth may be below the lowest of the
three.

**What a persona grounded in this paper attacks.** A *health-econ
methodologist* persona would push us to add a fourth deflator scenario based
on BEA's disease-based work. They would argue that our α parameter — which
blends a commercial premium index toward BEA — is the right *structural*
choice but with the wrong *target*: we should blend toward a disease-based
index, not toward BEA PCE Healthcare, because the latter still has
quality-adjustment issues that the former addresses.

**Confidence.** B. The general finding (utilization shifts → price-index
overstatement) and the existence of the BEA disease-based experimental index
are solid. The specific magnitudes (0.5–1.0 pp/yr slower) and the exact 2011
JHE paper details should be verified before being put into a persona prompt.

---

## Surface 3 — α calibration and commercial-price variation

### Entry 7. Cooper, Craig, Gaynor, Van Reenen (2019) — commercial vs Medicare prices

**Citation.** Zack Cooper, Stuart V. Craig, Martin Gaynor, John Van Reenen,
"The Price Ain't Right? Hospital Prices and Health Spending on the Privately
Insured," *Quarterly Journal of Economics* 134(1):51–107, February 2019.
DOI: 10.1093/qje/qjy020.

**What it argues.** Using claims data covering 28% of US employer-sponsored
insurance enrollees, the authors document that hospital prices for the
privately insured vary by roughly 3× across geographic regions, vary
substantially across hospitals within regions, and have low correlation with
Medicare prices for the same procedures. Half of the geographic variation in
private-insurance spending is price variation; half is quantity. Prices
respond to hospital market structure (concentration, system membership)
rather than to underlying costs.

**Mechanism bearing on the wedge.** Speaks directly to the α parameter.
α is the share by which commercial premium growth is driven by *price*
(versus utilization, risk-pool composition, plan-design changes, and
administrative load). Cooper et al. show that commercial prices vary
enormously cross-sectionally for reasons unrelated to underlying cost — so
the time-series growth in commercial premiums genuinely has a large price
component, but that price component is driven by market power and
negotiation outcomes, not by the BEA-PCE-Healthcare cost trajectory. This
supports α > 0.5 (commercial premium growth is mostly price growth, not
utilization growth) but suggests that even the "price" component is not
comparable to administered-price growth in a welfare sense — commercial
"prices" include monopoly rents.

**What a persona grounded in this paper attacks.** A *health-econ
methodologist* persona would attack α = 0.5 as too low and would demand
HCCI's commercial-Medicare price-growth differential as the empirical
calibration target (per the open item in ANCHOR_AUDIT.md). A *Chicago
skeptic* persona would attack the *interpretation*: if commercial prices
include monopoly rents that flow to hospital systems and insurance companies,
then the "real income" lost by Q3 to faster commercial-price growth is
mostly a transfer to capital owners, not a true welfare loss — making the
wedge framework politically loaded.

**Confidence.** B. The 3× geographic variation and the half-price /
half-quantity decomposition are correctly remembered. The specific
commercial-vs-Medicare time-series differential is less certain at the
year-level resolution we need for α calibration.

---

## Surface 4 — Distributional health spending and welfare

### Entry 8. Dickman, Himmelstein, McCormick, Woolhandler (2016) — the Q1 anchor source

**Citation.** Samuel Dickman, David Himmelstein, Danny McCormick, Steffie
Woolhandler, "Inequality and the Health-Care System in the USA," *Health
Affairs* 35(7):1239–1245 (the *Health Affairs* version is the policy summary;
the underlying empirical paper is also published in *The Lancet* 389
(10077):1431–1441, April 2017 as "Inequality and the health-care system in
the USA," same author team).

**What it argues.** Uses 1987 NMES and 2012 MEPS to track the distribution
of healthcare spending and out-of-pocket burden by income quintile over 25
years. Key Exhibit 2 finding: in 1987, low-income households' healthcare was
predominantly paid by Medicare (24.6%) and Medicaid (23.8%) — i.e., ~48% of
low-quintile healthcare spending was administratively priced. By 2012, the
administered share had risen further. High-income households remained
commercial-dominant throughout.

**Mechanism bearing on the wedge.** This is the empirical foundation for
our 1988 Q1 anchor (ADR-0004). The 48.4% Medicare+Medicaid figure plus a
~2pp DSH/VA/charity adjustment gives our Tier-B "Dickman-revised" Q1 admin =
50% scenario. Without Dickman, we have no anchor to the qualitative claim
that Q1 is mostly administered-priced.

**What a persona grounded in this paper attacks.** A *distributional
referee* persona would note that Dickman et al. report *spending shares*,
not the population-weighted share of *enrollees* in each payer system — i.e.,
their measurement is consistent with ours but is one specific framing of the
distributional health question. The persona would ask whether using a
different framing (enrollee-weighted, or visit-weighted) would shift the Q1
anchor materially. They would also note that Dickman et al. is at the
*household* level, not the *POVCAT-stratified MEPS* level we use for the
2000/2019 anchors — exposing the framing inconsistency already flagged in
ANCHOR_AUDIT.md item 5.

**Confidence.** A. The 24.6% / 23.8% Exhibit 2 figures are exactly what
ADR-0004 records; the 1988 anchor logic in our model traces to this paper.

---

### Entry 9. Finkelstein, Hendren, Luttmer (2019) — welfare value of Medicaid

⚠️ **Out-of-scope-by-design (ADR-0014).** This entry is kept in the library
because the project *acknowledges* the WTP literature, but it is **not** used
to ground persona objections in Session E. The account-lens scope means we
accept A&S nominal healthcare-financed consumption at its dollar value and
re-deflate it; we do not re-weight it by recipient willingness-to-pay. The
WTP literature will be named in the limitations section of any public
write-up. See ADR-0014 for the full scope decision.

**Citation.** Amy Finkelstein, Nathaniel Hendren, Erzo F.P. Luttmer, "The
Value of Medicaid: Interpreting Results from the Oregon Health Insurance
Experiment," *Journal of Political Economy* 127(6):2836–2874, December 2019.
DOI: 10.1086/702238.

**What it argues.** Uses the Oregon Health Insurance Experiment (the 2008
Medicaid lottery randomization) to estimate the welfare value of Medicaid to
recipients. Headline finding: recipients value $1 of Medicaid spending at
between $0.20 and $0.40, with at least two-fifths and up to four-fifths of
the value coming from pure transfer (relative to what the uninsured were
already receiving in implicit insurance via uncompensated care). Medicaid
generates ~$0.60 per dollar of government spending as a transfer to the
providers of implicit insurance for the uninsured.

**Why this is out of scope despite being a real critique.** A WTP-rescaled
deflator analysis is a deeper but different argument than ours. Ours: "if
you accept the nominal numbers, the deflator is wrong." A WTP-rescaled
argument: "the nominal numbers themselves overstate consumption-equivalent
value." Engaging both at once collapses our surgical critique into a wider
"throw out the whole framework" claim, loses the audience-tractable framing,
and opens an empirical surface (time-varying WTP for Medicaid + Medicare +
ESI + OOP, 1988 to 2019) that the literature does not settle. See ADR-0014.

**What a persona grounded in this paper would attack — and what triage will
do with it.** A welfare-lens persona would push us to add a robustness check
that scales Q1 Medicaid-financed consumption by 0.2 to 0.4 before deflating.
Per ADR-0014, Session F triage classifies any such objection as
**"Acknowledged limitation — out of scope by ADR-0014"** rather than a
load-bearing fork. The persona prompts in Session E are constructed so this
critique is *not generated* from the library; if it appears anyway from a
persona's general knowledge, the triage label is pre-determined.

**Confidence.** A. The $0.20–$0.40 range and the ~$0.60 transfer-to-
providers finding are the canonical results of this paper.

---

## Round 2 additions (Session H, 2026-05-20)

Three additional entries added to ground the round-2 adversarial-review
personas (`docs/critiques/personas/round2/`). The design goal of round 2 is
to attack the model from angles round 1 did not press — primarily the
*data infrastructure* under the framework (KFF chain, splines, Tier-C
anchors, B50-as-cohort), the *aggregation properties* of the group-specific
deflators, and the *magnitude prior* on what a deflator-choice critique
should and shouldn't move. The new entries are numbered 10–12 to preserve
the round-1 numbering used in `personas/chicago_skeptic.md`,
`personas/health_econ.md`, and `personas/distributional_referee.md`.

---

### Entry 10. Aguiar & Bils (2015) — consumption-inequality measurement standards

**Citation.** Mark Aguiar and Mark Bils, "Has Consumption Inequality Mirrored
Income Inequality?" *American Economic Review* 105(9):2725–2756, September
2015. DOI: 10.1257/aer.20120599.

**What it argues.** Builds a method for correcting CEX expenditure data for
the well-documented divergence between CEX aggregates and NIPA PCE,
focusing on whether the CEX undercount is uniform across the income
distribution. Demonstrates that consumption inequality has in fact tracked
income inequality much more closely than naive CEX-based estimates suggest,
once measurement error is allocated by good category. Methodologically, the
paper is a canonical demonstration that the *consumption-share-by-quintile*
object (which our model's `hs[g, t]` anchors approximate) is a fragile
measurement that requires either microdata access or carefully justified
imputation.

**Mechanism bearing on the wedge.** Our healthcare-share-of-consumption
anchors `hs[g, t]` (`docs/ANCHOR_AUDIT.md`, Tier-B/C row) are the weight
placed on the healthcare deflator within each group's total deflator. The
Q3 1988 anchor (15.5%) is flagged in the audit as "the weakest anchor in
the model." A cubic spline through three estimated anchors (1988, 2000,
2019) produces a smooth weight series that has structurally limited
information content. Aguiar–Bils is the relevant external benchmark: if you
want a defensible consumption-share-by-quintile series, you need either
microdata or a documented allocation method, not splined midpoints.

**What a persona grounded in this paper attacks.** A *replication /
data-infrastructure* persona attacks the entire `hs[g, t]` construction.
Two specific lines: (i) the spline interpolation through Tier-C midpoints
contains no real information beyond the endpoints and the smoothness
assumption itself; (ii) the *level* of healthcare share at the bottom of
the distribution is exactly the kind of measurement where Aguiar–Bils show
that CEX-based estimates are systematically biased downward and microdata
re-tabulation is required. Bears as well on the B50-as-period vs
B50-as-cohort question — Aguiar–Bils explicitly note that fixed-quintile
re-sampling and household-panel tracking give different inequality answers.

**Confidence.** A. The paper's central methodological move and headline
results are standard course material in graduate empirical micro.

---

### Entry 11. Dunn, Liebman, Shapiro (2015/2018) — BEA disease-based reconciliation

**Citation.** Abe Dunn, Eli Liebman, Adam Hale Shapiro, "Implications of
Utilization Shifts on Medical-Care Price Measurement," *Journal of Health
Economics* 38:135–145, December 2014; and ongoing BEA *Survey of Current
Business* releases ("Health Care Spending Slowdown," SCB October 2015;
"Medical-Care Price Indexes" updates 2016–2018). Builds on Aizcorbe &
Nestoriak (2011).

**What it argues.** Constructs and maintains BEA's experimental
disease-based price index, which prices the treatment of conditions rather
than the inputs to treatment. Reports that the disease-based index grows
materially slower than standard BEA PCE Healthcare — on the order of
0.5–1.0 pp/yr at the aggregate level, with category-level differences
larger. Methodologically, the paper is part of an active NIPA
reconciliation program: the goal is to bring price-index construction into
line with what the NIPA *aggregate* should reflect, not to replace BEA PCE
Healthcare with a single alternative.

**Mechanism bearing on the wedge.** Our model uses BEA PCE Healthcare
(×2.68 over 1988→2019) as the proxy for administered-price growth, and
implicitly treats that index as the right object for a deflator
construction. Dunn–Liebman–Shapiro are explicit that BEA itself does *not*
treat it as the right object — they publish an experimental disease-based
index precisely because the standard one is known to be biased upward on
input-substitution grounds. A defender of our framework who cites BEA as
the conservative price proxy is using a series whose own constructors
have published a corrected version pointing in the same direction as the
Cutler hedonic critique.

**What a persona grounded in this paper attacks.** A *national-accounts /
aggregation referee* persona attacks (i) the choice of BEA PCE Healthcare
as the administered-price proxy when BEA itself publishes a more defensible
disease-based series; (ii) the *aggregation* properties of the model's
group-specific deflators — do they aggregate back to BEA PCE Healthcare,
to BEA disease-based, or to neither? — and what the implied residual means;
(iii) the implicit assumption that input-side price growth (BEA PCE
Healthcare) is what Medicare PFS / Medicaid FFS / IPPS market basket
actually move with.

**Confidence.** B. The general thrust (BEA disease-based experimental work
running below standard PCE Healthcare), the JHE-paper authorship, and the
0.5–1.0 pp/yr difference are well-established. The specific SCB vintage
chaining required to build a continuous 1988→2019 series is more
specialized and the numbers cited here should be verified before being
treated as load-bearing.

---

### Entry 12. Gordon (2016) — long-run quality-adjustment magnitudes

**Citation.** Robert J. Gordon, *The Rise and Fall of American Growth: The
U.S. Standard of Living Since the Civil War*. Princeton University Press,
January 2016. ISBN 978-0691147727. (See also Gordon, "Apparel Prices
1914–1993 and the Hulten-Bruegel Paradox," and the methodological appendices
on price-index construction.)

**What it argues.** Long-run examination of US growth and price-index
construction. Two threads relevant to the wedge framework: (a) systematic
upward bias in measured prices for quality-shifting goods is *large* over
long horizons — Gordon argues that the true Boskin-corrected medical-care
component bias is at the high end of the Commission's range, on the order
of 2–3 pp/yr cumulative over the post-1980 period; (b) deflator-choice
effects on level series compound non-linearly over time — a 1pp/yr
deflator-choice difference compounds to ~36% in cumulative-growth terms
over 31 years, dwarfing typical income-inequality effect sizes. The book
sets a magnitude prior on what a deflator-choice critique should and
shouldn't be expected to move.

**Mechanism bearing on the wedge.** Our headline "5–8 pp over 31 years"
sounds substantial in B50-real-growth terms but is small relative to the
class of effects Gordon documents. The annual-rate equivalent is roughly
0.17–0.27 pp/yr — well inside the Boskin Commission's uncorrected
medical-component bias of ~1 pp/yr, and an order of magnitude smaller than
some of the long-run deflator-choice effects Gordon highlights for
quality-adjusted goods. A critic with the Gordon magnitude prior asks:
either the wedge mechanism is bigger than reported (and the model is
under-stating), or the deflator-choice problem in healthcare is genuinely
small and the headline framing overstates the methodological stakes.

**What a persona grounded in this paper attacks.** A *long-run
quantitative-history* persona attacks (i) the *magnitude framing* — 5–8 pp
of dissolved growth, framed as "10–15% of B50 growth," is unusually
sensitive to the choice of denominator (B50 growth 1988→2019 is small;
1948→2019 would dilute it; 2000→2019 would amplify it as a percentage);
(ii) the *headline rhetoric* — once O5 has forced a spread-not-level
framing (per `writeup-disease-based-deflators` memory), the "real growth
dissolves" headline is in tension with the methodology and the framing
hangs on which deflator level is treated as the anchor; (iii) the
*accumulated scope narrowings* — Session F closed out PSZ symmetry, NIPA
program-wide consistency, employer-premium imputation, retained corporate
income, tax-unit choice. A historian asks what *positive* claim survives
all these scope-outs at the headline level.

**Confidence.** A on the book's general thesis and on price-index
methodology; B on specific magnitude attributions used in the persona
brief. The book is widely-read graduate macroeconomics reference material;
the specific numbers cited (2–3 pp/yr post-1980 medical, 36% cumulative
1pp/yr 31-year) are arithmetic from the underlying methodology and should
be sanity-checked rather than quoted verbatim.

---

## Persona-to-entries mapping

The reviewer-persona prompts (round 1 in `personas/`, round 2 in
`personas/round2/`) are grounded in these entries as follows. Each persona
is told to *argue from* the listed entries (not merely cite them).

**Round 1** (Session E; responses triaged in Session F):

| Persona | Primary entries | Secondary entries |
| --- | --- | --- |
| **Chicago skeptic** — defends A&S, attacks our deflator scheme as ad hoc | 1, 2, 7 | 4, 5 |
| **Health-econ methodologist** — attacks our use of CPI Medical, BEA PCE Healthcare, and KFF premiums as price proxies | 4, 5, 6, 7 | 1 |
| **Distributional referee** — attacks our nominal-income acceptance, framing inconsistency, and account-lens scoping (NOT welfare interpretation — see ADR-0014) | 2, 3, 8 | 1, 7 |

**Round 2** (Session H; responses to be triaged in a subsequent session):

| Persona | Primary entries | Secondary entries |
| --- | --- | --- |
| **Replication / data-infrastructure skeptic** — attacks the data construction beneath the framework (KFF chain, splines, Tier-C anchors, B50-as-cohort) | 1, 8, 10 | 6 |
| **National-accounts / aggregation referee** — attacks aggregation identity and α-triangulation rigor across heterogeneous measurement objects | 1, 6, 7, 11 | 4 |
| **Long-run quantitative-history skeptic** — attacks the magnitude prior, the headline rhetoric after the spread-not-level retreat, and the accumulated scope narrowings | 4, 5, 12 | 1 |

Two entries appear in two round-1 persona briefs (Entry 1 — the target
paper; Entry 7 — Cooper et al., which speaks to both α calibration and the
account-lens interpretation of commercial-price rents). Round 2 deliberately
reuses Entry 1 across all three personas (every account-lens critique runs
through A&S) and shares Entry 6 (Aizcorbe–Nestoriak) and Entries 4/5
(Cutler / Boskin) with round 1 to test whether the round-1 surviving
objections re-surface from genuinely different angles.

Entry 9 (FHL 2019) remains **not assigned to any persona** in either
round per ADR-0014; the welfare-lens / WTP critique is acknowledged but
explicitly out of scope for this project.

## What is *not* in this library

The v9 plan calls for 6–10 entries. There are several adjacent literatures
that could be added in a follow-up round if Session F triage identifies a
gap:

- **CBO Distribution of Household Income** series methodology
  (CBO Pub 57061, 59509, and predecessors) — referenced in ADR-0013 for the
  payer-mix anchors but not itself a methodological-critique paper. Worth
  adding if the Session E personas ask about the "official" distributional
  framework as a contrast to PSZ and A&S.
- ~~**Hall & Jones (2007) QJE** "The Value of Life and the Rise in Health
  Spending"~~ — welfare-lens framing, **out of scope by ADR-0014.**
  Acknowledged in write-up limitations alongside FHL 2019; not engaged with
  as a methodology.
- **Reinhardt (2003) Health Affairs** "It's the Prices, Stupid" — the
  comparative-international-prices argument. Adjacent to Cooper et al. but
  with a different empirical strategy.
- **Smith, Zidar, Zwick (2023) QJE** on top capital incomes. Relevant for
  the Chicago-skeptic persona on top-share trends, not directly on the
  deflator question.
- **Larrimore, Burkhauser, Auten, Splinter (2021) JPE** — A&S precursor with
  fuller income measurement. Useful background but redundant with Entry 1
  for our purposes.
- **HCCI annual reports** — would be the empirical calibration target for α
  per ANCHOR_AUDIT.md open item 3. Not academic literature; a separate
  extraction project (post-Session F if α calibration becomes a priority).

If Session E personas converge on objections that none of the nine entries
above can ground, the next round should add from this list rather than
inventing literature.
