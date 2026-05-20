# Replication / data-infrastructure skeptic critique of the A&S deflator wedge paper

## Objection 1: The KFF 1988–1998 chain is labelled Tier-A but is a multi-link constructed series with no propagated uncertainty
**Severity:** High
**Library entries cited:** 1, 6

**The argument:**
ADR-0012 is candid that the so-called "KFF 1988–1998" series is not a KFF
publication; it is a backward chain from a 1999 anchor of $5,791 through eleven
links of which five are KFF-published YoY rates (1989, 1990, 1996, 1998, 1999)
and six are CMS NHE Table 21 per-enrollee PHI growth (1991–1995, 1997). The
implied segment scaling factors in ADR-0012's own table run from 0.71 to 1.22.
That is not a tightly determined chain; it is a chain in which the relationship
between the indicator (NHEA per-enrollee PHI) and the target (employer family
premium) is moving by ±25% across segments. ANCHOR_AUDIT.md nonetheless labels
the result Tier-A on the grounds that "source-rate provenance is Tier-A." That
conflates the tier of each link with the tier of the cumulative product. A
replication tradition (Entry 1) treats those as separate questions: A&S's own
replication file reports source-level provenance *and* a fully specified
arithmetic chain that can be perturbed link-by-link. The critique paper does
the first and skips the second.

Concretely, the headline cumulative growth figure of ×7.3 (1988→2019) has no
error band attached. A referee in this tradition will Monte-Carlo the chain:
treat the four KFF benchmark rates as point estimates with ±1pp SE (HIAA and
KPMG are sample surveys; the published rates carry sampling error that KFF's
own EHBS methodology notes acknowledge), and the six NHEA segments as having an
NHEA-vs-KFF segment-SF uncertainty drawn from the empirical spread of the five
*observed* SFs (0.71–1.22, sd ≈ 0.2 on a log scale). A back-of-envelope on that
spread says the 90% interval on chain[1988] is something like $2,500–$3,200,
which back-propagates to a ×6.5–×8.0 interval on the 1988→2019 cumulative.
Entry 6 (Aizcorbe & Nestoriak 2011) is exactly the precedent for why BEA-style
indicators are sensitive to construction choices that look minor in isolation
and matter in aggregate — and the BEA itself has published *SCB* methodology
revisions through 2018 that the critique paper does not address vintage on.

**What it would take to address:**
A reproducible Monte-Carlo on the chain. Treat each KFF benchmark rate as
Normal with SE from the HIAA/KPMG sample sizes; treat the NHEA-indicator
segments as having a segment-SF drawn from the empirical distribution of the
five observed segment SFs (or, more defensibly, from the broader 2000–2019
KFF-vs-NHEA segment-SF distribution where both series are observed). Report
the 90% interval on chain[1988] and the corresponding interval on the ×7.3
cumulative. Headline wedge needs to be reported at the 25th and 75th
percentiles of *that* interval, not just at the point estimate. Effort: half a
day of `numpy`. There is no excuse for skipping it.

**If unaddressed, what's at risk:**
The ×7.3 cumulative is the single number that drives the spread story between
KFF (×7.3), BEA PCE-Healthcare (×2.68), and CPI Medical (×3.60). If the lower
quartile of the chain's bootstrap brings ×7.3 down to ×6.5–6.8, the spread
narrows, the Q3-commercial vs Q1-administered wedge compresses, and the
headline "10–15% of B50 growth dissolves" loses its lower tail. The Tier-A
label is what makes this number look settled. It isn't.

## Objection 2: The cubic spline through three estimated `hs[g, t]` anchors is fitting itself, not the data
**Severity:** High
**Library entries cited:** 1, 10

