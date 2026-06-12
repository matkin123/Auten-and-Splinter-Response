# ADR-0019: Group-specific blended administered-price differential δ_g

Date: 2026-06-12
Status: Active
Supersedes: none (refines the single-δ admin leg of ADR-0017)

## Context

ADR-0017 prices the administered leg of each group's healthcare basket as BEA
PCE-Health discounted by a constant differential δ pp/yr, and pins **δ_Medicare ≈
0.25** from primary CMS series (actual market-basket updates + PFS conversion factor ×
NHE Medicare setting weights). But the model applies that **single** δ to the
**combined** admin leg — `admin = Medicare + Medicaid + Other` in
`src/shares_and_payer.py` — which silently assumes **δ_Medicaid = δ_Medicare = 0.25**.

That uniform assumption is load-bearing. On the 2000 base the cross-group wedge spread
collapsed to ~0.37pp (all groups ~3pp; CLAUDE.md headline note) and the expected
"Q1/Medicaid hardest-hit" ranking vanished. The Session 3 coverage exploration
(`docs/ADMIN_PRICE_COVERAGE.md` §3) established that **δ_Medicaid is unidentified** — no
national annual Medicaid price series exists for 2000→2019, and ~69% MCO penetration
makes provider prices structurally unobservable. Yet the institutional mechanics all
point one way: Medicaid has no statutory market-basket escalator, was procyclically
cut/frozen in the 2001–03 and 2008–12 state-budget crises (both inside this window),
and MCO capitation is a standing downward lever — so **δ_Medicaid ≥ δ_Medicare** is the
plausible prior. Because Q1 is Medicaid-heavy and Q3 is Medicare-heavy, a per-group
blend that lets Medicaid carry its own differential could in principle re-open the
cross-group spread from a defensible institutional difference rather than a window
artifact.

This ADR builds that blend and sweeps the one unidentified knob (δ_Medicaid) to answer:
**does the Medicaid-heavy bottom quintile re-open as hardest-hit?**

## Decision

Replace the single admin δ with a **group-specific blended differential**

    δ_g = w_Medicare,g · δ_Medicare + w_Medicaid,g · δ_Medicaid + w_Other,g · δ_Medicare

with **δ_Medicare = 0.25 fixed** (ADR-0017, primary-series) and **δ_Medicaid a single
swept scenario knob** (unidentified). The "Other" admin slice is treated as
Medicare-like (it is mostly VA/DoD/other public fee schedules; flagged). The
administered price for group `g` is then `medicare_admin_price(δ_g)` =
BEA·exp((δ_g/100)·(2019−y)), applied to the admin leg in **Step 3 (GHI) only**.

The sub-shares (w_Medicare,g / w_Medicaid,g / w_Other,g) are **observed from MEPS HC
source-of-payment** at the 2000 and 2019 anchors and collapsed to their window mean
(`SP.admin_subshares`):

| group | w_Medicare | w_Medicaid | w_Other |
| --- | --- | --- | --- |
| Q1  | 0.424 | **0.458** | 0.118 |
| Q2  | 0.573 | 0.284 | 0.144 |
| Q3  | 0.616 | **0.154** | 0.230 |
| B50 | 0.505 | 0.353 | 0.142 |

Q1's admin leg is the most Medicaid-exposed (0.458) and Q3's the least (0.154), exactly
as the institutional story requires. Sub-shares are **Tier-A** (MEPS SoP, the same
source as the payer-mix levels, ADR-0013), observed at exactly the two anchor years that
define the 2000→2019 wedge; the constant-over-window collapse to a single δ_g per group
mirrors ADR-0017's constant-δ framing (the sub-shares move little: Q1 Medicaid
0.447→0.468, Q3 Medicaid 0.120→0.188).

**Default headline is byte-for-byte unchanged.** The headline build stays
`admin_price_source='bea'` (δ=0). At parity (`δ_Medicaid = δ_Medicare = 0.25`) the blend
collapses to δ_g = 0.25 for every group, so `admin_price_source='blended'` reproduces
`admin_price_source='medicare', δ=0.25` exactly (verified: 2000-base wedge Q1 2.11 / Q2
2.46 / Q3 2.44 / B50 2.35, identical to ADR-0017). The blend is an **additive
sensitivity knob**, not a new baseline — like `admin_price_source` defaulting to `'bea'`.

### Finding: the Medicaid-discount knob does NOT reopen the bottom as hardest-hit

This is the disciplined, counterintuitive result (CLAUDE.md narrative-discipline rule;
the session hypothesis is **refuted**). Endpoint-exact sweep,
`scripts/blended_admin_sensitivity.py`, α=0.5, 2000 base:

| group | δ_Medicaid=0.25 (parity) | 0.5 | 0.8 |
| --- | --- | --- | --- |
| Q1 (mostly Medicaid) | 2.11 | 1.62 | 1.03 |
| Q2 (mixed)           | 2.46 | 2.25 | 2.01 |
| Q3 (mostly ESI/Medicare) | 2.44 | 2.38 | 2.32 |
| B50 (pop-weighted)   | 2.35 | 2.08 | 1.76 |
| **hardest of Q1/Q2/Q3** | Q2 | **Q3** | **Q3** |
| **Q1 − Q3 spread (pp)** | −0.33 | −0.76 | −1.28 |

