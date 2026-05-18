# Distributional-referee critique of the A&S deflator wedge paper

## Objection 1: The paper inherits a contested nominal baseline without defense.
**Severity:** High
**Library entries cited:** 1, 3
**The argument:**
The wedge framework is sold as a "clean" account-lens critique: accept A&S
nominal incomes, change only the deflator, observe what dissolves. But A&S's
nominal B50 income series is not a neutral starting point. It embeds a
specific choice — that the full premium-dollar value of employer-sponsored
insurance accrues to the worker — that Saez and Zucman (2020) attack
head-on in Section 4 of NBER WP 27921. The S&Z objection is precisely an
account-lens objection: the worker receives an insurance *contract*
priced in a market with substantial loading and rent components, not the
premium dollars themselves; assigning the premium-dollar nominal value to
the worker overstates B50 (and especially Q3) nominal compensation growth
relative to what an alternative imputation rule would produce. The critique
paper's wedge mechanism deflates these inherited nominal dollars without
ever stating that the dollar magnitudes themselves are contested.

This is not a peripheral issue. The Q3 wedge in the critique paper is
driven by faster commercial-premium price growth applied to a basket whose
nominal weight comes from the same employer-premium imputation that S&Z
reject. The critique paper is, in effect, computing a real-income
correction on top of a nominal series that one of the two leading
distributional-accounting schools rejects, while presenting the result as
"the" account-lens correction.

A fair-minded reader, having read S&Z 2020, will ask: why does the wedge
paper accept the A&S imputation without comment? The ADR-0014 scope guard
says nothing about employer-premium imputation; it talks only about WTP /
welfare-lens scope. Inherited nominal-imputation choices are not the same
as the WTP scope-out and cannot be hidden behind it.

**What it would take to address:**
Either (a) re-run the headline wedges against a PSZ-style nominal baseline
that does not pass through the full employer-premium imputation, reporting
both A&S-baseline and PSZ-baseline wedges side by side, or (b) add an
explicit sensitivity in which a fraction (e.g., 50%, 100%) of
employer-premium growth above wage growth is treated as a loading/rent
imputation that is removed from Q3 nominal income before deflation. Either
would convert "we inherited A&S nominals" from an unexamined choice into a
deliberate one. A one-paragraph footnote citing S&Z and saying "we accept
the imputation" is not enough — it is the magnitude of the imputation
that drives the Q3 result.

**If unaddressed, what's at risk:**
The Q3 wedge (+3.8 pp / 7% of A&S B50 growth dissolved). A skeptical PSZ-
camp reader can claim the Q3 number is an artifact of double-counting:
the critique paper accepts an inflated nominal Q3 income from A&S and
then notes that Q3 faces faster price growth on the same inflated basket.
The headline B50 wedge survives, but Q3 — the most narratively
interesting "middle class is squeezed" component — loses ground.

## Objection 2: The wedge mechanism is framework-orthogonal, and the paper's silence on PSZ DINA is a methodological choice that needs defense.
**Severity:** High
**Library entries cited:** 2, 3
**The argument:**
The core insight of the critique paper — that group-specific payer mixes
produce group-specific effective price growth, and a single PCE deflator
cannot capture that — is not specific to A&S. It applies just as
forcefully to Piketty-Saez-Zucman (2018) DINA. In DINA, the bottom-50%
income series is *inflated* relative to A&S by the imputation of
Medicaid and other transfer benefits at full government-spending dollar
value. Those dollars are administered-price dollars; deflating them by an
aggregate PCE index that is dominated by commercial-price growth
arguably *understates* B50 stagnation under DINA — the same wedge logic,
running in the opposite direction.

The critique paper is silent on this. It targets A&S exclusively. From a
referee's perspective, that asymmetry is striking: the wedge framework
is a tool, not a partisan instrument, and the paper does not even
acknowledge that the tool cuts both ways. A reader could reasonably infer
that A&S was chosen because the wedge runs in a narratively convenient
direction (more inequality, less B50 progress) when applied to the school
that argues inequality has been overstated, but would run in the
inconvenient direction (more B50 stagnation, *more* inequality) when
applied to the school that argues inequality has been understated.