**The argument:**
ANCHOR_AUDIT.md's hs anchor table is brutal if you read it carefully.
`hs[Q3, 1988] = 15.5%` is Tier-C and explicitly labelled "the weakest anchor
in the model." `hs[Q3, 2000] = 18%` is Tier-C and explicitly labelled "cubic-
spline-friendly midpoint, calibrated against CBO 2000 quintile averages." That
second label is a confession: the 2000 anchor was chosen, in part, so that the
spline through (1988, 2000, 2019) would look reasonable. A spline through
three estimated points, one of which is selected for spline-friendliness, is
not fitting external data. It is fitting itself, plus a smoothness prior. The
remaining `hs[Q1, *]` and `hs[Q2, *]` rows are similarly Tier-B/C, with 2000
flagged as "cubic-spline-friendly midpoints" for *all* groups.

Aguiar–Bils (Entry 10) is the load-bearing methodological citation here. Their
core demonstration is that the consumption-share-by-quintile object — which is
exactly what `hs[g, t]` is approximating, just for healthcare — is fragile
under measurement choices that look innocuous: CEX-vs-NIPA reconciliation,
imputation of in-kind transfers, allocation of measurement error across good
categories. Their headline result is that the *level* of consumption
inequality moves substantially under these choices, and the *trend* moves
modestly. The critique paper is asserting both a level (`hs[Q3]` falls from
15.5% in 1988 to 16.5% in 2019, a near-flat path) and a shape (the spline
trajectory). Neither is independent evidence; both are model output.

A replication-tradition referee (Entry 1) does the obvious robustness exercise
and the critique paper does not: replace the cubic spline with (a) linear
interpolation between anchors, (b) step-function interpolation at anchor
years, (c) the cubic spline under ±5pp jitter on each anchor *jointly*, and
(d) the cubic spline under the worst-case combination of (Q1, Q2, Q3) anchor
perturbations. The ±5pp language in ANCHOR_AUDIT.md is one-at-a-time (see
Objection 5) and does not bound (c) or (d).

**What it would take to address:**
Re-run the wedge calculation under each of the four robustness exercises above
and report the resulting headline wedge in a robustness table next to the
sensitivity table. Effort: a few hours, since the spline interpolation is
already factored out in the build pipeline. Bonus: drop the spline entirely
and use a step function or piecewise-linear path; this removes a degree of
analyst freedom and answers the "you picked the spline to make this look
smooth" objection cleanly.

**If unaddressed, what's at risk:**
The `hs[Q3, 1988] = 15.5%` to `hs[Q3, 2019] = 16.5%` path is what gives the
Q3 wedge its level. If a step-function or linear-interp robustness shows the
Q3 wedge moving by 1.5–2pp under reasonable anchor perturbations, the Q3 row
of the headline table (+3.8pp wedge → 7% of B50 growth dissolved) is inside
its own uncertainty. The B50 pop-weighted result is +5.3pp; the Q3
contribution is non-trivial via its 20% population weight.

## Objection 3: The framing-inconsistency caveat is flagged in an audit footnote but not quantified
**Severity:** High
**Library entries cited:** 1, 8

**The argument:**
ANCHOR_AUDIT.md item 5 and the ⚠️ caveat on the payer-mix section state
plainly that the 1988 Q2/Q3 anchors were estimated under a working-age "median
worker" framing (Q3 admin = 0.18, ESI-dominant) while the 2000 and 2019
anchors are POVCAT-level measurements that include Medicare-aged households in
every income band. The audit writes — its own words — that "the cubic spline
through these anchors will overstate the 1988→2000 admin growth and may
inflate the Q3 deflator wedge in Session C. This is the single most important
caveat on the v9 headline." The Session F triage classified this Medium and
bundled it with the deferred 1988 Q2/Q3 anchor work; the Session F follow-on
records that the proposed fix (window shift to 2000→2019, ADR-0016) was
deferred per the user's directive to skip Session G.

A replication tradition (Entry 1) does not let a load-bearing inconsistency
that the *authors themselves* call out as "the single most important caveat"
live as an unquantified audit footnote. Either it is closed, or it is bounded.
"Bundled with deferred work" is not closure for an audit reader. The proposed
window shift to 2000→2019 has, on the critique paper's own accounting, been
costed at roughly one day. The decision to defer a one-day fix on the
single-most-important documented caveat is a credibility decision and the
reader will read it as one.