As δ_Medicaid climbs, **Q1's wedge *falls* (2.11 → 1.03) and the Q1−Q3 spread grows
*more negative*** — Q1 never overtakes Q3 anywhere in [0.25, 0.8]. The sign of the
session hypothesis was backwards: a larger δ_Medicaid means Medicaid prices grew *even
slower*, so a Medicaid-heavy basket inflated *less*, so A&S overstated that group's real
growth *less* → its wedge **shrinks**. Slow administered prices *help* the people who
rely on them; they do not enlarge the cost-of-living wedge. Q1 could only re-open as
hardest under δ_Medicaid **<** δ_Medicare (Medicaid growing *faster* than Medicare/
all-payer) — which the institutional record rules out.

So the plausible institutional case (δ_Medicaid ≥ δ_Medicare) **reinforces** the
2000-base middle-squeeze reframe rather than reopening the bottom-hardest story: the
commercially-exposed Q3, whose admin slice is mostly the already-pinned Medicare, stays
hardest and pulls further ahead, while the aggregate B50 magnitude shrinks (2.35 → 1.76).
The blend is also strictly more honest than ADR-0017's uniform sweep, which over-
penalized every group's Medicare slice to "bracket Medicaid": the blend confines the
unidentified discount to the actual Medicaid exposure (δ_Q1 reaches only 0.50 at
δ_Medicaid=0.8, not 0.8).

(Legacy 1988 base: Q1 stays hardest at every δ_Medicaid — its ~80% admin share and high
healthcare share dominate. Off the headline per ADR-0016; reported for completeness.)

## Alternatives considered

- **Keep the single uniform δ (ADR-0017 as-is).** Rejected: it conflates the pinned
  Medicare differential with the unidentified Medicaid one and applies the Medicaid
  uncertainty to every group's Medicare slice, distorting the cross-group comparison the
  critique rests on. The blend isolates the knob to where Medicaid actually is.
- **Compute δ_Medicaid like δ_Medicare.** Impossible — Session 3 established no national
  annual Medicaid price series exists. It must remain a swept knob, not a point value.
- **Time-varying sub-shares w_g(t).** The sub-shares are observed only at the two MEPS
  anchors and move little; a constant-per-group δ_g matches ADR-0017's constant-δ
  framing and is endpoint-exact for the wedge. Deferred with the same trigger as δ(t)/
  α(t) (ADR-0017/0015).
- **Promote a blended path to the headline.** Rejected for the same reason as ADR-0017:
  the combined leg is Tier-C because δ_Medicaid is unidentified. Default stays BEA.

## Citations / evidence

- **MEPS HC source-of-payment** by poverty status, 2000 & 2019
  (`data/raw/meps_hc_sop_total_{2000,2019}.csv`) — admin sub-shares (Medicare /
  Medicaid / Other), per ADR-0013 POVCAT→quintile mapping. `SP.admin_subshares`.
- **ADR-0017** — δ_Medicare = 0.25 from CMS primary series; the constant-δ admin proxy
  this ADR generalizes per group.
- **`docs/ADMIN_PRICE_COVERAGE.md` §3** — the Medicaid coverage failure that makes
  δ_Medicaid an unidentified scenario knob (no national annual series; ~69% MCO
  penetration; Urban/Zuckerman fee-ratio snapshots bound levels, not growth).
- Institutional direction of δ_Medicaid ≥ δ_Medicare: KFF, *10 Things to Know About
  Medicaid Managed Care*; MACPAC managed-care enrollment; the absence of a statutory
  Medicaid escalator and the 2001–03 / 2008–12 procyclical rate freezes (state-budget
  literature). These fix the *sign*, not the magnitude.

## Consequences

- `src/shares_and_payer.py`: `admin_subshares()` + `_meps_admin_subshares()` +
  `MEPS_GROUP_COLS` are the permanent sub-share wiring.
- `src/deflators.py`: `build_deflators(admin_price_source='blended', medicaid_delta_pp=…)`
  builds per-group admin prices via δ_g. `medicaid_delta_pp=None` ⇒ parity ⇒ identical to
  `'medicare'`. Default `'bea'` leaves the headline byte-for-byte unchanged; existing
  tests and charts are unaffected.
- `scripts/blended_admin_sensitivity.py` is the scipy-free endpoint verification artifact
  (exact for the headline; the spline only moves intermediate years). It writes
  `outputs/blended_admin_sweep.csv`.
- `src/blended_delta_chart.py` renders the sweep PNG (x = δ_Medicaid, y = each group's
  wedge); pending the NumPy/matplotlib ABI repair, like the other charts.
- `docs/ANCHOR_AUDIT.md` carries the sub-share (Tier-A) and δ_Medicaid (Tier-C knob) rows.
- **Narrative (Session 6):** state that the Medicaid-discount scenarios *strengthen* the
  Q3/ESI middle-squeeze and *do not* recover the bottom-hardest ranking on the 2000 base.
  Do not assert Q1-hardest from any institutionally-plausible δ_Medicaid.

## Open questions

- **`pytest` could not be run** this session — NumPy 2.4.4 / scipy / OpenBLAS ABI break
  (`libopenblas.0.dylib` missing). Default invariance is argued analytically (the `'bea'`
  branch builds `admin_price_g = pce_health` for every group; Step 3 algebra is
  unchanged) and the blended results are verified via the scipy-free endpoint script,
  whose parity column reproduces ADR-0017's published δ=0.25 wedges exactly. Run the full
  suite once the env is repaired.
- **Promotion trigger** is unchanged from ADR-0017: a national annual Medicaid price
  series (T-MSIS ~2016→) or a BLS payer-split PPI extraction (~2005→) would let
  δ_Medicaid be computed rather than swept, at which point revisit promoting the blended
  path to baseline.
