# ADR-0016: Shift the headline analysis window from 1988→2019 to 2000→2019

Date: 2026-06-11
Status: Active
Supersedes: none — amends the *reporting default* of ADR-0010; ADR-0010's 1988-base
construction/interpolation-flag guidance remains in force for the legacy sensitivity.

## Context

Two rounds of adversarial persona review converged on the 1988 end of the window as
the weakest part of the critique. The round-2 triage (`docs/critiques/session_h_triage.md`)
ranks this ADR as the #1 fix:

- **U1 / fix-item-1 (High).** `docs/ANCHOR_AUDIT.md` item 5 carries a ⚠️ caveat — in
  its own words "the single most important caveat on the v9 headline." The 1988 Q2/Q3
  payer anchors were estimated under a working-age "median worker" framing (Q3 admin =
  0.18), while the Tier-A 2000 and 2019 anchors are all-ages MEPS POVCAT measurements.
  The 1988→2000 transition therefore looks steeper than reality (Q3 admin 0.18 → 0.365 →
  0.41) and inflates the Q3 wedge. Two consecutive persona rounds read a flagged-but-
  unquantified caveat as motivated reasoning on a bias the authors acknowledge runs in
  the headline's favor. A footnote is not closure.
- **U14 (High).** The "% of A&S B50 growth dissolves" figure is denominator-dependent.
  The percentage needs a *pre-registered, defended* denominator (i.e. a chosen window),
  or a hostile reader concludes the analyst picked the window that maximized the number.

The 1988→2019 window has three structural weaknesses, all on the 1988 side:

1. **Tier-B/C 1988 payer anchors.** 1988 Q1 admin is Tier-B (Dickman 2016 *spending*
   share, itself caveated by U3); Q2/Q3/B50 are Tier-C estimates under the inconsistent
   "median worker" framing above.
2. **No usable pre-1998 commercial-price anchor.** The 1989–1998 KFF family-premium
   segment is benchmark-and-NHEA-indicator-constructed (ADR-0009, ADR-0012) — Tier-A by
   provenance but a multi-link chain with no propagated uncertainty (U5).
3. **A 12-year spline gap.** 1988→2000 is interpolated between the distorted 1988
   anchor and the clean 2000 anchor — the segment most contaminated by the item-5
   framing inconsistency.

By contrast the 2000 and 2019 anchors are both Tier-A (MEPS-HC source-of-payment,
ADR-0013). A 21st-century, fully-Tier-A-anchored window is the ≤1-day, public-data fix
that Session F deferred pending whether round 2 would re-hit the caveat. It did.

## Decision

**Adopt 2000→2019 as the primary (headline) analysis window. Demote 1988→2019 to a
runnable legacy sensitivity.** Both windows use the identical model, anchors, and price
legs — only the index base year and the headline reporting change. No price leg,
payer-mix, or hs anchor is modified by this ADR; the 1988 anchors stay in the model to
keep the legacy sensitivity runnable.

Concretely:

1. `src/deflators.py` headline-reporting defaults (`headline_results`, `index_to_base`)
   change from `base_year=1988` to `base_year=2000`. The 1988-base view remains
   computable by passing `base_year=1988`.
2. `CLAUDE.md` "Headline result" leads with the 2000→2019 table; 1988→2019 is shown as a
   labeled legacy-sensitivity row.

## Verified numbers (this commit)

Computed at the anchor years 2000 and 2019, where the cubic spline in
`src/shares_and_payer.py` passes exactly through the anchors — so the endpoint wedge
needs no interpolation and is exact for the full model. Reproduced pandas/scipy-free by
`scripts/window_shift_verify.py`. (α = 0.5, scenario = `dickman_revised`, admin leg =
BEA all-payer — the current baseline.)

**2000→2019 — HEADLINE:**

| Group | wedge (pp) | % of A&S 2000→2019 growth dissolved |
| --- | --- | --- |
| Q1 (mostly Medicaid) | +3.2 | 13.8% |
| Q2 (mixed) | +3.2 | 15.5% |
| Q3 (mostly ESI) | +2.8 | 14.3% |
| B50 (pop-weighted) | +3.1 | 14.5% |

**1988→2019 — legacy sensitivity (current data):**

| Group | wedge (pp) | % dissolved |
| --- | --- | --- |
| Q1 | +7.6 | 13.0% |
| Q2 | +5.3 | 9.6% |
| Q3 | +4.1 | 7.0% |
| B50 | +5.4 | 9.8% |

Two findings, reported per the narrative-discipline principle (NEXT_SESSIONS §4 — *do
not preserve the old magnitude*):

- **The cross-group spread collapses.** The Q1→Q3 wedge spread falls from **3.5pp** on
  the 1988 base to **0.37pp** on the 2000 base. On the clean Tier-A window all three
  groups face a near-identical ~3pp wedge; the 1988-base "Q1/Medicaid hit hardest"
  ranking (Q1 7.6 ≫ Q3 4.1) was substantially an artifact of the distorted 1988→2000
  spline segment — exactly the item-5 caveat, now quantified.
