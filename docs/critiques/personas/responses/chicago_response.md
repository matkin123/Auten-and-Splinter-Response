# Chicago-skeptic critique of the A&S deflator wedge paper

## Objection 1: α is a free knob and the headline is mechanically driven by where you set it
**Severity:** High
**Library entries cited:** 1, 7

**The argument:**
The paper's central quantitative claim — that 10–15% of A&S's bottom-50% real
growth "dissolves" between 1988 and 2019 — is the output of a parameter the
authors themselves describe in `ANCHOR_AUDIT.md` as "a round-number default,
not a directly calibrated value." The two endpoints of the α sensitivity range
are not equivalent inputs into a model; they are two different *theories* of
what commercial healthcare price growth measures. α=0 says KFF employer-
premium growth (≈ 7.3× over 1988–2019) is the price commercial-insured
households pay for healthcare consumption. α=1 says BEA PCE Healthcare growth
(≈ 2.68×) is. Those two series differ by roughly a factor of three over the
window; any wedge result you want lives somewhere in that interval. A&S use a
single PCE deflator precisely to avoid having to take a position on this
unresolved measurement question (Entry 1). The critique resolves it with a
fifty-fifty coin flip and treats the output as a positive finding.

Worse, the paper's sensitivity table does not falsify anything. The headline
range (10–15%) sits *inside* the α=0.3 to α=0.7 band. The reader cannot tell
whether the wedge is identified by the data or by the prior on α. A
methodologically honest version of this exercise would either (a) calibrate α
to an external moment — e.g., HCCI's measured commercial-vs-Medicare price
growth differential for an identifiable bundle of services (Entry 7 documents
that this differential is itself heterogeneous across hospital markets by
factors of 3, which is its own problem) — or (b) report the result as a range
spanning α=0 and α=1 and let the reader see that the "dissolution" of B50
growth ranges from roughly zero to a third depending on which knob you turn.
The current presentation is the worst of both: an unidentified parameter
hidden inside a confident-sounding headline.

**What it would take to address:**
Replace α=0.5 with an externally calibrated value derived from HCCI commercial
price indices for a fixed service bundle, 1988–2019. Report the calibration
target, the implied α, and a standard error. Alternatively, drop the point
estimate entirely and report only the α=0 to α=1 envelope. Either move would
let the reader distinguish data from prior.

**If unaddressed, what's at risk:**
The 10–15% headline. Under α=1 (BEA PCE Healthcare for the commercial leg),
the wedge shrinks materially and the "B50 growth dissolves" framing is no
longer defensible. The paper becomes a sensitivity analysis around an
unidentified parameter rather than a finding.

---

## Objection 2: Group-specific deflators violate the national-accounting consistency that is the entire point of A&S's framework
**Severity:** High
**Library entries cited:** 1, 2

**The argument:**
A&S do not use a single PCE deflator out of laziness. They use it because PCE
is constructed at the aggregate level, on consistent definitions across
categories, with category weights that sum to the aggregate. Deflating each
income group by its own basket re-introduces exactly the kind of
group-specific definitional choice that A&S spent their paper arguing against
in their critique of PSZ (Entry 1). Every cell of the panel — every
(group, year) pair — now contains a free parameter: the assumed payer mix.
The critique paper acknowledges this via its tier system (Tier-B and Tier-C
parameters for payer mix in 1988, 2000, and intermediate years), but the
implication is not faced: a wedge built from a panel of Tier-C parameters is
not measuring anything in the BEA accounts. It is measuring the authors'
assumptions about payer mix.

The deeper problem is that the critique cannot have it both ways. If
group-specific deflators are appropriate for healthcare, they are appropriate
for housing (where rent-vs-own and geographic mix vary by income group at
least as much), for food (where the CPI food-at-home / food-away mix differs
sharply by income), and for durable goods. The critique implicitly asserts
that healthcare is special enough to warrant breaking national-accounting
conventions but does not justify why. CBO, BEA, and the Census P-60 series
all deflate distributional aggregates with single indices for exactly this
reason: once you start group-specific deflation in one category, you have to
do it in all, and you have given up the comparability that made the aggregate
worth computing.

**What it would take to address:**
Either (a) extend the group-specific deflator framework to housing, food,
and durables — and show that the healthcare wedge survives in a fully
consistent system — or (b) provide a positive argument for why healthcare is
the unique category where group-specific deflation is warranted. The latter
cannot just be "payer mix differs sharply by income"; that is true of housing
tenure and food category too.