This is an account-lens objection. It is not about whether DINA's
Medicaid imputation is welfare-relevant; it is about whether the wedge
framework's claimed methodological neutrality holds up. If the framework
is neutral, it should be willing to embarrass PSZ as well.

**What it would take to address:**
A short companion section — even a single paragraph in the limitations
plus a 2x2 table — showing the wedge direction and approximate magnitude
applied to PSZ DINA imputations. The paper does not have to fully
re-execute DINA; it only has to acknowledge the symmetry and sketch the
PSZ direction. Without that, the framework is presented as a critique of
A&S rather than as a general account-lens tool that happens to be applied
to A&S in this paper.

**If unaddressed, what's at risk:**
The framing of the paper as a methodologically neutral correction. The
headline magnitudes survive, but the rhetorical claim — "this is what
the account-lens correctly shows" — gets reframed as "this is what the
account-lens shows when applied selectively to one of the two competing
distributional-accounting schools."

## Objection 3: The 1988-vs-2000/2019 framing inconsistency is the paper's largest internal-consistency gap and it is already flagged in its own audit.
**Severity:** High
**Library entries cited:** 8
**The argument:**
The critique paper's own ANCHOR_AUDIT.md item 5 acknowledges that the
1988 Q2/Q3 anchors are estimated under a "median worker" framing —
working-age, ESI-dominated, Q3 admin share = 0.18 — while the 2000 and
2019 anchors are MEPS POVCAT measurements at the household level, which
include Medicare-aged households in every income band. A POVCAT-stratified
2000 anchor for Q3 will have a meaningfully higher admin share than a
"prime-age ESI worker" 1988 Q3, simply because the POVCAT bin contains
retirees who are 100% Medicare. The cubic spline ADR-0009 fits through
these heterogeneously-framed anchors will therefore (a) overstate the
1988→2000 administered-share growth for Q3 and (b) feed an inflated
Q3 wedge into the headline result. ADR-0014 claims the framework is
methodologically defensible at the account-lens level. The audit-flagged
framing inconsistency contradicts that claim.

Dickman et al. (Entry 8) compounds this. The 1988 Q1 anchor (50%
administered) is built from Dickman Exhibit 2's 48.4% figure plus a 2pp
DSH/VA/charity adjustment. But Dickman measures *spending shares* at the
*household* level. The 2000/2019 anchors use MEPS POVCAT-stratified
spending shares. These are closer to each other in framing (both
household, both spending-weighted) than either is to the 1988 Q2/Q3
"median worker" anchor. So the framing inconsistency is concentrated in
Q2 and Q3 1988 — exactly where the cubic spline does the most work and
exactly where the Q3 wedge is most sensitive.

The audit acknowledges this. ADR-0014 does not address it. That is a
defect of internal consistency, not a defect of welfare-lens scope.

**What it would take to address:**
Either (a) re-estimate the 1988 Q2/Q3 anchors at the POVCAT-equivalent
household-stratified level — which probably means going to NMES 1987
microdata (ICPSR 6247/6868, which the project file explicitly flags as a
future direction) — or (b) re-estimate the 2000/2019 anchors at the
"prime-age worker" framing to match 1988, or (c) report the headline
wedges twice: once with the current heterogeneous anchors and once with a
within-framing-only specification that uses only the 2000-base view
(where the audit caveat does not bite as hard). The 2000-base view
already appears in the headline table; promoting it from "less
interpolation-sensitive" supplementary view to a co-equal headline view
would partially neutralize this objection.

**If unaddressed, what's at risk:**
The 1988-based Q3 wedge (+3.8 pp). A reader who notices the audit caveat
will not trust the 1988→2019 Q3 number. The 2000→2019 view, with admin
shares closer to 15% for Q3 throughout, would produce a much smaller Q3
wedge. The headline "10% of B50 growth dissolves" figure depends on
whether one reads the 1988-base or 2000-base line.