- **pp shrinks, % rises (U14 made concrete).** B50 wedge 5.4pp → 3.1pp, but % dissolved
  9.8% → 14.5%, because A&S's 2000→2019 B50 growth denominator (~21pp) is far smaller
  than 1988→2019 (~55pp). The 2000 window is now the pre-registered denominator for any
  percentage claim.

The expected "middle-squeeze / Q3-hardest-hit" reframe (NEXT_SESSIONS §4) does **not**
appear yet: with the BEA all-payer admin proxy held fixed, Q3 is the *smallest* wedge.
That reframe is contingent on the admin-specific (Medicare-discounted) price leg
explored in Session 3 (ADR-0017), not on the window shift alone. This ADR reports the
spread-collapse honestly and defers the distributional story to the leg work.

These supersede the stale end-v8 figures previously in `CLAUDE.md`, which predate
ADR-0012's ×7.0→×7.3 commercial chain and ADR-0013's Tier-A MEPS anchors. The legacy
1988 cross-check (B50 +5.4 vs the old +5.3) confirms the replication; the small drift is
the post-v8 data vintage, not a methodology change.

## Disposition of 1988-anchor regression tests

CLAUDE.md rule 3: a test changes only with an ADR justifying a changed verified value.
Reviewed every 1988-referencing test:

- `tests/test_anchors.py` — locks Tier-A *input* values (BEA PCE-Health 1988 = 38.745,
  PCE deflator 1988 = 53.0845, A&S incomes 1988, A&S B50 1988→2019 growth ×1.553). These
  are primary-source facts that remain valid and remain load-bearing for the legacy 1988
  sensitivity. **Retained.**
- `tests/test_kff_chain.py`, `tests/test_payer_mix.py` — lock 1988 price-leg / payer-mix
  anchors. Out of scope for this ADR (the window shift touches neither leg) and still
  feed the legacy sensitivity. **Retained.**

No test locks a 1988→2019 *headline-wedge output*, so nothing must be quarantined to make
2000 the headline. The only change is the docstring of `test_as_b50_real_growth`
("the headline number our critique starts from"), updated to record that the headline
denominator is now the 2000→2019 window and that ×1.553 is the legacy-window reference.
The asserted value is unchanged; no verified value changed; no test is retired.

## Alternatives considered

- **Keep 1988 as headline with a stronger caveat (ADR-0010 posture).** Rejected: round 2
  (U1) found a footnote is not closure for an acknowledged upward bias on the headline.
- **Move to a 1999 base (first fully-observed KFF year).** Rejected: 1999 is not a
  payer-mix anchor year — the Tier-A MEPS anchors are 2000 and 2019 — so a 1999 base
  reintroduces spline dependence at the base. 2000 is the nearest Tier-A anchor; the
  one-year difference is immaterial.
- **Fix the 1988 anchor first (NMES-1987 re-tabulation, ANCHOR_AUDIT items 5/6), then
  keep 1988.** Rejected for now: >1 day, requires ICPSR access. The window shift is the
  ≤1-day public-data fix that closes U1/U14 immediately. The NMES upgrade remains
  available later to restore a defensible 1988 headline if desired.

## Citations / evidence

- `docs/critiques/session_h_triage.md` — U1, U14, "Recommended fix-priority order" item 1.
- `docs/ANCHOR_AUDIT.md` item 5 ⚠️ caveat — "the single most important caveat on the v9
  headline."
- ADR-0010 (1988 base + interpolation flag — reporting default amended here).
- ADR-0013 (Tier-A MEPS 2000/2019 payer anchors — the clean endpoints this window relies
  on).
- ADR-0012 (×7.3 NHEA-indicator commercial chain — current data vintage).
- `scripts/window_shift_verify.py` — pure-stdlib endpoint reproduction of both windows.

## Consequences

- 2000 is the default base for `headline_results` / `index_to_base`. Any chart or writeup
  percentage uses the 2000→2019 denominator unless explicitly labeled legacy.
- 1988→2019 stays runnable for sensitivity; ADR-0010's interpolation-flag treatment
  applies to it.
- **pytest is un-runnable this session.** The conda env's NumPy 2.4.4 ABI break takes
  down pandas / pyarrow / numexpr / scipy, so `import prices_real` fails and the test
  suite cannot run. Verification was analytic, via the pure-stdlib
  `scripts/window_shift_verify.py`. The env repair touches shared state and was not
  attempted (NEXT_SESSIONS standing blocker — ask the user first).
- Headline magnitudes shrink in pp and the cross-group spread nearly vanishes under the
  current BEA-baseline legs. Per narrative discipline this is reported, not resisted; the
  distributional reframe is deferred to the leg work (S3/S5) and the rebuild (S6).

## Open questions

- Does the ~3pp near-uniform wedge separate into a middle-squeeze pattern once the admin
  leg is Medicare-specific (S3 / ADR-0017)? Expected per NEXT_SESSIONS §4 — to be
  measured, not assumed.
- A 2000-base view still carries one spline-interpolated input: the healthcare-share
  `hs[g, t]` 2000 anchors are Tier-C (ANCHOR_AUDIT). The payer-mix 2000 anchor is Tier-A;
  hs is not. Session 4 explores upgrading hs.