**If unaddressed, what's at risk:**
The paper's standing as a methodological critique of A&S rather than as a
healthcare-policy essay. A&S can fairly respond: "your wedge is real if and
only if national-accounting consistency is wrong, and you have not made that
case."

---

## Objection 3: The critique's silence on Piketty–Saez–Zucman is a methodological position, not a scope choice
**Severity:** Medium-High
**Library entries cited:** 1, 2

**The argument:**
PSZ (Entry 2) deflates DINA aggregates with a single national price index in
exactly the way A&S do. Medicaid imputations in PSZ enter the bottom of the
distribution at administered prices (or close to them) and are then deflated
by the same aggregate index as commercial-insured consumption higher in the
distribution. If the critique's framework is correct, it implies that PSZ
*understates* bottom-half real growth — because PSZ is deflating
administered-price Medicaid consumption by a generic index that grew faster
than Medicaid prices did. The critique paper has chosen to apply its
framework only to A&S. That choice is not innocent: A&S's headline finding
is that inequality grew less than PSZ said, and the critique paper's headline
walks back some of A&S's walking-back. The political valence of the result is
load-bearing.

A symmetric application would require the authors to publish, in the same
paper, the implied correction to PSZ's bottom-half growth figures using the
same payer-mix decomposition. If that correction makes PSZ look better
(smaller measured inequality growth) by a comparable margin, the framework
is at least internally consistent. If it does not — if the authors find
reasons the symmetric application "doesn't apply" — that is itself the
methodological position the critique should be defending.

**What it would take to address:**
A second results table applying the identical α-parameterized payer-mix
deflator framework to PSZ's distributional aggregates. Same α grid, same
KFF/PCE Healthcare/CPI Medical inputs, same payer-mix anchors. Show the
implied wedge on PSZ. Address whether the framework's directional implication
for PSZ matches the implication for A&S.

**If unaddressed, what's at risk:**
The paper can be characterized as a partisan exercise dressed in
methodological language: applying a free-parameter correction to the
distributional series the authors disagree with, while leaving the series
they agree with untouched.

---

## Objection 4: Commercial premium growth is monopoly rent, and treating it as a price the middle class "pays" makes the distributional framing perverse
**Severity:** High
**Library entries cited:** 7, 1

**The argument:**
Cooper, Craig, Gaynor, Van Reenen (Entry 7) document that commercial
hospital prices for the privately insured vary by a factor of three across
hospital referral regions, are essentially uncorrelated with Medicare prices
for the same procedure, and respond to hospital market concentration rather
than to underlying costs. The clean implication is that the bulk of the
KFF-measured premium growth over 1988–2019 is not the price of healthcare
consumption — it is rent extracted by concentrated hospital systems and
intermediated by insurers. The critique paper's framework treats this rent as
if it were a price the middle-class household "pays for healthcare," and
then concludes that the middle-class household has had less real income
growth than A&S report.

This is a distributional accounting that records the same dollar as
*lost real income* on the household side without recording it as *gained
real income* on the hospital-system / insurer-equity side. In a closed
distributional account, that dollar has to land somewhere: it sits with the
top of the income and wealth distribution as capital income or capital gains.
The critique's headline therefore conflates two distinct phenomena: (a) a
real price distortion that does measure something about household welfare,
and (b) a transfer from middle-class labor income to top-decile capital
income, which is a finding *about top-end inequality*, not about
bottom-vs-middle. By presenting the result as "B50 looks better because Q3
looks worse," the paper accidentally produces evidence for the opposite of
what the framing suggests: it is evidence of capital-to-labor or
labor-to-capital redistribution, not of measurement error in B50 income
growth.

**What it would take to address:**
Decompose the KFF premium growth series into a component matched to Medicare
unit-price growth for the same service mix and a residual. Treat the residual
as a transfer to capital (insurer and hospital-system owners) and route it
through the distribution accordingly. Show that the B50 wedge survives when
the rent component is reclassified. If it does not, retract the
"middle-class real income lost to healthcare" framing and replace it with a
"labor-to-capital transfer via healthcare" framing — which is a different
paper.

**If unaddressed, what's at risk:**
The paper's most rhetorically powerful claim — that "the middle class is
absorbing the cost that makes the B50 trend look misleadingly worse" —
becomes incoherent in a closed distributional account.

