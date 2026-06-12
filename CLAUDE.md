# A&S Healthcare Deflator Critique

## What this is

Empirical critique of Auten & Splinter (2024), "Income Inequality in the United States,"
*Journal of Political Economy* 132(7). Core claim: A&S's single-PCE-deflator choice
overstates bottom-50% real income growth by ~5–8 pp (1988–2019) when each group is
re-deflated by a basket weighted by its actual payer mix (Medicaid/Medicare administered
prices vs. commercial premium growth vs. out-of-pocket).

We accept every nominal income figure A&S report. The critique is about deflator choice
only. The welfare-lens / willingness-to-pay literature (Finkelstein/Hendren/Luttmer 2019,
Hall and Jones 2007, etc.) is acknowledged in write-ups but explicitly out of scope as a
methodology to engage with — see ADR-0014.

## Audience

Bethany McLean & Luigi Zingales (Capitalisn't podcast). Must withstand academic scrutiny
from A&S and PSZ camps.

## Current state (end-v8)

- Tier-A: BEA PCE-Healthcare, BLS CPI Medical, A&S replication file, KFF 1999–2025
- Tier-B/C work pending (see `NEXT_SESSIONS.md`):
    - Session A: CMS NHE Table 21 → fix KFF 1989–1998
    - Session B: CBO 2018 DHI + MEPS HC → fix 2019 + 2000 payer-mix anchors
    - Session C: rebuild model + charts
- Methodology: locked. See `docs/decisions/` ADRs 0001–0011.
- α=0.5 baseline; sensitivity over {0, 0.3, 0.5, 0.7, 1.0}.

## Where things live

| Thing | Location |
| --- | --- |
| Methodology decisions | `docs/decisions/` (ADR format, append-only, supersede via new ADR) |
| Open / resolved critiques | `docs/critiques/` |
| Data sources, schemas, paths | `docs/DATA_SOURCES.md` |
| Tier classification of every model constant | `docs/ANCHOR_AUDIT.md` |
| Chart style spec | `docs/STYLE_GUIDE.md` |
| Verified-value regression tests | `tests/test_anchors.py` |
| Build pipeline | `Makefile` (`make data`, `make charts`, `make test`) |
| Custom slash commands | `.claude/commands/` |
| Archived V5/V6 transfer files (legacy, do not edit) | `archive/` |

## Conventions

1. **No numerical claim without a citation.** Either cite a primary source (table, exhibit,
   FRED series) or flag the value as an estimate in `docs/ANCHOR_AUDIT.md`. See ADR-0011.
2. **Methodology changes require an ADR.** New decision → new ADR. Supersede via
   Status: Superseded and link from the new one. **Numbering:** a new ADR's number is
   `(highest number present in docs/decisions/ on disk) + 1` — count the directory, not
   `git log`, because a draft can sit on disk uncommitted (e.g. ADR-0017, the reserved
   Medicare admin fallback). Numbers are immutable once assigned; gaps are fine, never
   renumber.
3. **Tests must stay green.** A failing test is updated only with an ADR explaining why the
   verified value changed.
4. **One session, one PR.** If a Claude Code session is doing more than one logical change,
   stop and split it.
5. **"From KFF" labels are forbidden on derived values.** ADR-0011.

## For a new Claude Code session

1. Read this file.
2. Read the ADR(s) for the area you're touching (see `docs/decisions/`).
3. Run `pytest`. If red, stop and ask.
4. Do the task. Write a new ADR if methodology changes. Update tests only with ADR
   justification.
5. Commit. End the session.

## Headline result (2000→2019 — ADR-0016 primary window)

Window shifted from 1988→2019 to 2000→2019 in ADR-0016 (both anchor years Tier-A
MEPS; retires the 1988 framing-inconsistency caveat, ANCHOR_AUDIT item 5). Verified
pandas/scipy-free at the anchor years by `scripts/window_shift_verify.py`
(α=0.5, `dickman_revised`, admin leg = BEA all-payer).

| Group | 2000→2019 wedge (pp) | % of A&S growth dissolved |
| --- | --- | --- |
| Q1 (mostly Medicaid) | +3.2 | 13.8% |
| Q2 (mixed) | +3.2 | 15.5% |
| Q3 (mostly ESI) | +1.8 | 9.1% |
| B50 (pop-weighted) | +3.1 | 14.5% |

Q3 row revised by ADR-0020 (was +2.8/14.3%): the old falling Q3 hs anchor pair
(0.180→0.165) conflicted in sign with every observed 2000→2019 series; re-derived
anchors (0.140/0.187, CBO Pub 59509 + MEPS) move the wedge only via hs[Q3,2000].
Verified scipy-free by `scripts/hs_shape_verify.py`. Q1/Q2/B50 unchanged.

Two honest consequences of the shift (narrative discipline — magnitude not preserved):
- **Cross-group spread collapsed, then re-opened with Q3 LOWEST.** ADR-0016 collapsed
  the 1988-base 3.5pp spread to 0.37pp; the ADR-0020 Q3 anchor revision re-opens it to
  ~1.4pp with Q3 the *smallest* wedge (1.8 vs ~3.2pp). The old "Q1/Medicaid hit hardest"
  ranking was largely the distorted 1988→2000 spline; the expected middle-squeeze /
  Q3-hardest reframe does NOT appear and the anchor revision moved Q3 *down*. Any
  revival is contingent on the Session-5 commercial-leg work — do not prejudge it.
- **pp shrinks but % rises** (U14): the smaller A&S 2000→2019 denominator (~21pp vs
  ~55pp) lifts "% dissolved" even as the wedge halves. 2000 is now the pre-registered
  denominator.

Legacy 1988→2019 sensitivity (current data; Tier-B/C 1988 anchors): Q1 +7.6/13.0%,
Q2 +5.3/9.6%, Q3 +4.1/7.0%, B50 +5.4/9.8%.

## Open methodological exposure

- **α=0.5 is a literature-anchored midpoint (ADR-0015).** Triangulates HCCI 2010s
  (~0.7), Sheiner-Malinovskaya / Hall-Jones (~0.6–0.7), and Cutler-style
  quality-adjusted lower bound. Reclassified Tier-B in `docs/ANCHOR_AUDIT.md`
  (Session F follow-on). Sensitivity over α ∈ {0.3, 0.5, 0.7} retained. Time-varying
  α(t) considered and deferred in ADR-0015.
- **2000 is the base year (ADR-0016), which raises the stakes on its anchors.** The
  payer-mix 2000 anchor is Tier-A (observed MEPS, ADR-0013). Session 4-B (ADR-0020,
  2026-06-12): hs[Q3,2000/2019] re-derived (CBO Pub 59509 + MEPS) → Tier-B; the
  2000–2019 hs interior now rides the observed BLS–BEA distributional-PCE SHAPE
  (Tier-B, SHAPE-only — expenditure-ranked, services-only, prototype) re-levelled
  onto the anchors. Remaining weak spot: `hs[Q1/Q2/B50,2000]` levels are still
  Tier-C spline-midpoints (trend-corroborated but not level-derived; the CBO
  income-denominator method fails as a consumption proxy below Q3).
- **Dickman 1988 Q1 anchor is Tier-B, not A — but now off the headline.** ADR-0016
  demotes 1988→2019 to a legacy sensitivity, so the Tier-B/C 1988 anchors no longer drive
  the headline. A future session may still attempt 1987 NMES microdata (ICPSR 6247, 6868)
  to restore a defensible 1988 view.