Note also that Entry 8 (Dickman et al.) is where the 1988 Q1 anchor comes
from, and the audit acknowledges that Dickman's measurement is *spending-
share* at the *household* level — which is not what the POVCAT-level MEPS
construction measures for 2000 and 2019. The framing inconsistency is not
just Q2/Q3; it extends to Q1, where the 1988 anchor uses one measurement
universe (Dickman spending share) and the 2000/2019 anchors use another (MEPS
POVCAT). The audit flags this for Q2/Q3 and is quieter about it for Q1.

**What it would take to address:**
Option A: do the window shift to 2000→2019. The 1988 anchors stop being load-
bearing. The headline becomes "10–15% of B50 *2000–2019* growth dissolves."
That is a smaller window but the inconsistency is closed by construction.
Effort: ~1 day per the critique paper's own estimate. Option B: keep the
1988→2019 window but produce a quantified upper bound on how much the
1988→2000 spline overstates admin-share growth at the Q2/Q3 group level.
This requires either an NMES-1987 POVCAT-level re-tabulation (item 5 of the
audit's gap list, ~1 day, ICPSR access) or a stopgap reconstruction from 1988
NHE component data + Census poverty distributions (~half day, Tier-B at
best). Option C is unacceptable: keep the deferral footnote.

**If unaddressed, what's at risk:**
The Q3 wedge magnitude. If the 1988 Q3 admin share is actually higher under a
POVCAT-matched framing — say 0.25 rather than 0.18 — the 1988→2000 admin
growth shrinks, the cubic spline's admin trajectory flattens, the Q3 wedge
narrows, and the B50 pop-weighted wedge contracts. The audit itself
acknowledges the bias direction goes against the headline. A hostile referee
reads the unquantified caveat as: "the authors know which direction this
biases their result and have chosen not to bound the bias."

## Objection 4: Dickman's 48.4% is a spending share, not an enrollee share, and the 1988 Q1 anchor inherits the wrong object
**Severity:** Medium-High
**Library entries cited:** 1, 8

**The argument:**
Dickman et al. (Entry 8) Exhibit 2 reports that 48.4% of low-quintile
*healthcare dollars* in 1987 were paid by Medicare (24.6%) + Medicaid
(23.8%). ADR-0004 and ANCHOR_AUDIT.md add ~2pp for DSH/VA/charity to arrive
at 50%, which becomes the 1988 Q1 admin anchor in the default scenario.
This is the Tier-B baseline for the entire lower-tail story of the model.

The category error here is well-known in the health-spending-inequality
literature: dual-eligible beneficiaries (disabled adults, nursing-home
residents, ESRD patients) are concentrated in Q1 and have per-capita medical
spending that is *multiples* of working-age low-income spending. CMS itself
reports that the ~12% of Medicare beneficiaries who are dual-eligible account
for ~30% of Medicare spending. A spending-share figure of 48.4% admin for
"the bottom quintile" is therefore disproportionately weighted toward duals,
nursing-home residents, and the disabled. The *typical* Q1 household — a
working-age low-income family with a part-time-job-ESI or ACA exchange plan
or no coverage at all — has an admin share considerably below 48.4%.

The wedge framework applies the 1988 Q1 admin anchor as if it characterized
the deflator faced by Q1 households. But the deflator faced by *a* Q1
household depends on that household's payer mix, not on the dollar-weighted
share of Q1 spending that flowed through Medicare and Medicaid. These are
different objects, and they differ for Q1 specifically because of the dual-
eligible concentration. Entry 8's Exhibit 2 is the natural place to pull an
enrollee-weighted version of this, or at least to extract the dual-eligible
contribution to the spending share so it can be netted out. The critique
paper does not do this.

Round-1 Distributional D4 raised the point. Session F triage filed it Medium
and bundled it with deferred work. A replication-tradition referee does not
accept "bundled with deferred work" as closure for the data construction
underpinning the entire 1988 lower-tail anchor.

**What it would take to address:**
Read the *Health Affairs* 2016 data appendix or, failing that, the *Lancet*
2017 paper's appendix, and pull the enrollee-weighted version of the Q1
payer-mix figure. Alternatively, use CMS NHE beneficiary-count cross-tabs and
per-capita-spending-by-eligibility-category to net out the dual contribution
to Dickman's 48.4%. Re-run the wedge with the netted-out anchor (likely in
the 35–45% range rather than 50%) and report both. Effort: half a day if the
Dickman appendix has the needed tabulation, ~1 day otherwise.