---

## Objection 5: The welfare interpretation collapses under quality adjustment
**Severity:** Medium
**Library entries cited:** 4, 5

**The argument:**
Cutler, McClellan, Newhouse, Remler (Entry 4) showed in 1998 that when you
quality-adjust the price of treating a heart attack — by accounting for the
fact that survival rates and post-event quality of life have improved
dramatically — the real price has been *falling*, not rising. The Boskin
Commission (Entry 5) reached a parallel conclusion across the CPI: roughly
1.1 pp/yr of measured CPI growth is unfixed quality-adjustment failure, and
medical care is called out as a particularly bad case. The critique paper's
framework uses BLS CPI Medical Care for the out-of-pocket leg of every
group's deflator and uses KFF premium growth for the commercial leg. Both
series are vulnerable to the Cutler/Boskin critique in roughly the same
direction: they treat nominal price growth as if it were welfare-relevant
real price growth, and ignore that the 2019 dollar of healthcare buys a
qualitatively different (and on most margins much better) service than the
1988 dollar did.

The critique can survive this as a *measurement* exercise — it can claim
"under the same quality-adjustment failure A&S accept, here is the
group-specific wedge" — but it cannot survive as a *welfare* exercise. A Q1
household receiving 2019-vintage Medicaid-financed care is not made worse off
by the fact that the nominal price index for that care has risen, if the care
itself has improved by more. The paper's policy framing (B50 real income
growth has been overstated; bottom-half households have been hurt by this
mismeasurement) requires welfare-relevant deflation, which the framework does
not deliver.

**What it would take to address:**
Add a sensitivity that scales each component deflator by a
quality-adjustment factor drawn from the hedonic-medical-price literature
(Cutler-style for hospital-intensive episodes, Boskin-style for the broad
medical CPI). Show how much of the wedge survives a 1.1 pp/yr quality
correction. If the wedge is robust to it, say so; if it is not, scope the
claim to measurement-of-prices rather than welfare-of-households.

**If unaddressed, what's at risk:**
The policy interpretation of the headline. The paper's likely podcast
framing — "the bottom half hasn't really gained as much as A&S say" — is a
welfare claim. Without quality adjustment, the paper supports only the
weaker claim "nominal healthcare prices have grown unequally by payer." Those
are different findings.

---

## Objection 6: There is no stated falsifying observation
**Severity:** Medium
**Library entries cited:** 1

**The argument:**
A&S's own methodological argument against PSZ is, in part, that PSZ does not
specify what evidence would change their conclusion. The critique paper
inherits the same vulnerability. The headline (10–15% of B50 growth
dissolves) is presented as a robust finding, but the paper does not state
what observation, parameter value, or data revision would make the wedge
vanish. From the α sensitivity, the wedge clearly *could* vanish: at α near
1, with a Cutler-style quality correction, with the PSZ-symmetric
application, with the rent-residual reclassification (Objection 4), the
headline magnitude collapses one way or another. Any one of these would
falsify the claim as stated; the paper engages with none of them as
pre-registered falsification criteria.

**What it would take to address:**
A pre-registered statement of the form: "we will conclude the wedge is not
robust if (a) externally calibrated α implies <5pp, OR (b) PSZ-symmetric
application gives a same-signed wedge of comparable magnitude, OR (c)
hedonic quality correction reduces the wedge by more than half." Then
report against those criteria.

**If unaddressed, what's at risk:**
The paper's standing in academic review. A hostile referee will note that
every fix that would falsify the headline lies inside the paper's own
sensitivity envelope, and the paper has chosen to present the part of that
envelope most favorable to the conclusion.

---

## Summary
The single load-bearing weakness is **Objection 1**: α=0.5 is not a
calibrated parameter, it is a prior, and the entire 10–15% headline lives
inside the sensitivity range that prior generates. Everything else
— the PSZ asymmetry, the monopoly-rent recharacterization, the quality
adjustment — would matter less if α were externally identified from HCCI or
a similar source and the headline survived. As things stand, the paper is a
sensitivity analysis around an unidentified parameter, presented as a
finding. If the authors fix only one thing before submitting this work for
academic review, they should replace α=0.5 with an externally calibrated
value, report the calibration source and its own uncertainty, and let the
wedge be whatever the data says it is — including, if necessary, near zero.
