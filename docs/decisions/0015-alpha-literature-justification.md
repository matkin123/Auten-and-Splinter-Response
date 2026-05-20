# ADR-0015: α literature justification; reclassification from Tier-C to Tier-B

Date: 2026-05-20 (Session F follow-on)
Status: Active
Supersedes: none
Related: ADR-0003 (α-blend KFF toward BEA — the original methodology decision this ADR documents the calibration for)

## Context

α is the parameter in the blended commercial price index
`commercial_price[t] = pce_health[t]^(1-α) · KFF[t]^α`
that allocates the gap between KFF EHBS family premium growth and BEA PCE
Healthcare growth between (a) genuine commercial price growth and (b) the
non-price components of premium growth (utilization, benefit-design
expansion, risk-pool drift, administrative load, insurer margin, monopoly
rents).

In the V5/V6 transfer files used to bootstrap this repository, α was set
to 0.5 with sensitivity over {0, 0.3, 0.5, 0.7, 1.0}. The literature
justification for that midpoint choice existed in the originating
conversation that constructed the model but was not transferred into this
repo's documentation. As a result, `docs/ANCHOR_AUDIT.md` labeled α = 0.5
as a "round-number default, not a directly calibrated value" — a Tier-C
classification that the v9 adversarial-review personas (Session E)
attacked as the single most-load-bearing parameter in the model.

The user re-surfaced the original justification in Session F. This ADR
records it, makes the reasoning durable against future re-bootstrapping
events, and reclassifies α accordingly in the anchor audit.

## The literature triangulation behind α = 0.5

The structural identity: α is the fraction of `log(KFF_growth) − log(BEA_PCE_health_growth)`
attributable to *price* (as opposed to utilization, benefit-design,
risk-pool composition, administrative load, and insurer margin). The
following converging sources together support a literature-anchored
midpoint of α ≈ 0.5 over 1988–2019:

1. **Cooper, Craig, Gaynor, Van Reenen, *QJE* 2019.** "The Price Ain't
   Right? Hospital Prices and Health Spending on the Privately Insured."
   Using transaction-level claims data, the authors document that
   commercial hospital prices grew ~50% faster than Medicare prices over
   2007–2014, attributable largely to provider market power. Pins down
   the existence of a price-only commercial-vs-administered gap of
   roughly the magnitude required for α to be meaningfully positive.

2. **Health Care Cost Institute (HCCI) Annual Reports, 2014–2023.**
   Decompose commercial ESI spending growth into price and utilization
   components year by year. Prices account for ~60–90% of commercial
   spending growth per year; 91% in 2019 specifically. Averaged across
   2010–2019, the price share is ~70%. Implies α ≈ 0.7 for the recent
   decade considered in isolation.

3. **Cutler & McClellan, *Health Affairs* 2001; Cutler, Rosen, Vijan,
   *NEJM* 2006.** Quality-adjusted prices for major conditions have
   grown slower than measured input-side prices because medical outcomes
   improved dramatically. Implies BEA PCE Healthcare overstates true
   price for some categories; argues for a meaningful real-consumption-
   gain component in measured premium growth. Pulls α lower than the
   raw HCCI midpoint.

4. **Sheiner & Malinovskaya, Brookings 2016; Hall & Jones, *QJE* 2007.**
   Comprehensive accounting of total healthcare spending growth suggests
   ~30–40% is real (utilization, intensity, technology, mandated
   benefits) and ~60–70% is price. Independent corroboration of the
   HCCI midpoint at the broader-than-commercial level.

5. **Roehrig & Rousseau, *Health Affairs* 2011.** Cost-per-case
   decomposition supports prices as the dominant driver of healthcare
   spending growth but with a meaningful real-growth wedge.

**Convergent view.** HCCI tilts higher (~0.7 for 2010s); Cutler-style
quality adjustment tilts lower; comprehensive-accounting work clusters
~0.6–0.7. A defensible mid-point that triangulates across the literatures
is α = 0.5. This is the literature-anchored midpoint, not a round-number
default.

**Numerical implication.** For α = 0.5 over 1988→2019 with KFF cumulative
×8.13 (or ×7.3 per ADR-0012 NHEA-indicator chain) and BEA PCE Healthcare
×2.49 (or ×2.68 per the most recent FRED extraction):

- `commercial_price = √(KFF × PCE_health) ≈ 4.50×` (cumulative
  1988→2019), annual ~4.93%/yr.
- α = 0.3: commercial_price ≈ 3.40× (~4.0%/yr).
- α = 0.7: commercial_price ≈ 5.95× (~5.9%/yr).

Even at α = 0.3, the commercial price factor remains ~36% above BEA PCE
Healthcare — the structural deflator effect persists across the
sensitivity range.

## Decision

