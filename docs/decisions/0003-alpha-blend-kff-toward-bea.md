# ADR-0003: α-blend KFF commercial premiums toward BEA PCE-Healthcare

Date: 2026-04 (v5)
Status: Active
Supersedes: none

## Context

KFF EHBS family-premium growth ≠ pure healthcare price growth. KFF premiums bundle price,
utilization, quality improvements, ACA mandates, admin loading, and insurer profit. Using
raw KFF growth as the commercial-price index overstates pure-price inflation. Using BEA
PCE-Healthcare alone understates commercial-price exposure for ESI-covered workers.

## Decision

The commercial price index is:

```
commercial_price[t] = α × KFF_growth[t] + (1 − α) × BEA_PCE_Healthcare_growth[t]
```

where α ∈ [0, 1] represents the share of KFF premium growth attributable to *price*
drivers (price increases, admin loading, mandated coverage) vs. *non-price* drivers
(utilization, quality, technology).

**α = 0.5 baseline.** Sensitivity reported over {0, 0.3, 0.5, 0.7, 1.0}.

## Alternatives considered

- **α = 1 (full KFF growth as price).** Rejected — overstates pure price; literature
  consensus is that ≥30% of premium growth is non-price.
- **α = 0 (full BEA PCE-Healthcare).** Rejected — understates commercial-price exposure
  for ESI-covered workers facing premium-share pass-through.
- **Use only HCCI commercial spending growth.** Candidate — but HCCI series begins ~2010,
  not 1988, so cannot anchor the full window.

## Citations / evidence

- HCCI annual *Health Care Cost and Utilization Reports* (commercial spending decomposition
  into price vs. utilization for the post-2010 period).
- Cutler, D. (various) on hedonic adjustment of healthcare prices — pushes α downward.
- Cooper et al. (2019) "The Price Ain't Right? Hospital Prices and Health Spending on the
  Privately Insured." *QJE* — pushes α upward (price dispersion supports price-driven story).
- Sheiner & Malinovskaya — administered vs commercial price divergence, counterweight.

## Consequences

- α is the single most attackable parameter in the model.
- Sensitivity analysis MUST be reported alongside the headline. Robustness defense is
  bracketing the result with α ∈ [0.3, 0.7].
- The headline wedge values in `CLAUDE.md` use α = 0.5.

## Open questions

- Tighten α via HCCI commercial-vs-Medicare price-growth differential extraction. Lower
  priority — logged for post-Session C work.
