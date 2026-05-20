# Session H triage — round-2 three-persona adversarial review

**Inputs.** `docs/critiques/personas/round2/responses/replication_response.md`,
`docs/critiques/personas/round2/responses/national_accounts_response.md`,
`docs/critiques/personas/round2/responses/historian_response.md`. Library at
`docs/critiques/literature_library.md` (entries 1–12). Scope guards:
`docs/decisions/0014-account-lens-scope.md`, `docs/decisions/0015-alpha-literature-justification.md`,
Session F user clarifications recorded in `docs/critiques/session_f_defender_round.md` §4.

**What this is.** A unique-objection log from round 2 of the v9 adversarial-review
cycle. Parallels `session_f_triage.md` from round 1. Each row is one distinct
objection (collapsed across personas), with severity-as-raised, severity-as-triaged
after applying the Session F scope clarifications and the kill-or-keep rule, a
classification, a fix path, and a convergence categorization against round 1.

The central question this doc answers, per the round-2 stopping rule in
`docs/critiques/personas/round2/README.md`: did round 2 plateau on the same
methodological surfaces round 1 hit (with new framings), or did it open
structural attack lines round 1 missed? Verdict at the end.

No fixes are implemented in this session — this is triage only. Severity ratings
are mine after applying scope guards and kill-or-keep; they differ from the
personas' own ratings in several places and are flagged where they do.

---

## Persona-objection map (for traceability)