## Objection 4: Dickman is a spending share, not an enrollee share, and the paper has not closed the framing question that opens.
**Severity:** Medium
**Library entries cited:** 8
**The argument:**
Dickman et al.'s Exhibit 2 reports that 48.4% of *spending* by
low-income households in 1987 was Medicare + Medicaid. Spending share and
enrollee share can diverge sharply at the bottom of the income
distribution. The low-income population contains a non-trivial number of
dual-eligible (Medicare + Medicaid) beneficiaries — disabled adults,
nursing-home residents, end-stage renal disease patients — whose
per-capita spending is multiples of the working-age low-income median.
A small share of high-spending dual-eligibles can drive a "spending
share" administered-care figure that bears little relation to the share
of low-income enrollees whose marginal healthcare dollar is
administered-price-determined.

This matters for the wedge framework because the framework asks: when a
typical Q1 household spends a marginal dollar on healthcare, what mix of
administered vs commercial prices does it face? That is closer to an
enrollee-weighted share than a spending-weighted share. By inheriting
Dickman's 48.4% spending figure as a proxy for the Q1 1988 payer mix,
the paper conflates the two. Whether this biases the Q1 wedge up or
down depends on whether duals are over- or under-represented in Q1; my
prior is that Q1's spending-share admin number is *higher* than its
enrollee-share admin number, because duals concentrate in Q1 and consume
disproportionate dollars. That would mean the 1988 Q1 anchor (50%
administered) overstates the typical Q1 enrollee's administered-price
exposure, inflating the Q1 wedge.

This is a less severe objection than Objection 3 because Q1 is the
quintile where the headline result is most secure (the wedge is large
across plausible specifications) and because the spending-vs-enrollee
gap probably does not flip the sign. But it is a methodological gap the
paper has not closed.

**What it would take to address:**
A robustness check that re-estimates the 1988 Q1 anchor from
enrollee-share data rather than spending-share data, even if only via a
back-of-the-envelope dual-eligible adjustment using CMS NHE
beneficiary-count tables for 1988. Alternatively, an explicit footnote
naming the spending-vs-enrollee distinction and bounding the bias.

**If unaddressed, what's at risk:**
The Q1 wedge magnitude (+7.4 pp), though not its sign. A persona who
notices the spending-vs-enrollee gap will discount the Q1 number by some
amount — probably 1–2 pp — without rejecting it outright.

## Objection 5: The Q3 wedge measures a transfer to capital owners, not to medical providers, and the paper does not say so.
**Severity:** Medium
**Library entries cited:** 7
**The argument:**
Cooper et al. (2019) show that commercial hospital prices vary 3× across
regions and correlate only weakly with Medicare prices. About half the
cross-sectional spending variation is price; half is quantity. The
implication for the wedge framework: commercial premium growth above
medical-cost inflation is not paying for more or better medical care; it
is paying for hospital-system bargaining power, insurer-administrative
overhead, and capital-owner rents.

The critique paper's Q3 wedge tells the reader: Q3 loses real income to
faster commercial-price growth on a basket dominated by ESI. The
implicit nominal accounting treats this as "Q3 pays more for the same
care." But under Cooper et al., the wedge is at least partly a transfer
from Q3 wage earners to capital owners (hospital-system shareholders,
PE-backed provider groups, insurer shareholders). That has account-lens
implications. The wedge framework's nominal Q3 income figure includes
the employer-premium imputation; that imputation flows through to
hospital-system rents; and those rents accrue mostly to top-decile
capital owners. So the Q3 wedge, as currently presented, understates
the *distributional* magnitude of the squeeze: the real-income loss to
Q3 is paired with a real-income gain to top-decile capital owners that
the wedge framework does not surface.

This is an account-lens objection because it is about the direction
and recipient of the nominal transfer, not about welfare. It does not
require any WTP machinery.