**If unaddressed, what's at risk:**
The Q1 wedge is the largest single contributor to the B50 headline (+7.4pp
wedge / 13% of A&S B50 growth dissolved). A 1988 Q1 admin anchor of 0.40
rather than 0.50 would shrink the Q1 wedge — by my back-of-envelope ~2pp —
and the B50 pop-weighted wedge by roughly half that. The "10–15% dissolves"
becomes "7–11% dissolves." The headline survives directionally; the
magnitude is what the audit cannot defend without this fix.

## Objection 5: The sensitivity sweep is one-at-a-time; the joint envelope is wider than the headline interval
**Severity:** High
**Library entries cited:** 1

**The argument:**
ANCHOR_AUDIT.md reports that the headline "is robust within α ∈ [0.3, 0.7]
and within ±5pp on the Tier-C payer-mix anchors." Those are two separate
marginal sweeps. The joint sweep — α at its lower bound *combined with* admin
shares at their lower bounds *combined with* `hs[Q3, t]` at its lower bound
— is materially wider than either marginal alone, and the parameters are
*positively correlated* in the direction of weakening the headline (a critic
who attacks α downward also tends to attack the 1988 Q1 admin share downward;
both narrow the spread between commercial and administered prices, both
shrink the wedge, and the lower-bound configuration is a single coherent
"narrow-spread" world view, not three independent draws).

A replication tradition (Entry 1) treats one-at-a-time sensitivity as a
diagnostic, not as a confidence statement. A&S's own paper reports
sensitivity over multiple joint configurations of its assumptions (the
replication file has this structure). The critique paper inherits less of
A&S's discipline on this than it should, given that its critique *is* a
sensitivity argument about A&S's deflator choice.

Concretely: at α = 0.3, 1988 Q1 admin = 0.45 (one SD below the Dickman point
estimate under enrollee-weighting per Objection 4), and `hs[Q3, *]` shifted
−2pp at each anchor, the wedge story narrows substantially. My priors say
the joint lower bound on the B50 wedge is in the +2.5–3.5pp range, against
the +5.3pp point estimate. That is qualitatively the same story but
quantitatively a different headline — closer to "5–8% of B50 growth
dissolves" than "10–15%." The "robust within bounds" language is therefore
not load-bearing; it's the marginal sweep, not the joint.

**What it would take to address:**
A joint sensitivity table. Run the wedge under all combinations of
{α ∈ [0.3, 0.5, 0.7]} × {1988 Q1 admin ∈ [0.40, 0.50, 0.62]} × {hs[Q3,
shifted ±2pp]} × {spline vs linear interp}. Report the 5th/50th/95th
percentile of the resulting wedge distribution as the headline interval.
Effort: a couple of hours since each axis is already parameterized in the
build pipeline. Alternative: a documented argument for why the marginal
sweeps bound the joint (which I do not think can be made honestly for this
model).

**If unaddressed, what's at risk:**
The headline interval. "10–15% of B50 growth dissolves" reads as a
confidence statement but is actually a midpoint with a marginal-sensitivity
band attached. A joint sensitivity envelope will widen that to roughly
6–18% in my estimation. The directional claim survives. The numerical
specificity does not.