| Persona | Objections in their file |
| --- | --- |
| Replication / data-infrastructure skeptic | R1 (KFF chain Tier-A label without propagated uncertainty), R2 (cubic spline through Tier-C `hs[g,t]` anchors fits itself), R3 (1988-vs-2000/2019 framing inconsistency flagged but not quantified), R4 (Dickman 1988 Q1 is spending share, not enrollee share), R5 (one-at-a-time sensitivity ≠ joint envelope), R6 (B50-as-period vs B50-as-cohort unstated) |
| National-accounts / aggregation referee | N1 (group deflators don't aggregate to BEA PCE Healthcare; residual unreported), N2 (`pce^(1-α)·KFF^α` is not a defensible price-index aggregation), N3 (ADR-0015 α triangulation aggregates across measurement philosophies), N4 (BEA is wrong admin proxy; BEA-vintage choice undocumented), N5 (Cutler in ADR-0015 is category error — different decomposition), N6 (mixing BLS CPI Medical with BEA PCE Healthcare violates source consistency) |
| Long-run quantitative-history skeptic | H1 (5–8 pp is small in the Boskin/Cutler/Gordon reference class), H2 ("X% of B50 growth" is a denominator artifact), H3 (spread-not-level retreat is right posture; CLAUDE.md headline doesn't reflect it), H4 (accumulated scope narrowings leave residual claim narrower than headline), H5 (no pre-registered falsification thresholds), H6 (B50-as-period vs cohort composition shift contaminates wedge), H7 (Cutler-style bias is asymmetric — attacks the spread itself, not just the level) |

---

## Unique objections

### U1 — 1988-vs-2000/2019 framing inconsistency is flagged in an audit footnote but not quantified

**Claim.** ANCHOR_AUDIT.md item 5 and the ⚠️ caveat on the payer-mix table
state plainly that the 1988 Q2/Q3 anchors use a "median worker" framing while
the 2000 and 2019 anchors are POVCAT-level measurements. The audit's own words
call this "the single most important caveat on the v9 headline." A
replication-tradition reader does not accept "bundled with deferred work" as
closure for an inconsistency the authors themselves flag as load-bearing on the
wedge magnitude in a direction they acknowledge biases the headline upward.

**Raised by.** Replication R3 (High). Single persona.

**Library entries cited.** 1, 8.

**Severity as raised.** High.

**Severity as triaged.** **High.** Re-surfaces round-1 O6. Session F deferred
the proposed remediation (ADR-0016 window shift to 2000→2019) pending whether
round 2 would re-hit it. Round 2 hits it directly with a more pointed argument
than round 1 did: "the authors know the bias direction and have chosen not to
bound it." This is a credibility decision a reader will read as one.

**Classification.** Already flagged + Sensitivity to add. The remedy
(ADR-0016) is the same fix Session F deferred.

**Fix path.** ADR-0016 window shift to 2000→2019, costed at ~1 day in
session_f_defender_round.md §6. Public data; existing model output produces the
2000-base view as a sensitivity line already. **≤1 day → do it.**

**If unaddressed, what's at risk.** The Q3 wedge magnitude and through it
the B50 pop-weighted wedge. A hostile referee reads the unquantified caveat
as motivated reasoning on the headline.

---

### U2 — Cubic spline through three estimated `hs[g, t]` anchors fits itself

**Claim.** ANCHOR_AUDIT.md labels `hs[Q3, 1988] = 15.5%` Tier-C "weakest
anchor in the model" and `hs[Q3, 2000] = 18%` Tier-C "cubic-spline-friendly
midpoint." A spline through three estimated points, one selected for spline-
friendliness, is fitting itself plus a smoothness prior — not external data.
The marginal ±5pp sensitivity in ANCHOR_AUDIT.md does not bound the joint
spline + multi-anchor perturbation. Aguiar–Bils (Entry 10) is the relevant
external benchmark for what discipline a consumption-share-by-quintile
construction needs.

**Raised by.** Replication R2 (High). Single persona, but ANCHOR_AUDIT.md is
quoted against itself.

**Library entries cited.** 1, 10.

**Severity as raised.** High.

**Severity as triaged.** **High.** Designed-to-probe surface that round 1
missed. The persona quotes the audit's own self-identification of the
weakest anchor; the methodological move (spline through Tier-C midpoints
chosen for spline-friendliness) is real.

**Classification.** Sensitivity to add.

**Fix path.** Replace the cubic spline with (a) linear interpolation, (b)
step-function at anchor years, (c) cubic spline under ±5pp jitter on each
anchor *jointly*, (d) worst-case anchor-perturbation combination. Report
the resulting wedge in a robustness table. Effort: a few hours; spline
interpolation is factored in the build pipeline. **≤1 day → do it.**

**If unaddressed, what's at risk.** The Q3 wedge level. The persona
estimates the Q3 wedge could move 1.5–2pp under reasonable anchor
perturbations; the +3.8pp Q3 row would then be inside its own uncertainty.

---

### U3 — Dickman 1988 Q1 anchor is a spending share, not an enrollee share

**Claim.** Dickman Exhibit 2's 48.4% is a *household-level spending share*;
dual-eligibles concentrate in Q1 with multiples of working-age low-income
per-capita spending (CMS: 12% of Medicare beneficiaries account for 30% of
Medicare spending). The "typical" Q1 household has admin share considerably
below 48.4%. The wedge framework applies the spending-share figure as if it
characterized the deflator faced by Q1 households, which is the wrong object.

**Raised by.** Replication R4 (Medium-High). Single persona.

**Library entries cited.** 1, 8.

**Severity as raised.** Medium-High (round-1 Distributional D4 had this at Medium).

**Severity as triaged.** **Medium-High.** Re-surfaces round-1 O10 with the
same library grounding and a slightly elevated persona severity. Two
consecutive rounds, two distinct personas, same point. The wedge magnitude
is what's at issue — sign is not in dispute.

**Classification.** Acknowledged limitation + optional Sensitivity.

**Fix path.** Three options in increasing cost (same as round-1 O10):
- Limitations footnote naming spending-vs-enrollee distinction and bias
  direction. ≤1 day.
- Back-of-envelope enrollee-share adjustment from CMS NHE 1988 beneficiary
  cross-tabs. Borderline ≤1 day.
- Full enrollee rebuild from NMES microdata. >1 day (ICPSR).

The first becomes moot under U1's ADR-0016 fix — the 1988 Q1 anchor stops
being load-bearing if the window shifts to 2000→2019. Bundle with U1 in the
do-it list.

**If unaddressed, what's at risk.** Q1 wedge magnitude (~2pp), and through
it the B50 pop-weighted wedge by roughly 1pp. Sign survives.

---

### U4 — One-at-a-time sensitivity sweep does not bound the joint envelope

**Claim.** ANCHOR_AUDIT.md's "robust within α ∈ [0.3, 0.7] and ±5pp on Tier-C
anchors" describes two separate marginal sweeps. The joint sweep — α at lower
bound + 1988 Q1 admin at lower bound + `hs[Q3, t]` at lower bound + linear-
interp instead of spline — is materially wider, and the parameters are
*positively correlated* in the wedge-narrowing direction (a critic who pushes
α down also pushes the 1988 Q1 admin share down). The persona estimates the
joint lower bound on the B50 wedge sits in the +2.5–3.5pp range against the
+5.3pp point estimate, implying the "10–15% of B50 growth dissolves" headline
should read more like 6–18% under an honest joint envelope.

**Raised by.** Replication R5 (High). Single persona but a methodologically
clean construction.

**Library entries cited.** 1.

**Severity as raised.** High.

**Severity as triaged.** **High.** Designed-to-probe surface that round 1
missed. The "robust within bounds" language in ANCHOR_AUDIT.md is currently
the marginal envelope sold as a confidence statement. The persona is right
that this is a separable concern from any individual anchor's level.

**Classification.** Sensitivity to add.

**Fix path.** Joint sensitivity table over {α ∈ [0.3, 0.5, 0.7]} × {1988 Q1
admin ∈ [0.40, 0.50, 0.62]} × {`hs[Q3]` shifted ±2pp} × {spline vs linear}.
Report 5th/50th/95th of resulting wedge distribution as the headline
interval. Effort: a couple of hours; each axis is parameterized in the build.
**≤1 day → do it.** Verification: persona's "+2.5–3.5pp joint lower bound"
estimate needs the actual sweep before entering any writeup.

**If unaddressed, what's at risk.** The headline interval's numerical
specificity. Directional claim survives; "10–15% dissolves" needs to be
restated under a defensible envelope construction. Disciplines U13's
magnitude framing once an honest envelope exists.

---

### U5 — KFF 1988–1998 chain is labelled Tier-A but is a multi-link chain with no propagated uncertainty

**Claim.** ADR-0012's KFF backward chain combines five KFF-published annual
rates with six CMS NHE Table 21 per-enrollee PHI growth segments; the
implied segment scaling factors run 0.71 to 1.22. The cumulative ×7.3
1988→2019 figure has no error band. A replication tradition (Entry 1)
Monte-Carlos the chain: treat KFF benchmark rates as Normal with SE from
HIAA/KPMG sample sizes; treat NHEA segments as having SF uncertainty drawn
from the empirical spread of observed SFs. The 90% interval on chain[1988]
back-propagates to a ×6.5–8.0 interval on the ×7.3 cumulative. Tier-A
labelling conflates link-by-link source provenance with cumulative-product
uncertainty.

**Raised by.** Replication R1 (High). Single persona; the back-cast KFF
chain was a designed-to-probe surface (round-2 README explicitly lists it).

**Library entries cited.** 1, 6.

**Severity as raised.** High.

**Severity as triaged.** **Medium-High.** Designed-to-probe surface round 1
missed. The persona's narrow technical point is correct — the cumulative
figure carries no uncertainty band. But the *load-bearing* construction in
the wedge is the price *spread* between KFF, BEA, and CPI Medical, and a
×6.5–8.0 interval on KFF still produces a spread that drives the headline.
Triaged down from the persona's High because (a) the headline survives the
persona's own implied interval, (b) ADR-0016 window shift (U1 do-it) drops
the load-bearing portion of the chain anyway. The persona's specific
chain[1988] $2,500–$3,200 / ×6.5–8.0 interval is **needs verification**
before entering any writeup.

**Classification.** Acknowledged limitation; conditional Sensitivity if
the kill-or-keep budget admits.

**Fix path.** Half-day Monte-Carlo over the chain links per the persona's
construction; report ×7.3 as a point estimate with a 90% interval. **≤1
day → optional do-it if budget permits.** Lower-priority than U1, U2, U4
because it does not change the structural argument.

**If unaddressed, what's at risk.** The "settled" framing of the ×7.3
cumulative under the Tier-A label. Headline survives the persona's own
implied lower-tail; the rhetorical claim of point-estimate precision does
not.

---

### U6 — B50-as-period vs B50-as-cohort is unstated; composition shift contaminates the wedge mechanism

**Claim.** The wedge framework applies Q1/Q2/Q3 payer-mix anchors at each
year (1988, 2000, 2019) and treats the resulting series as the deflator
faced by households in each group over the window. But A&S's B50 in 2019
contains different households than 1988 — aging (more dual-eligibles),
ACA Medicaid expansion (a step in admin share starting 2014), smaller
households, labor-force participation shifts. Spread measurement requires
the groups being compared to be the same object across time. The wedge
attributes to deflator-choice some part of what is actually composition-
of-the-bottom-quintile shifting under the analyst's feet. Aguiar–Bils
(Entry 10) is the canonical methodological cite.

**Raised by.** Replication R6 (Medium) + Historian H6 (Medium-High). Two
personas, two independent framings of the same point.

**Library entries cited.** 1, 10 (R6); 1, 12 (H6).

**Severity as raised.** Medium / Medium-High.

**Severity as triaged.** **Medium-High.** Two-persona convergence on a
designed-to-probe surface that round 1 missed. The narrow data-construction
stakes are small (both B50-as-period and B50-as-cohort show admin-share
growth in the lower tail), but the *framing* stakes are not trivial —
the paper is silent on which object it measures.

**Classification.** Acknowledged limitation + methodology paragraph.

**Fix path.** Replication R6's path: a methodology-section paragraph stating
"We compute B50-as-period. The deflator series characterizes the average
price exposure of households occupying the bottom half of the distribution
in each year, not the price exposure of any fixed cohort tracked across
the window. The cohort analogue would require a longitudinal payer-mix
series at the household level (constructible from PSID + HCRIS, out of
scope for this paper)." Effort: an hour. **≤1 day → fold into writeup.**

Historian H6's harder request (Shapley/Oaxaca composition-vs-deflator
decomposition for Q1) is >1 day and is a different paper. Acknowledged
limitation.

**If unaddressed, what's at risk.** A hostile referee uses the silence as
an opening for a broader "this paper hasn't been careful about what its
wedge measures" critique. Framing risk, not numerical risk.

---

### U7 — Group-specific deflators do not aggregate to BEA PCE Healthcare; the unreported residual is the framework's largest implicit claim

**Claim.** Any framework that takes BEA PCE Healthcare as an input and
builds group-specific deflators on top owes the reader the aggregation
identity. Pop-weighting Q1…Q5 group deflators yields a national healthcare
price index. By inspection, that index runs above BEA PCE Healthcare's
×2.68 (because every group except pure-Medicaid Q1 has commercial exposure
through KFF^α). The residual is non-zero, not addressed in the ADRs, not
reported in the audit. A national-accounts reader concludes the framework
is *implicitly* asserting BEA's published aggregate mismeasures
healthcare-sector price growth — a bigger claim than the wedge, and one
that requires engaging the BEA reconciliation literature (Entries 6, 11).

**Raised by.** National-accounts N1 (High). Single persona.

**Library entries cited.** 1, 6, 11.

**Severity as raised.** High.

**Severity as triaged.** **Medium-High.** Designed-to-probe surface (round
2 README explicitly lists aggregation-identity check). Distinct from
round-1 O7 — which was the program-wide "why healthcare and not housing/
food" challenge that the user scoped out. N1's challenge is the *internal*
consistency question, not the program-wide one, and is therefore not
out-of-scope under the Session F clarifications. A defensible response
exists ("the framework constructs group-specific baskets reflecting
payer-mix heterogeneity; the implied aggregate is not the BEA NIPA
aggregate by construction, and the framework is explicit about which object
it computes") but currently is not stated.

**Classification.** Sensitivity to add + methodology paragraph.

**Fix path.** Compute the population-weighted aggregate of Q1…Q5 group
deflators; compare to BEA PCE Healthcare cumulative growth 1988→2019;
report the residual in pp/yr. Then either (a) cite the aggregation theorem
that closes the residual, or (b) state plainly that the framework's
implied national index is not BEA's published index and explain why
(payer-mix-weighted aggregation differs from BEA's NIPA construction).
Effort: a few hours of computation + a methodology paragraph. **≤1 day
→ do it.**

**If unaddressed, what's at risk.** A national-accounts referee can read
the headline as an implicit critique of BEA's aggregate that the paper has
not defended. The narrowness of the deflator-only critique blurs.

---

### U8 — `pce^(1-α)·KFF^α` is not a defensible price-index aggregation; α has no aggregation-theoretic home

**Claim.** Price-index theory has a small number of functional forms
(Laspeyres, Paasche, Fisher, Törnqvist, Sato-Vartia, Marshall-Edgeworth)
each of which is the unique solution to an aggregation problem with stated
axioms. The geometric blend `pce^(1-α)·KFF^α` with arbitrary α is none of
these. ADR-0015 calibrates α but does not derive the functional form. The
two inputs do not measure the same object — BEA PCE Healthcare is a
constructed national-accounts deflator; KFF EHBS is an employer-survey
nominal expenditure series. Geometric-blending a price index with a nominal
expenditure series is the kind of move that fails NIPA referee review on
first reading.

**Raised by.** National-accounts N2 (High). Single persona.

**Library entries cited.** 1, 11.

**Severity as raised.** High.

**Severity as triaged.** **Medium-High.** Designed-to-probe surface (round-2
README lists geometric-blend functional form). The persona's deeper point
about the inputs not measuring the same object is genuinely strong; the
narrower functional-form complaint is partially deflected by α's role being
exactly a decomposition parameter, but the *axiomatic* defense the persona
demands is currently missing. Triaged down from High because ADR-0015's
literature triangulation does provide a calibration for α; the missing
piece is the functional-form derivation, which is documentation rather
than a magnitude change. Closely related to U9.

**Classification.** Acknowledged limitation; possible ADR addendum.

**Fix path.** Two options. (a) ADR-0003 §addendum: defend the geometric
form as a log-linear interpolation between two limiting price indices,
acknowledge it is not a Sato-Vartia or Törnqvist derivation, and locate
the choice in the broader literature on price-index blends (Hill & Hill
2003; Diewert 1976). Effort: ≤1 day, no model change. (b) Rebuild the
blend as Sato-Vartia or Törnqvist with derived expenditure-share weights.
Effort: >1 day, model change, new ADR. Per kill-or-keep, **(a) only.**

**If unaddressed, what's at risk.** The blend formula has no aggregation-
theoretic citation; α sensitivity is a sweep over a parameter "the paper
has introduced" rather than a literature-disciplined object. ADR-0015's
α calibration is a partial defense; the functional form remains an
attackable gap.

---

### U9 — ADR-0015's α triangulation aggregates across measurement philosophies, not within a single measurement object

**Claim.** ADR-0015 §2 triangulates α = 0.5 from HCCI (~0.7 within-payer
ESI price share), Sheiner-Malinovskaya / Hall-Jones (~0.6–0.7 cross-payer
aggregate price share), Cutler-McClellan / Cutler-Rosen-Vijan (quality-
adjustment lower bound), and Cooper-Craig-Gaynor-Van Reenen (existence of
the price gap, cross-sectional). These are four estimates of four different
objects. HCCI is within-payer; Sheiner-Malinovskaya is cross-payer; Cooper
is cross-sectional; Cutler is a re-definition of the measurement object.
Averaging across these to a midpoint is not triangulation; it is an
unstated re-definition of what α is supposed to identify. ADR-0015 §3
itself acknowledges HCCI's price share is non-stationary even within HCCI.

**Raised by.** National-accounts N3 (High). Historian H7 hits a related
but distinct angle (asymmetric bias on spread — U18). The shared
substantive claim about ADR-0015 is N3's.

**Library entries cited.** 1, 4, 7.

**Severity as raised.** High.

**Severity as triaged.** **High.** Re-surfaces round-1 O2-residual flagged
in session_f_defender_round.md §5 as "the literature triangulation behind α
(O2 residual) — if a Session H persona attacks the triangulation directly,
the time-varying α(t) refusal in ADR-0015 §3 should be reconsidered." N3
does exactly that attack. ADR-0015's defense is the surviving defense from
Session F; round 2 finds the citation pattern unstable.

**Classification.** Sensitivity to add (or ADR-0015 §2 revision).

**Fix path.** Revise ADR-0015 §2 to (a) name the object α is intended to
identify ("the fraction of cumulative KFF EHBS family-premium growth
1989–2019 attributable to negotiated unit-price change for fixed service-
mix and risk pool in the ESI population"), (b) calibrate against HCCI as
the primary anchor with the Aizcorbe-Liebman SCB chain as the BEA-side
comparator, (c) move Cooper and Cutler to "consistent with" / "implications
for limitations" rather than triangulation anchors. Persona's specific
HCCI-vs-Sheiner-vs-Cooper measurement-object distinctions are **needs
verification** before they enter the ADR revision — the claim that HCCI is
within-payer while Sheiner-Malinovskaya is cross-payer is plausible but
specific to the papers' framings. **≤1 day → do it; high leverage on the
α defense.** Reconsider time-varying α(t) refusal per the Session F note.

**If unaddressed, what's at risk.** ADR-0015 reverts from "literature-
anchored midpoint" to "free parameter." The headline becomes a sensitivity
result over a parameter the paper has not disciplined.

---

### U10 — BEA PCE Healthcare is the wrong admin-price proxy; BEA-vintage choice is itself an undocumented free parameter

**Claim.** BEA publishes a disease-based experimental healthcare price
index because the standard PCE Healthcare deflator is known to be biased
upward on input-substitution grounds (Aizcorbe-Nestoriak; Dunn-Liebman-
Shapiro, Entry 11). The critique paper uses the standard series as the
*administered* proxy and claims this is the conservative choice. But
conservative relative to *which* BEA alternative? The disease-based
experimental series runs 0.5–1.0 pp/yr slower — a 16–35% gap at the
cumulative-multiplier level over 31 years, larger than the headline
wedge. The right administered-price proxy is not BEA PCE Healthcare at
all — it is a direct CMS Medicare PFS / IPPS market basket + Medicaid FFS
composite, with BEA used only as a cross-check.

**Raised by.** National-accounts N4 (Medium-High). Round-1 Health-econ H5
raised the underlying point; N4 adds the BEA-vintage-as-free-parameter
escalation.

**Library entries cited.** 6, 11.

**Severity as raised.** Medium-High.

**Severity as triaged.** **Medium.** Re-surfaces round-1 O11 with the
BEA-vintage escalation. The kill-or-keep verdict from O11 stands: persona
itself notes the existing proxy is in the conservative direction (the
disease-based alternative would *widen* the wedge). The N4 escalation
matters for the precision claim but not for the sign or magnitude of the
critique.

**Classification.** Acknowledged limitation.

**Fix path.** Per round-1 O11, this is >1 day (rebuild from PFS/IPPS/
Medicaid FFS series); deferred to limitations. N4's specific addition is
a sentence in the limitations: "The standard BEA PCE Healthcare deflator
is chosen as the administered proxy. BEA's experimental disease-based
index would shift the cumulative administered-side growth downward by
roughly 16–35% over 1988–2019, widening rather than narrowing the wedge
reported here; our choice is therefore conservative in the direction of
the critique." Effort: an hour. **Fold into writeup limitations.**

**If unaddressed, what's at risk.** Magnitudes only; sign and direction
survive. Risk is presentational.

---

### U11 — Cutler in ADR-0015 is a category error: Cutler measures a different decomposition than α is identifying

**Claim.** ADR-0015 §2 lists Cutler-McClellan (2001) / Cutler-Rosen-Vijan
(2006) as a "quality-adjustment lower bound" pulling α downward. This is
a category error. Cutler's project (Entry 4 and downstream literature 6,
11) re-defines what the medical-care price index *should measure* — the
cost of treating a disease episode with constant quality, rather than the
cost of service-input bundles. Cutler does not propose a parameter α can
inherit. HCCI's α decomposes input-side measured premium growth into
input-side price vs input-side non-price; Cutler decomposes input-side
prices into welfare-COL vs quality-adjusted "consumption gain." These are
two decompositions of two different objects. Averaging across them to a
midpoint is conflation.

**Raised by.** National-accounts N5 (Medium-High). Unprompted — the round-2
brief did not steer toward an internal-logic critique of ADR-0015 §2.

**Library entries cited.** 4, 6, 11.

**Severity as raised.** Medium-High.

**Severity as triaged.** **Medium-High.** Unprompted, library-grounded,
internally consistent with the project's own writeup-disease-based-deflators
memory (which says Cutler/Aizcorbe-Nestoriak should be acknowledged in
limitations, not engaged with as a model change). ADR-0015 §2 currently
engages Cutler as a calibration anchor for α — in direct tension with the
memory. The two postures cannot both be right.

**Classification.** Sensitivity to add (ADR-0015 §2 revision). Bundles
naturally with U9.

**Fix path.** Drop Cutler from the α triangulation in ADR-0015 §2. The
midpoint defense then rests on HCCI primarily, Sheiner-Malinovskaya as
secondary, Cooper as supporting. The Cutler citation moves to writeup
limitations per the existing memory entry. *Direction of the change:*
removing Cutler tilts the natural midpoint *upward* from 0.5 toward
0.6–0.7, which would *widen* the wedge — conservative in the direction of
the critique. Effort: ≤1 day; documentation only. **Bundle with U9.**

**If unaddressed, what's at risk.** ADR-0015 has an internal inconsistency
with the writeup-disease-based-deflators memory that a careful reviewer
will surface. The α calibration loses one of its four pillars under
direct attack.

---

### U12 — Mixing BLS CPI Medical with BEA PCE Healthcare inside a single basket violates national-accounts source consistency

**Claim.** Each group basket combines admin proxy (BEA PCE Healthcare),
commercial blend (BEA × KFF), and OOP proxy (BLS CPI Medical). The OOP
component is BLS-sourced; the rest is BEA-sourced. The BLS/BEA methodology
gap (×3.60 vs ×2.68 cumulative — a 35% multiplier-level difference) is
non-trivial, and a meaningful share is the construction-philosophy
difference rather than a real OOP-vs-administered price differential. The
critique paper inherits the BLS-vs-BEA gap as if it were a payer-mix
differential.

**Raised by.** National-accounts N6 (Medium). Unprompted; not in the
round-2 designed-to-probe list.

**Library entries cited.** 1, 11.

**Severity as raised.** Medium.

**Severity as triaged.** **Low-Medium.** Real conceptual point but
quantitatively small for the headline. OOP payer-share is the smallest
component of every group basket; the BLS/BEA mix bleeds through only on
the Q1 and Q2 OOP shares, which are themselves small. The conventional
choice of CPI Medical for the OOP component is widely used and defensible
on grounds the persona itself anticipates (OOP spending is dominated by
consumer-purchased goods where BLS retail-survey methodology fits).

**Classification.** Acknowledged limitation.

**Fix path.** A sentence in writeup methodology defending CPI Medical for
the OOP component on retail-survey grounds, and an alternative-OOP-source
sensitivity row (rebuild OOP from PCE Healthcare detail tables). The
sensitivity row is borderline ≤1 day but lower-leverage than other do-it
candidates. **Fold into writeup methodology.**

**If unaddressed, what's at risk.** A small attribution muddle. Headline
does not collapse; rhetorical positioning weakens slightly.

---

### U13 — 5–8 pp / 0.17–0.27 pp/yr is small in the historian's reference class; headline rhetoric does not own that

**Claim.** Convert the wedge to annual-rate units: 5–8 pp over 31 years is
0.17–0.27 pp/yr. The Boskin Commission aggregate CPI bias was ~1.1 pp/yr
(Entry 5); the per-component medical-care bias was ~2.5 pp/yr; Cutler's
heart-attack COL ran ~3 pp/yr slower than medical CPI (Entry 4); Gordon
(Entry 12) treats sustained 1 pp/yr deflator differences as routine. A
0.2 pp/yr cross-group spread is, in this class, a small effect. The
headline "10–15% of B50 growth dissolves" is a small effect dressed in
rhetorically large clothing.

**Raised by.** Historian H1 (High). Single persona.

**Library entries cited.** 4, 5, 12.

**Severity as raised.** High.

**Severity as triaged.** **Medium-High.** Designed-to-probe surface
(magnitude prior). The persona's quantitative comparison is correct
arithmetically; the conclusion is interpretive. The right response is
narrative-discipline (per the memory): own the magnitude honestly,
state direction-of-bias of every data choice, and let the headline match
the residual claim. This is not a model change; it is a writeup posture.
Persona's specific pp/yr magnitudes for Boskin-medical (~2.5 pp/yr) and
Cutler (~3 pp/yr) are **needs verification** before entering writeup.

**Classification.** Acknowledged limitation + writeup-stage framing.

**Fix path.** Writeup "magnitudes" section that (i) reports the wedge in
pp/yr alongside cumulative terms, (ii) tabulates Boskin aggregate /
Boskin-medical / Cutler / Aizcorbe-Nestoriak / Gordon estimates in pp/yr,
(iii) states explicitly whether the reported wedge is point estimate,
floor, or ceiling, (iv) names the direction of every data choice. Effort:
≤1 day; writeup-stage. **Fold into writeup.**

**If unaddressed, what's at risk.** A historian-prior referee dismisses
the headline as small-effect rhetoric. The Capitalisn't pitch in
CLAUDE.md needs the writeup posture to hold.

---

### U14 — "X% of B50 growth dissolves" is a denominator artifact, not a wedge measurement

**Claim.** The percentage figure depends on the chosen denominator. A&S's
B50 real growth 1988→2019 is ~57 pp; 5/57 ≈ 9%, 8/57 ≈ 14%. Run the same
wedge against the 2000→2019 window — which CLAUDE.md already reports —
and the Q1 figure rises from +7.4pp / 13% to +3.4pp / 15%: the wedge in
pp terms *shrank* by more than half but the percentage *rose*, because
the denominator shrank faster. A Gordon-prior reader (Entry 12) flags
this. The methodological move round 1 did not press becomes load-bearing
once the percentage is in the headline.

**Raised by.** Historian H2 (High). Single persona.

**Library entries cited.** 1, 12.

**Severity as raised.** High.

**Severity as triaged.** **High.** Designed-to-probe surface (denominator
brittleness). The arithmetic is in CLAUDE.md's own table. The narrative-
discipline memory applies directly: don't preserve the percentage figure
across window choices without stating which window is the headline.

**Classification.** Sensitivity to add + writeup-stage pre-registration.

**Fix path.** Methodology paragraph pre-registering the headline window
(1988→2019, or 2000→2019 after U1's ADR-0016 shift) with stated rationale.
Add a chart plotting the wedge percentage as a function of base-year
choice (1988, 1990, 1995, 2000, 2005, 2010) so the reader sees the
denominator dependence. Effort: ≤1 day; the chart is reuse of existing
model output. **Bundled with U1's ADR-0016 work — the window pre-
registration is the same decision.**

**If unaddressed, what's at risk.** The percentage figure is read as
"the analyst picked the denominator that made the number look biggest."
The percentage becomes inadmissible.

---

### U15 — CLAUDE.md headline is level-framed; the spread-not-level retreat is invisible externally

**Claim.** The writeup-disease-based-deflators memory says lead with spread
framing, avoid level framing. CLAUDE.md's headline result table is level-
framed ("10% of A&S B50 growth dissolved"). The audience (Capitalisn't,
per CLAUDE.md) is being sold a level claim, not a spread claim. A Cutler-
prior reader reads CLAUDE.md and asks: which paper is this — the
methodology paper the memory describes (cross-group deflator heterogeneity)
or the magnitude paper the table describes (real-growth correction)?
These are different papers; the first survives Cutler review, the second
does not.

**Raised by.** Historian H3 (High). Single persona.

**Library entries cited.** 4, 12.

**Severity as raised.** High.

**Severity as triaged.** **Medium-High.** Re-surfaces round-1 O5 in a
sharper form: not "does the level claim survive Cutler" (Session F
deferred to writeup limitations), but "is the writeup posture you have
already committed to actually reflected in the headline?" The memory and
CLAUDE.md are in tension; a careful reader notices.

**Classification.** Writeup-stage framing change.

**Fix path.** Refresh CLAUDE.md's "Headline result" table to lead with
cross-group deflator-growth differentials (Q1 deflator grew X pp/yr
faster than Q3 deflator), with the B50 real-growth shift as a derived
secondary statistic. Effort: ≤1 day; output / narrative. **Bundled with
U13's "magnitudes" section into a single writeup posture pass.**

**If unaddressed, what's at risk.** The project presents externally as a
level paper and gets judged as one. The spread retreat (methodologically
sound) doesn't get credit because the headline didn't make it.

---

### U16 — Accumulated scope narrowings leave the residual claim narrower than the headline implies

**Claim.** Session F closed as out-of-scope or limitations: PSZ-symmetric
application, employer-premium imputation, tax-unit choice, retained
corporate income, WTP literature, NIPA-program-wide deflator critique,
extension to other PCE categories. Cumulatively, the residual positive
claim is: "Conditional on A&S nominals, conditional on spread-not-level
framing, conditional on a payer-mix-only mechanism, conditional on
fixed-quintile B50 cross-section, conditional on the 1988→2019 window,
the basket-weighted deflator spread implies a B50 wedge of 5–8 pp." That
is a five-conditional positive claim — much narrower than what the
CLAUDE.md headline implies.

**Raised by.** Historian H4 (High). Single persona.

**Library entries cited.** 1, 12.

**Severity as raised.** High.

**Severity as triaged.** **Medium-High.** Designed-to-probe surface
(accumulated-scope-narrowing residual). The persona is making a
narrative-discipline point in the same direction as the
narrative-discipline memory. The fix is to own the conditionals
explicitly in the writeup.

**Classification.** Writeup-stage framing change.

**Fix path.** Writeup intro paragraph that states the five conditionals
explicitly. Sidebar "out of scope" box listing what the paper does not
claim (PSZ symmetry, NIPA-wide, employer premium, welfare). Effort: ≤1
day. **Bundle with U13/U15 into a writeup posture pass.**

**If unaddressed, what's at risk.** A referee reads the headline as the
broader measurement claim and rejects on grounds the broader claim is
not defended. The project's audience-calibrated framing makes this
worse, not better.

---

### U17 — No pre-registered falsification thresholds, and they must be set before the chart-building session

**Claim.** What observation, parameter value, or data revision would
falsify the wedge? The thresholds need to be on paper before the next
chart is drawn. Specifically: if externally calibrated α implies B50
wedge <2 pp, is the headline retracted? If a methodology-matched 1988
anchor implies B50 wedge <3 pp, retracted? If the joint sensitivity
envelope crosses zero, retracted? Round-1 Chicago C6 raised this at
Medium severity; for a magnitude-prior historian this is High because the
narrative-discipline memory is operational only if criteria precede
results.

**Raised by.** Historian H5 (High). Round-1 Chicago C6 had this at Medium.

**Library entries cited.** 1, 12.

**Severity as raised.** High (persona elevates from O8 round-1 Medium).

**Severity as triaged.** **Medium-High.** Re-surfaces round-1 O8 with an
elevated severity argument the persona makes well: ex post threshold-
setting is the principal failure mode of narrative-discipline work, and
the project's commitment to that discipline (via the memory) is
verifiable only with ex ante thresholds.

**Classification.** Writeup-stage pre-registration.

**Fix path.** Half-page bulleted pre-registration document committed
before Session I/J chart-building work. Specifies (i) which sensitivity
parameter is primary, (ii) what envelope width triggers retraction of
the percentage framing, (iii) what envelope width triggers retreat from
level to spread framing, (iv) what envelope width triggers retreat from
the wedge framing entirely. Effort: ≤1 day. **Fold into writeup pre-
work, before Session I/J.**

**If unaddressed, what's at risk.** The narrative-discipline commitment
is unverifiable. A skeptical referee assumes ex post threshold-setting.

---

### U18 — Cutler-style input-side bias is asymmetric: it attacks the spread itself, not just the level

**Claim.** The Session F spread-not-level retreat assumed symmetric input-
side bias across payer types. Wrong direction: the administered side
(BEA PCE Healthcare for Medicare/Medicaid) is roughly correctly measured
by input-side methods because Medicare/Medicaid fee schedules drive
input-side prices closely. The commercial side (KFF premium growth) is
wildly overstated by input-side methods because it embeds utilization,
benefit design, risk-pool drift, admin load, monopoly rents. Cutler-style
hedonic adjustment hits commercial harder than administered. The spread
itself shrinks under hedonic adjustment, even after the α=0.5 blending.
α=0.5 does not save it because α blends a biased-up commercial index with
a less-biased administered index — it does not *correct* the commercial
bias.

**Raised by.** Historian H7 (Medium-High). Unprompted — round-2 brief did
not steer here. (The brief targeted magnitude prior; H7 escalates from
magnitude critique into a structural defense critique.)

**Library entries cited.** 4, 12.

**Severity as raised.** Medium-High.

**Severity as triaged.** **Medium-High.** Unprompted, library-grounded,
structural. The hardest of the three unprompted lines because it attacks
the defense (spread framing) rather than the headline (level framing).
However, the project's response per the writeup-disease-based-deflators
memory already acknowledges input-side measurement is one of two
philosophies and does not engage hedonic adjustment as a model change.
H7's asymmetry claim is a sharpening of the limitations posture, not a
rebuttal of it. The persona's specific magnitude claim — that the
disease-based experimental BEA index runs materially below √(KFF × PCE)
≈ ×4.50 — is **needs verification** before entering any writeup.

**Classification.** Acknowledged limitation; one careful sentence in
writeup limitations.

**Fix path.** Sentence in writeup limitations: "The spread framing
assumes symmetric input-side measurement bias across payer types. The
disease-based literature suggests this assumption is contested:
input-side bias may be asymmetric (larger on the commercial side), in
which case an honest hedonic adjustment would shrink the spread. The
project does not engage hedonic adjustment as a model change (consistent
with the account-lens scope, ADR-0014, and the writeup-disease-based-
deflators handling guide). The α decomposition treats the non-price
components of KFF growth (utilization, benefit design, risk-pool drift,
admin load) but not the welfare-COL adjustment Cutler and Aizcorbe-
Nestoriak would apply to the residual." Effort: an hour. **Fold into
writeup limitations.**

**If unaddressed, what's at risk.** A Cutler-prior referee follows H7's
argument one step beyond Session F's defender round and finds the spread
defense unstateable. The writeup-disease-based-deflators memory's
"acknowledge in limitations" posture works only if it is actually written
into the limitations.

---

## Convergence section — the central test of round 2

Round-2 personas were briefed to attack from genuinely different surfaces
than round 1 (`docs/critiques/personas/round2/README.md`). The convergence
test: do round-2 objections converge with round-1 surviving items (signal:
real), exercise the designed-to-probe surfaces (signal: round-2 design
worked), or open unprompted lines (signal: round 1 missed structural
exposure)?

### Re-surfaces round-1 surviving items (strong "this is real" signal)

The round-1 surviving items going into Session H were listed in
session_f_defender_round.md §5 as: O5 (writeup), O6/O10 (deferred window
question), O2-residual (literature defense), O8 (writeup), O11 (writeup).
Round 2 hit:

- **U1 (Replication R3) ↔ round-1 O6.** Framing inconsistency in 1988 vs
  2000/2019 payer-mix anchors. Two consecutive rounds, two distinct
  personas, same finding. Plus elevated argument: round 2 quotes the
  audit against itself.
- **U3 (Replication R4) ↔ round-1 O10.** Dickman spending-share vs
  enrollee-share. Two consecutive rounds, slightly elevated round-2
  severity. Same library entry.
- **U9 (National-accounts N3, partial Historian H7) ↔ round-1 O2-residual.**
  The literature triangulation behind α in ADR-0015. Session F flagged
  this as the surviving open concern. N3 attacks the triangulation
  citation pattern; H7 sharpens on the asymmetric-bias side.
- **U10 (National-accounts N4) ↔ round-1 O11.** BEA admin-proxy choice.
  N4 escalates from O11 by adding the BEA-vintage-as-undocumented-free-
  parameter argument.
- **U15 (Historian H3) ↔ round-1 O5 + writeup posture.** Spread-not-level
  retreat is invisible externally. The memory entry from Session F is in
  tension with CLAUDE.md's headline; H3 makes the tension explicit.
- **U17 (Historian H5) ↔ round-1 O8.** Pre-registered falsification.
  Round 2 elevates from Medium to High and gives a clean magnitude-prior
  argument for why writeup-stage matters.

**Six of the eighteen unique round-2 objections re-surface round-1
surviving items.** Multi-persona / cross-round convergence on these
items confirms they are real structural exposure, not artifacts of
round-1 persona framing.

### Surface round 1 missed that round 2 was designed to probe (intended outcome)

The round-2 README listed designed-to-probe surfaces: Tier-C `hs[g,t]`
anchors, KFF 1989–1998 backward chain, B50-as-cohort vs B50-as-period,
joint-vs-marginal sensitivity, aggregation-identity check, geometric-blend
functional form, magnitude prior, denominator brittleness, accumulated-
scope-narrowing residual claim.

Round 2 hit *all nine*:

- **U2 (Replication R2)** — Tier-C `hs[g,t]` anchors + cubic-spline-fits-
  itself.
- **U5 (Replication R1)** — KFF 1989–1998 backward chain + Tier-A
  labelling without propagated uncertainty.
- **U6 (Replication R6 + Historian H6)** — B50-as-period vs cohort.
  Two-persona hit.
- **U4 (Replication R5)** — Joint sensitivity envelope wider than
  marginal sweeps.
- **U7 (National-accounts N1)** — Aggregation identity: do group
  deflators sum to BEA PCE Healthcare?
- **U8 (National-accounts N2)** — Geometric-blend functional form has no
  aggregation-theoretic home.
- **U13 (Historian H1)** — Magnitude prior: 0.17–0.27 pp/yr is small in
  Boskin/Cutler/Gordon class.
- **U14 (Historian H2)** — Denominator artifact: percentage figure
  depends on window choice.
- **U16 (Historian H4)** — Accumulated scope narrowings leave residual
  claim narrower than headline.

**Nine of the eighteen unique objections lit on the designed-to-probe
surfaces.** The round-2 brief design worked: the surfaces round 1 left
underexamined are exposed when probed.

### Surface round 1 missed that round 2 surfaces unprompted

Three round-2 objections were not steered by the persona briefs and were
not in round 1's stopping-rule list of "round-1 might miss":

- **U11 (National-accounts N5)** — Cutler in ADR-0015 §2 is a category
  error. Attacks ADR-0015's internal logic. The round-2 brief targeted
  α-triangulation rigor across heterogeneous measurement objects (which
  partially anticipates this), but the specific "Cutler measures a
  different decomposition" finding is unprompted within that surface.
  Documentation fix; not structural.
- **U12 (National-accounts N6)** — BLS/BEA source-mixing in basket.
  Unprompted. Real conceptual point, quantitatively small.
  Documentation/limitations.
- **U18 (Historian H7)** — Asymmetric input-side bias attacks the spread
  itself. Unprompted; the round-2 brief targeted magnitude prior and
  headline rhetoric, not the structural defense. The hardest of the
  three because it attacks the project's *defense* (spread framing)
  rather than the *headline* (level framing).

**Three of the eighteen unique objections are unprompted.** Of these,
U11 and U12 are documentation-grade; U18 is structural-adjacent but the
project's response (writeup-disease-based-deflators memory) already
calibrates the limitations posture H7 demands. None is a "round 1 missed
load-bearing exposure round 2 has revealed" finding in the sense the
stopping rule worries about.

---

## Stopping-rule check

Per `docs/critiques/personas/round2/README.md`:

> - Converging → writeup-stage work can begin (Sessions I/J).
> - Round 1 missed things → round 3 is warranted.
> - The judgment call: did round 2 plateau on the same surfaces with new
>   framings, or did it open new structural attack lines?

**Verdict: Converging. Writeup-stage work can begin.**

The case in three parts:

1. **The designed-to-probe surfaces all lit up (9/9).** Round 2's brief
   design successfully exercised the surfaces round 1's stopping-rule check
   anticipated. The model has documented exposure on these surfaces;
   round 2 confirmed it. Most of these exposures have ≤1-day fix paths
   on public data — they are addressable, not structural.

2. **The round-1 surviving items re-surfaced (6/6).** Round 2 hit every
   open concern Session F listed as surviving into Session H, and hit
   most with elevated arguments. This is the convergence signal — the
   model's known exposure is real, not an artifact of round-1 framing.

3. **The unprompted bucket is small and not load-bearing.** Only three
   round-2 objections come from outside the briefed surfaces and the
   round-1 surviving list. U11 (Cutler in ADR-0015) is documentation.
   U12 (BLS/BEA mix) is documentation. U18 (asymmetric bias on spread)
   is structural-adjacent but the project's existing writeup-disease-
   based-deflators memory already calibrates the limitations response.

The narrative-discipline memory ("get the model right, see what it
says") applies: the right move is to do the ≤3 highest-leverage Session
G-equivalent fixes (which are mostly the fixes Session F deferred
pending round 2), then write up. A round 3 would plateau further on
the same surfaces — the model has been thoroughly attacked along its
known exposure axes and the fixes are now better-targeted than they
would be from a new round of persona generation.

Caveat against overconfidence: round 2 did open U18, which is the
strongest of the unprompted lines. If the writeup-limitations response
to U18 fails on Session I/J reader review, that is the signal for round
3, not now.

---

## Recommended fix-priority order (≤3 do-it items)

Kill-or-keep rule (≤1 day + public data = do it). Ranked by leverage.
Each closes or partially closes multiple objections from the convergence
analysis above.

### 1. ADR-0016 — primary analysis window shift to 2000→2019

**What.** Implement the window shift Session F deferred. CLAUDE.md
"Headline result" table refreshed to lead with 2000→2019 wedges; 1988
view demoted to a sensitivity row. Tests for 1988-anchor regressions
either retired with ADR justification or quarantined. New ADR (0016)
records the move and links to the framing-inconsistency caveat in
ANCHOR_AUDIT.md as the reason.

**Closes (fully or partially):** U1 (the load-bearing 1988→2000 spline
inconsistency dissolves by construction); U3 (1988 Dickman anchor stops
being load-bearing); U6 partial (cohort/period framing easier to defend
on a shorter window); U13 (the magnitude framing becomes more honest
once the window choice is pre-registered); U14 (the percentage figure
gets a defended denominator); U17 partial (one of the pre-registration
demands is the window itself).

**Effort.** ~1 day per session_f_defender_round.md §6 cost estimate.
Public data; existing model already produces the 2000-base view as a
sensitivity line.

**Data source.** Existing model output; ANCHOR_AUDIT.md item 5 already
documents the rationale.

### 2. Joint sensitivity envelope (post-ADR-0016)

**What.** Run the wedge under joint combinations of {α ∈ [0.3, 0.5, 0.7]}
× {1988 Q1 admin ∈ [0.40, 0.50, 0.62] — or with ADR-0016, just the 2000
anchor at the Tier-A point estimate} × {`hs[Q3]` ±2pp shifts at each
anchor} × {spline vs linear interpolation}. Report 5th/50th/95th of
resulting wedge distribution as the headline interval. Tabulate alongside
the existing one-at-a-time sensitivity tables.

**Closes (fully or partially):** U4 (the headline interval gets a joint
envelope); U2 partial (spline-vs-linear is one of the joint dimensions);
U13 partial (the magnitude framing's "5–8 pp" becomes a defensible range
under joint sensitivity); U17 partial (the joint envelope is what
falsification thresholds live against).

**Effort.** A few hours; each axis is parameterized in the build pipeline.

**Data source.** Existing model output, no new extraction.

### 3. ADR-0015 §2 revision + aggregation-identity check

**What.** Two bundled documentation-grade fixes.

(a) Revise ADR-0015 §2: name the object α is intended to identify
(price share of cumulative KFF EHBS family-premium growth 1989–2019 for
fixed service-mix in the ESI population); calibrate against HCCI as
primary, Aizcorbe-Liebman SCB chain as secondary; move Cooper to
"consistent with" and *drop Cutler entirely from the α triangulation*
(Cutler moves to writeup limitations per the writeup-disease-based-
deflators memory, where the project's existing posture says it belongs).
Document the natural midpoint shift this implies (α tilts upward from
0.5 toward 0.6–0.7 once Cutler is removed; the sensitivity range stays
{0.3, 0.5, 0.7}). Reconsider time-varying α(t) refusal in §3 per the
Session F deferred-decisions note.

(b) Compute the population-weighted aggregate of Q1…Q5 group deflators;
compare to BEA PCE Healthcare cumulative growth 1988→2019 (or 2000→2019
post-U1); report the residual in pp/yr. Add a methodology paragraph
documenting either an aggregation theorem that closes the residual, or
the framework's explicit position that the implied aggregate is not the
BEA NIPA aggregate (because the framework constructs group-specific
baskets reflecting payer-mix heterogeneity).

**Closes (fully or partially):** U9 (ADR-0015 §2 revision is the direct
response); U11 (Cutler removal from triangulation is U11's exact
demand); U7 (aggregation identity gets computed and reported); U8 partial
(the geometric-blend functional form gets at least a documented defense
in the §2 revision).

**Effort.** ≤1 day combined; documentation + a few hours of
computation. Public data.

**Data source.** Existing model output (aggregation check); ADR-0015
already has the literature scaffolding for the revision.

---

## Items deliberately NOT in the do-it list

Per kill-or-keep budget and writeup-stage routing:

- **U2 cubic-spline alternatives table.** Hours of work; high leverage on
  its own surface, but ADR-0016 (item 1) drops the load-bearing 1988→2000
  spline. Hold for a later session if Session I/J reader review re-presses
  the Tier-C `hs[g,t]` anchors.
- **U5 KFF chain Monte-Carlo.** Half-day; ADR-0016 retires the load-bearing
  portion of the chain. Could be added to the joint sensitivity (item 2)
  if budget permits; otherwise hold for a follow-up.
- **U6 / U13 / U15 / U16 writeup posture pass.** A bundled writeup-stage
  pass that adds: methodology paragraph on B50-as-period (U6); pp/yr
  magnitudes section with Boskin/Cutler/Gordon comparators (U13); CLAUDE.md
  headline reframe to lead with deflator-growth differentials (U15);
  intro paragraph and "out of scope" sidebar on the five conditionals
  (U16). All ≤1 day each but writeup-stage; route to Session I/J.
- **U10 BEA-vintage limitations sentence.** Hour of writeup work; fold into
  writeup limitations per round-1 O11 disposition.
- **U12 BLS/BEA source-mix limitations sentence.** Hour of writeup work;
  fold into writeup methodology.
- **U17 pre-registration document.** ≤1 day; should land *before* Session
  I/J chart-building, but is writeup-stage rather than model-stage. Route
  to writeup pre-work pass.
- **U18 asymmetric-bias limitations sentence.** Hour of writeup work; fold
  into writeup limitations alongside U10 and U12.
- **U8 derived functional-form defense.** ADR-0003 §addendum or new ADR;
  ≤1 day documentation. Lower-leverage than U9/U11 because α is anchored
  by ADR-0015 regardless of functional-form aesthetics. Hold for a
  writeup-prep ADR pass.

**Out of scope by Session F clarification (none in round 2).** Unlike
round 1, no round-2 objection crosses the ADR-0014 / scope-clarification
lines unambiguously. The personas respected the inherited scope guards.
U18 sits closest to the welfare-lens border but stays on the
account-lens side (it argues an input-side measurement claim, not a WTP
rescaling).

---

## Notes for the next session

**The model has been thoroughly attacked.** Two rounds of personas, six
distinct surfaces, ~30 unique objections combined, and the structural
shape of the critique survives intact: payer-mix heterogeneity produces
a cross-group deflator spread that A&S's single-PCE choice misses; the
spread is in the direction the framework reports; the magnitude is
modest in the Boskin/Cutler/Gordon reference class and the writeup needs
to own that honestly. The fixes ahead are documentation, framing, and
defensible-envelope work — not structural rebuilds.

**Persona claims flagged "needs verification" before entering any
writeup or ADR.** Parallel to round 1's flagging of Health-econ H2/H3
magnitudes:

- Replication R1's specific Monte-Carlo magnitudes (chain[1988]
  $2,500–$3,200; ×6.5–8.0 cumulative interval on KFF). Personal
  estimate, not computed.
- Replication R5's joint-lower-bound estimate (B50 wedge +2.5–3.5pp at
  joint lower bound). Personal estimate, not computed; the actual joint
  sensitivity run (item 2 in the fix list) is what enters writeup.
- National-accounts N3's measurement-object distinctions (HCCI
  ~0.7 within-payer vs Sheiner-Malinovskaya ~0.6–0.7 cross-payer vs
  Cooper cross-sectional). Plausible but specific to the papers'
  framings; verify before the ADR-0015 §2 revision.
- Historian H1's pp/yr comparators for Boskin-medical (~2.5 pp/yr),
  Cutler heart-attack (~3 pp/yr), Gordon cumulative figures. Arithmetic
  from cited sources; sanity-check before quoting in the writeup
  "magnitudes" section.
- Historian H7's claim that BEA disease-based experimental index runs
  materially below √(KFF × PCE) ≈ ×4.50. Specific magnitude; verify
  before entering writeup limitations.

**Sequencing for Session I and Session J.** Session F skipped Session G
and moved straight to round 2; the equivalent Session G-fix work was
deferred. The natural sequencing now:

- **Session I (model-stage fixes).** Implement the three do-it items
  above: ADR-0016 window shift; joint sensitivity envelope; ADR-0015 §2
  revision + aggregation identity check. Two of these (ADR-0016 and
  ADR-0015) involve new or revised ADRs. The joint sensitivity is a
  derived-data and chart-spec output. Effort estimate: ~2–3 days.
- **Session J (writeup-stage).** Bundled writeup posture pass:
  pp/yr magnitudes section + headline reframe + five-conditionals
  intro + B50-as-period methodology paragraph + limitations sweep
  (BEA vintage, BLS/BEA mix, asymmetric input-side bias, Cutler /
  Aizcorbe-Nestoriak / disease-based literature, WTP per ADR-0014) +
  pre-registered falsification document committed before any chart
  work. Effort: ~2 days.

If after Session I the model output destabilizes the headline more
than the joint sensitivity persona estimates (≥18% upper bound on B50
percentage; Q3 wedge ≤ +1pp at point estimate), the narrative-
discipline memory directs the writeup to follow the new numbers, not
to preserve the current headline magnitude. The fix order above is
specifically calibrated against that outcome — ADR-0016 will shrink
some magnitudes and the joint envelope will widen some intervals;
both are intended.