**What it would take to address:**
A decomposition of commercial premium growth 1988→2019 into cost growth
vs. rent growth, using Cooper et al.'s methodology or a similar
hospital-price/markup decomposition. Even a single sentence in the
narrative — "the Q3 wedge reflects in part a transfer to capital owners
outside the income quintiles compared, per Cooper et al." — would
strengthen the framework. As currently written, the Q3 wedge is a
real-income story without a recipient.

**If unaddressed, what's at risk:**
Not the Q3 wedge magnitude, but its interpretation. A referee can argue
that the paper undersells its own result: the wedge is bigger than
reported once one acknowledges that the price-growth difference is also
flowing to a third party in the top decile.

## Objection 6: The account-lens scope is defensible but the paper inherits more contested A&S positions than it acknowledges.
**Severity:** Medium
**Library entries cited:** 2, 3
**The argument:**
ADR-0014 names one scope choice — the deflator-only critique — and one
exclusion — WTP / welfare-lens arguments. Fine. But by accepting A&S
nominal figures wholesale, the critique paper inherits several other
contested distributional-accounting positions that PSZ rejects:

1. The employer-premium imputation rule (covered in Objection 1).
2. The unit of observation: A&S works in tax units; PSZ works in adult
   equivalents. These produce different B50 cutoffs and different B50
   populations. The wedge applied to A&S tax-unit B50 is not the wedge
   that would apply to PSZ adult-equivalent B50.
3. The treatment of undistributed corporate income, retained earnings,
   and capital gains. These do not appear in the deflator critique, but
   they shape A&S's nominal B50 income trajectory and therefore the
   denominator of the "% of B50 growth dissolved" figure.

The paper's limitations section names WTP scope-out but does not name
these inherited positions. A more defensible posture would name all
three explicitly — even just a bulleted list saying "we accept A&S on
employer-premium imputation, on tax-unit definition, and on retained
corporate income; readers who reject any of these should treat our
headline as conditional on those choices." Without that, the reader
cannot distinguish deliberate scope decisions from unexamined
inheritance.

This is the lowest-severity objection because it is more about
presentation than about the headline numbers. But it is the easiest to
fix.

**What it would take to address:**
A bulleted "inherited assumptions" paragraph in the limitations section,
parallel to the WTP scope-out paragraph, listing the A&S positions the
critique paper accepts without independent defense.

**If unaddressed, what's at risk:**
Nothing in the headline. But the paper's claim to be "narrowly scoped"
weakens — a reader can argue the paper is in fact broadly scoped (it
accepts a great many things) and only narrowly *attacks*.

## Summary

The single most internally-inconsistent move is the 1988-vs-2000/2019
framing inconsistency in the payer-mix anchors (Objection 3). It is
flagged in the paper's own audit, it is not addressed by ADR-0014, and
it directly drives the Q3 wedge that powers the most narratively
interesting part of the headline. If the authors close only one gap,
this is the one — preferably by promoting the 2000-base view to a
co-equal headline alongside the 1988-base view, until NMES 1987
microdata can support a within-framing 1988 anchor.

The second-most-important gap is the asymmetric treatment of A&S
versus PSZ (Objections 1 and 2 together). The wedge framework is
framework-orthogonal and the paper does not say so. Reporting the wedge
against both A&S and PSZ nominal baselines, even sketchily, would
convert the paper from "A&S-targeted critique" to "general account-lens
correction, illustrated on A&S," which is a much stronger framing and
defuses the "selective application" charge.

The account-lens scope is defensible after this critique, but it needs
re-drawing in three places: (i) the limitations section must name the
inherited A&S nominal-imputation positions, not just the WTP exclusion;
(ii) the headline must show 2000-base and 1988-base wedges with equal
prominence until the framing inconsistency is closed; and (iii) at
least one sensitivity must vary the nominal baseline (not just the
deflator), even if only against a single PSZ-style alternative. With
those three changes the framework hangs together. Without them, the
headline numbers are real but the methodological claim of neutrality
does not survive a distributional-accounting referee.