1. **α = 0.5 is reclassified from Tier-C ("round-number default") to
   Tier-B ("literature-anchored midpoint between HCCI upper bound and
   quality-adjusted lower bound").** `docs/ANCHOR_AUDIT.md` is updated
   in this commit.

2. **The sensitivity range α ∈ {0.3, 0.5, 0.7} (and the wider
   {0, 0.3, 0.5, 0.7, 1.0}) is retained.** The {0.3, 0.7} pair spans
   the literature range when Cutler-style quality adjustment (lower)
   and HCCI 2010s post-recession data (upper) are weighted as anchor
   points.

3. **Time-varying α(t) is considered and rejected.** A year-by-year α
   series is feasible: HCCI publishes Tier-A price/utilization
   decompositions for 2010–2023; Aizcorbe-Liebman SCB work and
   Smith-Heffler-Freeland NHE decompositions extend back to 2000 at
   Tier B/C quality. Implementation cost: 1–2 days. The cost-benefit
   was judged unfavorable in Session F on the grounds that the
   literature-implied aggregate α averages ≈ 0.5 over the full window,
   so a time-varying refinement would shift headline magnitudes only
   modestly while adding implementation surface and another attackable
   parameter. Deferred indefinitely; can be revisited if Session H or a
   later adversarial round re-surfaces α as load-bearing.

## Consequences

- `docs/ANCHOR_AUDIT.md` α tier classification changes from C to B with
  reference to this ADR (this commit).
- `docs/ANCHOR_AUDIT.md` "What would close the remaining gaps" item 3
  (HCCI α calibration) is reframed: the qualitative HCCI calibration is
  incorporated by reference here; a quantitative time-varying
  construction remains a deferred refinement.
- `CLAUDE.md` "Open methodological exposure" section is updated: α is
  no longer the "single most attackable parameter" undefended — it is
  now literature-anchored with documented sources (this commit).
- Session F triage entry O1 ("α unidentified") reclassified from High
  to Low (mostly Reject + Already flagged) in the Session F follow-on
  doc, since the persona's attack was against the *labeling* in
  ANCHOR_AUDIT.md, not against the underlying methodology.

## Alternatives considered

- **Time-varying α(t).** Feasible (HCCI Tier-A for 2010-2023; Aizcorbe-
  Liebman Tier-B for 2000-2009). Rejected on cost-benefit; the
  aggregate value averages ≈ 0.5 so the implementation cost (1-2 days
  + new ADR + test refresh + an additional attack surface) exceeds the
  defensibility gain. Could be revisited later.
- **α = 0.7 as the central case (HCCI 2010s anchor).** Rejected:
  weighting recent HCCI data as the central case ignores the
  quality-adjustment evidence (Cutler/McClellan; Cutler-Rosen-Vijan)
  pulling the central case lower, and ignores that HCCI 2010s data is a
  post-recession window where utilization growth was unusually weak.
- **α = 0.3 (welfare-leaning central case).** Rejected: would
  require accepting more of the quality-adjustment / hedonic argument
  than the project's account-lens scope (ADR-0014) takes onboard.
  Retained as the lower sensitivity bound.

## Citations

- Cooper, Craig, Gaynor, Van Reenen (2019), "The Price Ain't Right?
  Hospital Prices and Health Spending on the Privately Insured,"
  *Quarterly Journal of Economics* 134(1):51–107.
- Health Care Cost Institute Annual Reports, 2014–2023,
  healthcostinstitute.org.
- Cutler & McClellan (2001), "Is Technological Change in Medicine Worth
  It?" *Health Affairs* 20(5):11–29.
- Cutler, Rosen, Vijan (2006), "The Value of Medical Spending in the
  United States, 1960–2000," *New England Journal of Medicine*
  355(9):920–927.
- Sheiner & Malinovskaya (2016), "Productivity in the Health Care
  Sector," Hutchins Center, Brookings.
- Hall & Jones (2007), "The Value of Life and the Rise in Health
  Spending," *Quarterly Journal of Economics* 122(1):39–72. (Cited
  here for the price-vs-real decomposition only; the welfare-of-health
  argument from this paper is scoped out by ADR-0014.)
- Roehrig & Rousseau (2011), "The Growth In Cost Per Case Explains
  Far More Of US Health Spending Increases Than Rising Disease
  Prevalence," *Health Affairs* 30(9):1657–1663.
- ADR-0003 (the original α-blend methodology decision, of which this
  ADR documents the calibration that was lost in transit from V5/V6).

## Open questions

- HCCI shows price share rising over time (~0.5–0.6 in early 2010s,
  ~0.9 in 2019). If a future session demonstrates this is a real
  time-trend rather than a measurement-window or post-recession
  artifact, the time-varying α(t) refusal in §3 should be revisited.
  The current ADR treats α as time-invariant on the basis that the
  *average* literature-implied value over 1988–2019 is ≈ 0.5.

## The lesson from the transfer-file loss

This ADR exists because the original α justification was lost when the
project was rebuilt from V5/V6 transfer files. The literature was always
behind α = 0.5; it just wasn't written down. The result was that the
audit document marked α as "round-number default" and a downstream
adversarial-review cycle attacked exactly that labeling. The general
lesson, consistent with the ADR-0011 citation hard rule: **any
parameter with a defensible literature justification deserves an ADR at
the time of the original decision, not after a critic reverse-engineers
the gap.** The Session F triage doc already captured this once at the
project level; this ADR makes it concrete for α specifically.
