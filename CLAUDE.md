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
| Q3 (mostly ESI) | +2.8 | 14.3% |
| B50 (pop-weighted) | +3.1 | 14.5% |

Two honest consequences of the shift (narrative discipline — magnitude not preserved):
- **Cross-group spread collapses** from 3.5pp (1988 base) to 0.37pp (2000 base): on the
  clean Tier-A window all groups face a near-identical ~3pp wedge. The old "Q1/Medicaid
  hit hardest" ranking was largely the distorted 1988→2000 spline. The expected
  middle-squeeze / Q3-hardest reframe does NOT yet appear (Q3 is the *smallest* wedge);
  it is contingent on the Session-3 admin-specific price leg, not the window shift.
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
- **2000 is now the base year (ADR-0016), which raises the stakes on its anchors.** The
  payer-mix 2000 anchor is Tier-A (observed MEPS, ADR-0013). The healthcare-share
  `hs[g,2000]` anchor is still Tier-C (spline-friendly midpoint) — the weakest input now
  sitting at the base year. Session 4 verdict (2026-06-12, `docs/HS_COVERAGE.md`):
  PASS-conditional — BLS–BEA distributional PCE gives the full concept annually
  2000–2023, Tier-B in a SHAPE-only role (expenditure-ranked, prototype); Session 4-B
  builds it and probes the 2000 level anchor.
- **Dickman 1988 Q1 anchor is Tier-B, not A — but now off the headline.** ADR-0016
  demotes 1988→2019 to a legacy sensitivity, so the Tier-B/C 1988 anchors no longer drive
  the headline. A future session may still attempt 1987 NMES microdata (ICPSR 6247, 6868)
  to restore a defensible 1988 view.