## Objection 6: B50-as-period vs B50-as-cohort is unstated, and the wedge framework is silent on which object it measures
**Severity:** Medium
**Library entries cited:** 1, 10

**The argument:**
The critique paper applies Q1/Q2/Q3 payer-mix anchors at each year (1988,
2000, 2019) and treats the resulting deflator series as "the deflator faced
by households in Q1 over the window." A&S's B50 in 2019, however, contains
different households than A&S's B50 in 1988. Composition has shifted across
the window in ways that bear directly on payer mix: aging population
(Medicare share of low-income households up substantially), smaller household
size, changed labor-force participation, ACA Medicaid expansion (a step in
the admin share starting 2014), and the secular ESI erosion that A&S's own
distributional series reflects.

The wedge that the critique paper computes is therefore "the price exposure
of *whatever households occupy the bottom* of the distribution in each year."
That is a legitimate object — let's call it B50-as-period. It is not the same
object as "the price exposure faced by 1988-Q1 households tracked through to
2019," which would be B50-as-cohort. Aguiar–Bils (Entry 10) explicitly notes
this distinction for consumption inequality: fixed-quintile re-sampling and
panel tracking give different inequality answers, and the literature has
moved toward stating which one is being measured.

A defender can reasonably say "B50-as-period is a fine distributional object
and the wedge framework computes it." That is true, but the critique paper
does not say it. The reader is left to infer the object, and a hostile
referee will read the silence as either confusion or as a hedge.

The downstream stakes are smaller than the other objections — both the
period and cohort objects show admin-share growth in the lower tail — but
the magnitude of admin-share growth in B50-as-period is *larger* than in
B50-as-cohort because part of the period growth reflects the ACA Medicaid
expansion shifting households across payer categories rather than payer
categories shifting under fixed households. The critique paper inherits the
larger of the two and is silent on the choice.

**What it would take to address:**
A paragraph in the methodology section stating: "We compute B50-as-period.
The deflator series characterizes the average price exposure of households
occupying the bottom half of the distribution in each year, not the price
exposure of any fixed cohort tracked across the window. The cohort
analogue would require a longitudinal payer-mix series at the household
level (constructible in principle from PSID + HCRIS, out of scope for this
paper)." That paragraph, plus a footnote acknowledgement that B50-as-period
absorbs the ACA Medicaid expansion as an admin-share step, closes the
objection. Effort: an hour.

**If unaddressed, what's at risk:**
A hostile referee uses the silence as an opening for a broader "this paper
hasn't been careful about what its wedge measures" critique. The narrow
data-construction stakes are small; the framing stakes are not trivial.

## Summary

The most exposed data construction is the cubic-spline-plus-Tier-C-anchor
architecture for `hs[g, t]` and payer-mix at 1988. The 2000 anchors are
labelled in ANCHOR_AUDIT.md as "cubic-spline-friendly midpoints"; the 1988
Q3 anchor is the model's own self-identified weakest point; the 1988 Q2/Q3
anchors are framing-inconsistent with the 2000/2019 anchors in a direction
the authors acknowledge biases the headline upward. If the authors fix only
one piece, it should be the framing inconsistency — by doing the
2000→2019 window shift (ADR-0016, costed at ~1 day in the authors' own
notes). That single move dissolves the most damaging objection and forces
the headline into a window where every payer-mix anchor is Tier-A.

The sensitivity-envelope story does *not* hold under a joint sensitivity
over all the Tier-B/C anchors. The marginal sweeps are reassuring; the
joint sweep, run honestly with positively-correlated lower-bound draws on
α, 1988 Q1 admin, and `hs[Q3]`, will widen the "10–15% dissolves" headline
to something like 6–18%. The directional claim survives a replication
audit. The numerical specificity does not. The KFF chain Tier-A label is
the second-most-exposed data construction: defensible link-by-link,
indefensible as a point estimate without a propagated uncertainty interval
on the ×7.3 cumulative.
