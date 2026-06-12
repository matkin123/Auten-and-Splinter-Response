# Next Sessions — 2000→2019 redesign

**This file supersedes the prior Sessions A/B/C plan (completed, end-v8) and the
stale "Current state (end-v8) → Session A/B/C" references in CLAUDE.md. Ignore those;
this is the live roadmap, agreed 2026-06-11.**

Each numbered session = one Claude Code chat = one PR (CLAUDE.md rule 4). Do not
combine. Session 1 is complete (ADR-0016, committed); Session 2 is locked and ready to
run next. Sessions 3 and 4 are
data-exploration sessions (verdict, not code). Session 5 is a method bake-off (Fable).
Session 6 rebuilds.

This redesign moves the project from a 1988→2019 level critique to a **2000→2019,
21st-century, distributional** critique, and replaces the two weakest model legs
(admin price proxy; commercial price proxy) and the two weakest inputs (payer mix;
healthcare share) with higher-quality data where it exists — or honest exploration
verdicts where it does not.

---

## Governing principles (read before any session)

1. **Two-axis data audit (NON-NEGOTIABLE).** Score every candidate source on
   **(1) coverage of the target concept** and **(2) quality**, *separately*. The
   tier follows the **weaker** axis. Stellar quality on 50% of the concept is NOT
   Tier-A/B — it is a coverage failure and must be labelled as one, in plain numbers
   ("covers X% of spend"). This principle exists because an earlier plan tried to call
   a hospital+physician admin index (Tier-A quality, ~51% coverage) "Tier-A/B." That
   is dishonest. Do not repeat it.
2. **One session, one PR.** New ADR for any methodology change (CLAUDE.md rule 2).
3. **No numerical claim without a citation** (ADR-0011). Else flag as an estimate in
   `docs/ANCHOR_AUDIT.md` with the correct (weaker-axis) tier.
4. **Narrative discipline.** Get each input honest first; let the headline follow the
   numbers. Do NOT preserve the current headline magnitude. The expected reframe: from
   "B50 real growth overstated 10–15%, bottom hit hardest" to a **distributional
   "middle-squeeze / commercially-exposed groups hit hardest"** claim that *refines*
   A&S rather than refuting them. With admin-specific prices on a 2000 base, the
   Q1/Medicaid wedge shrinks toward zero and the Q3/ESI middle becomes hardest-hit;
   aggregate B50 magnitude shrinks. Expected and intended — do not fight it.

## Standing blockers (true as of 2026-06-11)

- **`pytest` cannot run.** The conda env has a NumPy 2.4.4 / scipy / OpenBLAS ABI
  break (`libopenblas.0.dylib` missing). Test-green verification is blocked until the
  env is repaired. Repairing it touches shared state — **ask the user before doing
  so.** scipy-free scripts (csv/math/numpy) run fine; the endpoint-only verification
  pattern in `scripts/medicare_admin_sensitivity.py` is the workaround.
- **Uncommitted on-disk work from the Session-H-follow-on chat.** Written to disk but
  NOT committed (the user said do not commit): `docs/decisions/0017-medicare-admin-price-proxy.md`,
  edits to `src/prices_real.py` (`medicare_admin_price()`), edits to `src/deflators.py`
  (`admin_price_source=` selector), two Tier-C rows in `docs/ANCHOR_AUDIT.md`, and
  `scripts/medicare_admin_sensitivity.py`. ADR-0017 stays unpublished/on-disk — see the
  Session 3 fallback note for how to handle it.

---

## Session 1 — Window shift to 2000→2019 (ADR-0016) — DONE (committed)

**Type:** model + ADR. Smallest change; unblocks everything. Run this first.

**Goal.** Retire 1988 as the headline window; adopt 2000→2019. Data-driven on both
sides: the 1988 payer anchor is a Tier-B estimate (Dickman Q1), there is no usable
pre-1998 commercial-price-ratio anchor, and 1988→2000 is the segment most distorted by
the 12-year spline gap. A 21st-century scope is fully defensible and still a strong
claim.

**Read first:** CLAUDE.md; `docs/decisions/0010-1988-base-year.md`;
`docs/critiques/session_h_triage.md` U1 + U14 + fix-item-1 (this is the deferred
ADR-0016 those items call for); `docs/ANCHOR_AUDIT.md` item 5 (the framing-
inconsistency caveat that is the *reason* for the shift).

**Do.** Write ADR-0016 (window shift, justified on data quality + the audit caveat).
Re-point default `base_year` to 2000 in `deflators.py` headline reporting. Keep 1988
runnable as a legacy sensitivity, not headline. Refresh CLAUDE.md "Headline result" to
lead with 2000→2019. Quarantine/retire 1988-anchor regression tests **with ADR
justification only** (CLAUDE.md rule 3).

**Out of scope:** payer-mix rebuild (S2), price legs (S3/S5), hs (S4).

**Resume prompt:**
```
Read CLAUDE.md and NEXT_SESSIONS.md. Execute Session 1 only (window shift to
2000->2019, ADR-0016). Read docs/decisions/0010-1988-base-year.md and
docs/critiques/session_h_triage.md (U1, U14, fix-item-1) first. Write ADR-0016,
re-point the headline window to 2000, demote 1988 to a sensitivity, refresh the
CLAUDE.md headline table. One logical change, one PR. Do NOT touch the price legs,
payer mix, or hs. Note pytest is currently un-runnable (broken scipy env) — verify
analytically / via scipy-free endpoint script and say so.
```

---

## Session 2 — Annual CBO payer mix (own ADR) — DONE (ADR-0018)

**Outcome.** CBO Pub 59509 promoted to the payer-mix SHAPE input; MEPS keeps the
LEVELS via a piecewise-linear offset (exact at anchors, so the headline wedge is
unchanged). OOP stays on the MEPS spline (CBO has none). `build_payer_extended` adds
the Q4/Q5/within-top-splits/Top1 panel. Verified pandas/scipy-free by
`scripts/cbo_payer_verify.py` (pytest still blocked by the NumPy ABI break).

**Type:** model + ADR. The cleanest win; the data is already in the repo.

**Goal.** Promote the annual CBO files (`data/raw/cbo_59509_comp_ibtt_1979_2020.csv`,
`cbo_57061_…`, + `means_tested` siblings) from test-only cross-validation to **model
input**. They carry `medicare` / `employer_contrib_health_ins` / `medicaid_and_chip`
by quintile AND top-1%, every year 2000–2019. Replace the 3-anchor cubic-spline payer
mix in `src/shares_and_payer.py` with the observed annual CBO **time-path/shape**,
**level-anchored to MEPS** at 2000 and 2019.

**Two-axis note.** CBO is annual + full-quintile (coverage: strong) but on a
*premiums/contributions* basis, ~20pp off the MEPS *expenditure* basis (quality/
concept-fit caveat). So CBO supplies the **shape**, MEPS supplies the **levels**.
Document this explicitly.

**Bonus.** This unlocks an all-deciles + top-1% panel for free.

**Read first:** CLAUDE.md; `docs/decisions/0013-cbo-meps-anchors.md`;
`tests/test_payer_mix.py` (current CBO usage, MEPS anchors, the ±20pp basis test).

**Do.** Wire CBO annual into `build_payer`; MEPS-anchor at 2000/2019; new ADR recording
the shape-vs-level split and basis caveat; update `test_payer_mix.py` verified values
**with ADR justification**.

**Out of scope:** hs (S4), price legs (S3/S5).

**Resume prompt:**
```
Read CLAUDE.md and NEXT_SESSIONS.md. Execute Session 2 only (annual CBO payer mix).
Read docs/decisions/0013-cbo-meps-anchors.md and tests/test_payer_mix.py first.
Promote the annual CBO comp_ibtt files from test-only to a model input in
src/shares_and_payer.py: use CBO for the annual 2000-2019 SHAPE, level-anchored to
MEPS at 2000 and 2019. Document the premiums-vs-expenditure basis (~20pp) caveat. Add
the all-deciles + top-1% panel. New ADR. Update test_payer_mix.py only with ADR
justification. One PR. pytest is un-runnable (broken env) — verify via scipy-free
means and say so.
```

---

## Session 3 — Admin price: DATA EXPLORATION (not index-building) — DONE (2026-06-12)

**Outcome.** Verdict: **FAIL — informative** (see `docs/ADMIN_PRICE_COVERAGE.md`).
Medicare slice: near-comprehensive — CMS "Actual Regulation Market Basket Updates"
(IPPS/SNF FY2000→, OPPS CY2001→, HHA FY2002→, IRF/LTCH FY2003→, IPF 2007→, ESRD
bundled 2012→) + the documented PFS conversion-factor history (CY2000→, near-flat
2002–2019) cover ~85% of 2019 Medicare PHC; Part D (~14%) is not administered at
all; MA proxied by FFS prices with citation (Trish; Pelech). Medicaid slice: ≥85% of
Medicaid PHC has NO national annual price series (hospital 36%, HCBS 23%, nursing
10%); only physician fees (14%) are observed, as snapshot ratios in 8 survey years
(Urban/Zuckerman); ~69% MCO penetration makes the gap structural. **~44% of combined
administered spend is unpriceable from primary series → fallback to ADR-0017**, to be
published in a follow-on session as the Tier-C coverage-complete admin floor — with
one upgrade found this session: δ for the Medicare portion is now computable from
primary series (actual updates × NHE Medicare setting weights) rather than
literature-anchored. ADR-0017 remains on disk, uncommitted.

**Type:** exploration + verdict. **Deliverable is a coverage map + feasibility
verdict, NOT a number and NOT an index this session.**

**Goal.** Find out whether we can build a **genuinely comprehensive** administered-
price path. CF + IPPS market basket is Tier-A *quality* but covers only ~51% of NHE
(hospital ~31% + physician ~20%) and is silent on the other ~49% (Rx ~9%, nursing/SNF,
home health, dental, other professional, DME). Per the two-axis principle, a two-
component index would be a coverage failure and must NOT be called Tier-A/B.

**Most promising lead to test:** CMS publishes a **market-basket update factor for
nearly every Medicare setting** — IPPS (inpatient), OPPS (outpatient), SNF, home
health, hospice, ESRD, the **MEI** for physicians, **ASP** for Part B drugs. Weighted
by Medicare spending shares, that could approach full *Medicare* coverage. Open holes
to probe honestly: **Medicaid** (state-set fee schedules — is there any national
index?) and the non-Medicare administered slice.

**Two-axis gate (the pass/fail test):** S3 *succeeds* if it demonstrates comprehensive
coverage at credible quality on **both** axes. It *fails informatively* if it confirms
a meaningful share of administered spend is genuinely unobtainable as a price series —
in which case the fallback below is what the model uses.

**FALLBACK (user-specified).** If comprehensive admin coverage proves unobtainable,
fall back to **ADR-0017, which stays on disk and unpublished as a backup**: it prices
the admin leg as **all-payer BEA discounted by a constant differential** (called δ in
the ADR; the user refers to it as β) —
`admin[y] = pce_health[y]·exp((δ/100)·(2019−y))`, already wired as
`prices_real.medicare_admin_price()` +
`deflators.build_deflators(admin_price_source='medicare', medicare_delta_pp=…)`. Why
it's a *good* fallback under the two-axis lens: **full coverage** (a haircut on the
comprehensive all-payer index) with **weak identification** of the haircut size
(Tier-C) — the opposite failure mode from a bottom-up index, and the band
{0.3, 0.5, 0.8} honestly brackets the uncertainty rather than silently omitting half
of spend. **Promotion rule:** S3 finds a comprehensive index → supersede ADR-0017 and
fold the wiring into the S3 ADR. S3 fails → publish ADR-0017 as the documented Tier-C
coverage-complete admin floor. **Do NOT commit ADR-0017 pre-emptively.**

**Read first:** CLAUDE.md; this file's two-axis principle;
`docs/decisions/0017-medicare-admin-price-proxy.md` (on disk, uncommitted);
`docs/critiques/session_h_triage.md` U10 (BEA-as-admin-proxy critique).

**Out of scope:** building the final index this session; the commercial leg (S5);
hs (S4).

**Resume prompt:**
```
Read CLAUDE.md and NEXT_SESSIONS.md (esp. the two-axis data-audit principle).
Execute Session 3: DATA EXPLORATION for a COMPREHENSIVE administered-price index. Do
NOT build an index and do NOT assign a tier this session. Map which administered
settings have a credible price/market-basket series (CMS IPPS, OPPS, SNF, HHA,
hospice, ESRD, MEI for physicians, ASP for Part B drugs; Medicaid FFS), what % of NHE
administered spend each covers, and at what quality. Produce a coverage map +
feasibility verdict: can we cover ~all administered spend, or not? If a meaningful
share is genuinely unobtainable, say so plainly — then the model falls back to the
on-disk, unpublished ADR-0017 (BEA discounted by delta/beta); do not commit it
pre-emptively. Read docs/decisions/0017-medicare-admin-price-proxy.md and
session_h_triage.md U10.
```

---

## Session 3-B — Publish ADR-0017 with the Medicare-side δ upgrade

**Type:** model + ADR publication. The consequence of the Session 3 verdict.

**Goal.** Publish the on-disk ADR-0017 fallback as the documented Tier-C
coverage-complete admin floor, upgraded per `docs/ADMIN_PRICE_COVERAGE.md` §5:
compute δ_Medicare from primary series (CMS actual regulation market basket updates ×
NHE Medicare setting weights, PFS conversion factor for the physician leg — recipe
notes in §5), keep δ_Medicaid bracketed, and revise ADR-0017's "Why δ is
literature-anchored" section accordingly before committing it. Commit the reserved
wiring (`src/prices_real.py`, `src/deflators.py`, `scripts/medicare_admin_sensitivity.py`,
the two ANCHOR_AUDIT rows) in the same PR — it is one logical change. Download the
§6 source files into `data/raw/` and register them in `docs/DATA_SOURCES.md`.
Flag Part D (~14% of 2019 Medicare PHC, not administered) in the ADR and payer-mix
discussion. ADR-0017's number is already assigned and immutable; if a separate new
ADR is needed, its number = highest on disk + 1.

**Read first:** CLAUDE.md; `docs/ADMIN_PRICE_COVERAGE.md` (esp. §5 recipe notes);
`docs/decisions/0017-medicare-admin-price-proxy.md`; `docs/critiques/session_h_triage.md` U10/U18.

**Out of scope:** the commercial leg (S5), hs (S4), charts.

**Resume prompt:**
```
Read CLAUDE.md and NEXT_SESSIONS.md. Execute Session 3-B only: publish ADR-0017 as
the Tier-C coverage-complete admin floor, per the Session 3 verdict. Read
docs/ADMIN_PRICE_COVERAGE.md fully first — §5 has the recipe: compute delta_Medicare
from primary series (CMS actual-regulation market-basket updates with the
less-productivity rows from FY2012, raw MB before; actual PFS conversion-factor
updates NOT the MEI; NHE Medicare setting weights; compare to BEA PCE-Health
DHLCRG3A086NBEA over 2000->2019). Download sources from the coverage doc §6 into
data/raw/ and register in DATA_SOURCES.md. Revise ADR-0017's identification section,
then commit it together with the reserved working-tree wiring (src/prices_real.py,
src/deflators.py, scripts/medicare_admin_sensitivity.py, the 2 ANCHOR_AUDIT rows) as
one PR. Flag Part D (~14% of 2019 Medicare PHC) as non-administered. pytest is
un-runnable (NumPy ABI break) — verify scipy-free via the endpoint script and say so.
Never git add -A; add files by name.
```

---

## Session 3-C — Group-specific blended δ: does Q1 reopen as hardest-hit? — DONE (2026-06-12, ADR-0019)

**Outcome.** **No — and the hypothesis sign was backwards.** Built the group-specific
blend `δ_g = w_med·0.25 + w_mcd·δ_Medicaid + w_oth·0.25` with MEPS-observed admin
sub-shares (Q1 Medicaid 0.458 vs Q3 0.154) and swept δ_Medicaid 0.25→0.8. On the 2000
headline base Q1's wedge *falls* (2.11→1.03) and the Q1−Q3 spread grows *more* negative
(−0.33→−1.28pp): a larger Medicaid discount means Medicaid prices grew even slower, so
the Medicaid-heavy basket inflated less and A&S overstated Q1 *less* → smaller wedge.
Q1 never overtakes Q3 in [0.25, 0.8]; Q1 could only reopen under δ_Medicaid < δ_Medicare,
which the institutions rule out. So the plausible institutional case (δ_Medicaid ≥
δ_Medicare) **reinforces** the Q3/ESI middle-squeeze rather than reopening bottom-hardest.
Default headline byte-for-byte unchanged (BEA; parity reproduces ADR-0017). Verified
scipy-free by `scripts/blended_admin_sensitivity.py` (pytest/matplotlib still blocked by
the NumPy ABI break). Chart renderer `src/blended_delta_chart.py` pending env repair.

**Type:** model + ADR. Tests whether the cross-group spread that collapsed under the
window shift re-emerges once Medicaid is allowed its own administered-price differential.

**The question this answers.** ADR-0017 set δ_Medicare ≈ 0.25 pp/yr from primary series,
but the model applies that *single* δ to the **combined** admin leg (`admin = Medicare +
Medicaid + Other` in `src/shares_and_payer.py`), which silently assumes δ_Medicaid =
δ_Medicare = 0.25. That assumption is doing real work: on the 2000 base the cross-group
wedge spread collapsed to ~0.37pp (all groups ~3pp; CLAUDE.md headline note), and the
expected "Q1/Medicaid hardest-hit" ranking vanished. **That collapse was computed under a
uniform δ.** There are concrete institutional reasons δ_Medicaid would exceed δ_Medicare
(Medicaid has no statutory market-basket escalator; it is procyclical and was cut/frozen
in the 2001–03 and 2008–12 state-budget crises inside this very window; MCO capitation is
a standing downward lever), all pointing the same way: Medicaid prices grew *slower* than
Medicare → fell further below all-payer PCE → δ_Medicaid ≥ δ_Medicare. Because Q1 is
Medicaid-heavy and Q3 is Medicare-heavy, a larger δ_Medicaid discounts Q1's basket harder
and would **re-open the spread from a defensible institutional difference, not a window
artifact.** δ_Medicaid is unidentified (Session 3 coverage failure — no national annual
Medicaid price series), so it cannot be *computed* like δ_Medicare; it must stay a swept
scenario knob. This session turns "is Q1 actually hardest?" into a one-chart sensitivity
on that single knob.

**Goal.**
1. Split each group's combined admin leg into a **Medicare sub-share and a Medicaid
   sub-share** — `w_Medicare,g` and `w_Medicaid,g` (with `w_Medicare,g + w_Medicaid,g +
   w_other,g = 1` of the admin fraction). The source data already separates them: CBO Pub
   59509 (`medicare` vs `medicaid_and_chip`, see the loaders in `src/shares_and_payer.py`
   ~lines 223–263) and MEPS HC source-of-payment (Medicare vs Medicaid vs Other). Derive
   the sub-shares by group/quintile at the 2000 and 2019 anchors; this is a SHAPE input,
   tier it per the two-axis principle.
2. Wire a **group-specific blended differential**
   `δ_g = w_Medicare,g·δ_Medicare + w_Medicaid,g·δ_Medicaid + w_other,g·δ_Medicare`
   (treat the small "Other" admin slice as Medicare-like; flag it). Keep δ_Medicare = 0.25
   fixed (ADR-0017). Leave **δ_Medicaid as a single swept parameter.**
3. **Sweep δ_Medicaid from 0.25 (parity) → 0.5 → 0.8** (the existing ADR-0017 Medicaid
   brackets) and report how much **cross-group wedge spread (Q1 vs Q3, and the full
   Q1/Q2/Q3/B50 ranking) re-emerges** as δ_Medicaid climbs. Produce **one chart**: x-axis
   δ_Medicaid 0.25→0.8, y-axis each group's wedge (pp), so the reader sees exactly where
   (if ever) Q1 overtakes Q3.
4. Write **ADR-0019** (methodology change: from a single admin δ to a group-specific
   blended δ_g). Number = highest ADR on disk + 1 — verify by counting `docs/decisions/`
   (0018 is currently highest → 0019). State plainly that δ_Medicaid remains unidentified
   and is therefore a scenario knob, that the central case is still parity (δ_Medicaid =
   0.25), and that the blend only *re-weights* an admitted uncertainty onto the groups that
   actually carry Medicaid.

**Discipline (read [[narrative-discipline]] / CLAUDE.md).** Do NOT assert that Q1 reopens
as hardest until the sweep shows it; report the honest threshold (the δ_Medicaid value at
which Q1 overtakes Q3, if any) and whether that value is institutionally plausible. Do NOT
change the default headline: the default build must stay δ_Medicaid = δ_Medicare = 0.25
parity so the committed headline table is byte-for-byte unchanged — the blend is an
additive sensitivity knob (mirror how `admin_price_source='bea'` defaults in
`src/deflators.py`), not a new baseline.

**Read first:** CLAUDE.md; `docs/decisions/0017-medicare-admin-price-proxy.md`;
`docs/decisions/0018-cbo-annual-payer-shape.md`; `docs/ADMIN_PRICE_COVERAGE.md` §3 (the
Medicaid coverage failure); the admin-leg construction and CBO/MEPS payer loaders in
`src/shares_and_payer.py`; `src/prices_real.py` (`medicare_admin_price`) and
`src/deflators.py` (`build_deflators`, `medicare_delta_pp`); `docs/ANCHOR_AUDIT.md`.

**Out of scope:** the commercial leg (S5), hs (S4), a new Medicaid *price series* (it does
not exist — that is the whole premise), the final narrative (S6).

**Resume prompt:**
```
Read CLAUDE.md and NEXT_SESSIONS.md, then docs/decisions/0017-medicare-admin-price-proxy.md
and docs/ADMIN_PRICE_COVERAGE.md §3. Execute Session 3-C only.

Context: ADR-0017 fixed delta_Medicare ~= 0.25 pp/yr (Medicare administered price growth
below BEA all-payer PCE-Health, 2000->2019) from primary CMS series. But the model applies
that single delta to the COMBINED admin leg (admin = Medicare + Medicaid + Other in
src/shares_and_payer.py), which assumes delta_Medicaid = delta_Medicare = 0.25. That uniform
assumption is why the cross-group wedge spread collapsed to ~0.37pp on the 2000 base and the
"Q1/Medicaid hardest" ranking vanished. delta_Medicaid is unidentified (no national annual
Medicaid price series -- the Session 3 coverage failure), but institutional mechanics
(Medicaid has no statutory escalator, was frozen/cut in the 2001-03 and 2008-12 state-budget
crises, MCO capitation pressure) predict delta_Medicaid >= delta_Medicare, which would load
onto Medicaid-heavy Q1 and re-open the spread.

Task:
1. Split each group's combined admin fraction into a Medicare sub-share w_Medicare,g and a
   Medicaid sub-share w_Medicaid,g (plus a small Other) at the 2000 and 2019 anchors. The
   source data separates them: CBO Pub 59509 (medicare vs medicaid_and_chip) and MEPS HC
   source-of-payment -- see the loaders in src/shares_and_payer.py. This is a SHAPE input;
   tier it on the two-axis (coverage AND quality) principle.
2. Wire a group-specific blended differential:
      delta_g = w_Medicare,g * 0.25 + w_Medicaid,g * delta_Medicaid + w_other,g * 0.25
   Keep delta_Medicare = 0.25 fixed; leave delta_Medicaid as a single swept parameter.
3. Sweep delta_Medicaid from 0.25 (parity) -> 0.5 -> 0.8 (the ADR-0017 Medicaid brackets)
   and report how much cross-group wedge spread (Q1 vs Q3, full Q1/Q2/Q3/B50 ranking)
   re-emerges. Produce ONE chart: x = delta_Medicaid 0.25..0.8, y = each group's wedge (pp).
   Report the honest threshold at which Q1 overtakes Q3, if any, and whether it is plausible.
4. Write ADR-0019 (methodology change: single admin delta -> group-specific blended delta_g).
   Verify the number by counting docs/decisions/ (0018 highest -> 0019). State that
   delta_Medicaid stays unidentified / a scenario knob, central case is parity (0.25), and
   the default headline build is UNCHANGED (delta_Medicaid default = 0.25, byte-for-byte) --
   the blend is an additive sensitivity, like admin_price_source='bea' defaults.

Do NOT assert Q1 reopens as hardest until the sweep shows it -- follow the numbers, do not
preserve headline magnitude. pytest is un-runnable (NumPy ABI break) -- verify scipy-free via
an endpoint/standalone script and say so. Never git add -A; add files by name. One PR.
```

---

## Session 4 — Healthcare share hs[g,t]: DATA-AVAILABILITY EXPLORATION — DONE (2026-06-12)

**Outcome.** Verdict: **PASS — conditional** (see `docs/HS_COVERAGE.md`). The BLS–BEA
prototype **Distribution of Personal Consumption Expenditures** (Garner et al.) is the
only source covering the full target concept — all-payer health numerator (OOP +
employer + Medicare/Medicaid, imputed from CMS NHE + MEPS-IC to PCE scope) ÷ total
consumption denominator — for every quantile, annual **2000–2023**. Weak axis: groups
are deciles of *equivalized expenditure* (CUs), not income-ranked tax units (reranking
is material: ~50% same-decile agreement, ~25% >1 quintile apart per Gindelsky-Martin),
plus prototype status and an imputation-heavy numerator (raw CE captures only 5–16% of
PCE health). Tier follows the weaker axis → **Tier-B, SHAPE role only**: annual
2000–2019 path, level-anchored at the existing income-ranked 2000/2019 anchors
(ADR-0018 pattern). All other candidates fail coverage outright: standard CEX = OOP
basis (~20% of concept; income-quintile health shares 9.3→6.6% vs all-payer ~24→12%);
MEPS = no consumption denominator; CBO = no OOP, income denominator; the income-ranked
joint DPI×PCE product publishes no health category. Build deferred to Session 4-B
(BLS bot-blocks scripted download — files must be pulled manually).

**Type:** exploration + verdict. Highest-leverage weak link (it multiplies the entire
healthcare basket in Step 4), so it runs before the commercial-leg work.

**Goal.** Find out whether we can upgrade `hs[g,t]` from 3 estimated Tier-C anchors (no
annual observed source — the single weakest variable in the model; see
`session_h_triage.md` U2) toward the gold standard: **observed health-share-of-
consumption by income quintile, annual, 2000–2019.** This needs aggressive, creative
public-data sourcing — be an expert at finding credible public data.

**Candidate sources to investigate (best-first, not exhaustive):**
- **CEX (BLS Consumer Expenditure Survey) by income quintile** — closest thing to
  observed health-share-of-consumption by income group, annual. Prime target.
- **MEPS** total health expenditure ÷ income/consumption by income group.
- **CBO income + imputed health-benefit dollars** as a denominator cross-check.
- Anything else credible the web surfaces — Aguiar–Bils (Entry 10 in the lit library)
  is the methodological benchmark for a consumption-share-by-quintile build.

**Two-axis gate:** a source covering all quintiles but only 3 years, OR all years but
only the aggregate, **fails coverage** and must be labelled as such. The verdict:
which source (if any) gives full quintile × annual coverage at credible quality?

**Read first:** CLAUDE.md; two-axis principle; `docs/critiques/session_h_triage.md` U2;
current `hs_anchors_*` in `src/shares_and_payer.py`; `docs/ANCHOR_AUDIT.md` (hs Tier-C
rows).

**Out of scope:** building the upgraded hs series this session if extraction is
non-trivial (exploration first); price legs.

**Resume prompt:**
```
Read CLAUDE.md and NEXT_SESSIONS.md (esp. the two-axis data-audit principle). Execute
Session 4: DATA-AVAILABILITY EXPLORATION for hs[g,t] (healthcare share of consumption
by income quintile). hs is currently the weakest input: 3 estimated Tier-C anchors, no
annual source. Be an expert, creative public-data scraper. Target: observed health-
share-of-consumption by income quintile, annual 2000-2019. Investigate CEX-by-quintile
(prime), MEPS, CBO-imputed-benefit denominators, and anything else credible. For each:
report coverage (quintiles x years) AND quality SEPARATELY; the tier follows the weaker
axis. Deliver a sourcing verdict: which source (if any) reaches full quintile x annual
coverage credibly? Read session_h_triage.md U2 and the current hs anchors in
src/shares_and_payer.py.
```

---

## Session 4-B — Build the hs[g,t] shape upgrade (distributional PCE) — DONE (2026-06-12, ADR-0020)

**Type:** model + ADR. The consequence of the Session 4 verdict.

**Outcome (2026-06-12).** Two decisions in ADR-0020. (1) **Q3 anchor conflict resolved
by revising the anchors, not the shape**: the old falling pair (0.180→0.165) conflicted
in sign with every observed 2000→2019 series (dPCE expenditure-ranked +3.3pp, NIPA
aggregate +3.6pp, income-ranked CBO partial +5.3pp); re-derived with one consistent
method — hs[Q3,Y] = (Medicare + Medicaid/CHIP + ESI premiums)/(1 − OOP share) ÷ CBO
income after transfers & taxes — giving **hs[Q3] = [0.155, 0.140, 0.187]**, Tier-B at
both years (the old 2019 anchor's Medicaid exclusion was a post-ACA concept error).
Method NOT extended to Q1/Q2/B50 levels (income fails as a consumption proxy below
Q3); their anchors stay Tier-C, now trend-corroborated. (2) **build_hs 2000–2019
interior now rides the observed dPCE annual SHAPE** re-levelled by piecewise-linear
offset (ADR-0018 pattern), anchor-exact to 1e-12; pre-2000 spline untouched.
**Headline: Q3 wedge 2.81→1.79pp (9.1% dissolved); Q1/Q2/B50 unchanged** — all price
indexes are rebased 2019=100, so the endpoint wedge depends on hs only at the base
year; the shape is wedge-neutral by construction, and the Q3 move traces entirely to
hs[Q3,2000] 0.18→0.14. The anticipated middle-squeeze did NOT appear (Q3 now smallest);
reported honestly, contingent on Session 5. U2 diagnostic: legacy quadratic interior
missed the observed path by up to 4.23pp (Q1) / 3.67pp (Q3). Verified scipy-free by
`scripts/hs_shape_verify.py` (all assertions pass); regression locks in
`tests/test_hs_shape.py` (un-runnable until the NumPy env repair).

**Prerequisite — CLEARED (2026-06-12):** the user manually downloaded
`distributional-pce-2000-2023.xlsx` (March 2025 version); it sits in `data/raw/`
(gitignored). Contents verified — see `docs/HS_COVERAGE.md` §5 items 1–2: health
care is line 16 (services only; drugs NOT separable), decile columns are
shares-of-category-total, `Total` column is national $B matching NIPA.

**Goal.** Execute `docs/HS_COVERAGE.md` §5: sum the published health service + drug
categories to PCE-health scope (verify against NIPA 2.4.5); map expenditure deciles to
Q1/Q2/Q3/B50 without relabeling them as income quantiles; replace the 2000–2019
between-anchor cubic spline in `build_hs` with the prototype's annual SHAPE,
level-anchored exactly at the existing income-ranked 2000/2019 anchors (piecewise
offset, ADR-0018 pattern) so anchor-year values — and hence the headline wedge — are
unchanged by construction. Keep 1988-window legacy behavior untouched. New ADR
(number = highest on disk + 1); register sources in `docs/DATA_SOURCES.md`; new
Tier-B shape rows in `docs/ANCHOR_AUDIT.md`; U2 robustness comparison (spline vs
linear vs observed shape) as a diagnostic script. Probe the Tier-C `hs[g,2000]` level
anchor against the prototype's 2000 levels + the CBO-2000 hand-derivation; upgrade
only with citation.

**Read first:** CLAUDE.md; `docs/HS_COVERAGE.md` (esp. §3 caveats, §5 recipe);
`docs/decisions/0018-cbo-annual-payer-shape.md` (the shape/level pattern);
`src/shares_and_payer.py` (`build_hs`, `hs_anchors_*`); `session_h_triage.md` U2.

**Out of scope:** commercial leg (S5), payer mix, 1988 anchors, charts/narrative (S6).

**Resume prompt:**
```
Read CLAUDE.md and NEXT_SESSIONS.md, then docs/HS_COVERAGE.md fully (esp. §5 recipe
items 1-2 and the post-download finding in item 5). Execute Session 4-B only: upgrade
hs[g,t] from the 3-anchor cubic spline to the BLS-BEA distributional-PCE annual SHAPE
(2000-2019), level-anchored at the income-ranked 2000/2019 anchors. The source file
data/raw/distributional-pce-2000-2023.xlsx is already downloaded and verified
(table1data sheet; health = line 16, SERVICES ONLY -- drugs not separable, document
that exclusion; decile columns are shares of category total; Total column is national
$B). FIRST resolve the Q3 anchor conflict (HS_COVERAGE.md §5 item 5): observed Q3
share RISES +3.3pp 2000->2019 while the model's Q3 anchors FALL 18.0->16.5 -- decide
with citations whether the Tier-B hs[Q3,2019] and Tier-C hs[Q3,2000] anchors survive
before forcing a shape through them; do not manufacture a U2-style artifact. Then map
expenditure deciles to Q1(D1-2)/Q2(D3-4)/Q3(D5-6)/B50(D1-5); never relabel expenditure
quantiles as income quantiles -- state the ranking-basis caveat wherever used. New ADR
(highest on disk + 1), DATA_SOURCES + ANCHOR_AUDIT registration (Tier-B shape rows),
U2 spline-vs-linear-vs-observed robustness diagnostic. Keep the 1988 legacy window
untouched. pytest is un-runnable (NumPy ABI break) -- verify scipy-free via an
endpoint script and say so. Never git add -A; add files by name. One PR.
```

---

## Session 5 — Commercial leg: METHOD BAKE-OFF (Fable model)

**Type:** open-ended expert adversarial review. **No code; converge on the best method
first.** Use the **Fable** model for this session.

**Goal.** Decide how to price the commercial leg. Do NOT presume the answer is the
RAND-style ratio OR the existing KFF×α. Run an open-ended, multi-economist adversarial
review of **KFF×α vs RAND-style commercial-to-Medicare ratio vs a possible third
method**, attacking each, converging on the genuinely best concept (may be none of the
two named).

**If α is retained, it must become time-varying α(t).** We have high-quality data on
commercial-relative-to-Medicare price growth (at least in recent years) from **HCCI**,
so a constant α leaves identification on the table. The *how* and the
sourcing/documentation upgrade are specified in `docs/critiques/session_h_triage.md` →
**"Recommended fix-priority order" item 3** (ADR-0015 §2 revision): name the object α
identifies; calibrate against **HCCI as the primary anchor**, Aizcorbe-Liebman SCB
chain as secondary; move Cooper to "consistent with"; **drop Cutler from the α
triangulation** (category error — see U11 — it belongs in writeup limitations); and
**reconsider the time-varying α(t) refusal in ADR-0015 §3** per the Session F deferred-
decisions note. See also U9 and U18 for the asymmetric-bias structural attack the
method must survive.

**Scope caveats the ratio method must own if chosen:** RAND ratios are *hospital*
prices (~31% of spend); physician ratio is much smaller (~120–140% vs hospital ~240%);
treat as a 2000/2019 two-anchor spread instrument, not an annual series; retire α for
the relative comparison. These coverage limits are exactly the two-axis concern — name
them.

**Read first:** CLAUDE.md; `docs/decisions/0003-alpha-blend-kff-toward-bea.md`;
`docs/decisions/0015-alpha-literature-justification.md`;
`docs/critiques/session_h_triage.md` U8, U9, U11, U18 + fix-item-3;
`docs/critiques/literature_library.md`.

**Out of scope:** implementing the chosen method (a follow-on build session once the
bake-off converges).

**Resume prompt:**
```
Read CLAUDE.md and NEXT_SESSIONS.md. Execute Session 5: an open-ended, expert, multi-
economist BAKE-OFF of the commercial price leg — KFF x alpha vs a RAND-style
commercial-to-Medicare ratio vs a possible third method. Use the Fable model. Attack
each method from multiple economist personas; converge on the best concept (may be
none of the two named). If alpha is retained it MUST become time-varying alpha(t)
using HCCI commercial-vs-Medicare price-growth data — follow
docs/critiques/session_h_triage.md "Recommended fix-priority order" item 3 (ADR-0015
§2 revision: HCCI primary, drop Cutler, reconsider alpha(t)) and read U8/U9/U11/U18.
No code this session — converge on method first. Read ADR-0003, ADR-0015, and the
literature library.
```

---

## Session 6 — Rebuild + reframed narrative

**Type:** build + narrative. Runs after the legs/inputs from S1–S5 are settled.

**Goal.** Re-run the model with the upgraded inputs, regenerate diagnostic charts, and
write the reframed **"middle-squeeze / commercially-exposed hardest-hit"** narrative
honestly (per the narrative-discipline principle). Document the headline delta vs the
old end-v8 table in `docs/ANCHOR_AUDIT.md`.

**Read first:** CLAUDE.md; `docs/STYLE_GUIDE.md`; all ADRs written in S1–S5.

**Resume prompt:**
```
Read CLAUDE.md, NEXT_SESSIONS.md, docs/STYLE_GUIDE.md, and every ADR written in
Sessions 1-5. Execute Session 6: rebuild the model with the upgraded inputs,
regenerate charts, and write the reframed distributional narrative (middle-squeeze /
commercially-exposed groups hardest-hit on a 2000-2019 base). Do not preserve the old
headline magnitude — follow the numbers. Document the before/after delta in
ANCHOR_AUDIT.md. One PR.
```

---

## ADR ledger for this block

- **ADR-0016** — window shift to 2000→2019 (Session 1).
- **ADR-0018** — annual CBO payer mix, MEPS-anchored (Session 2). DONE.
- **ADR-0017** — Medicare BEA-discount admin fallback. ON DISK, UNPUBLISHED. Session 3
  verdict (2026-06-12): comprehensive-admin exploration FAILED (Medicaid hole) → publish
  ADR-0017 in a follow-on session as the Tier-C coverage-complete admin floor, folding in
  the Medicare-side δ identification upgrade from `docs/ADMIN_PRICE_COVERAGE.md` §5.
- **ADR-00xx** — comprehensive admin-price index (Session 3 verdict: NOT feasible; no ADR).
- **ADR-0019** — group-specific blended δ_g (Session 3-C). DONE. Split the admin leg into
  Medicare/Medicaid sub-shares per group, swept δ_Medicaid 0.25→0.8. **Finding: Q1 does
  NOT reopen as hardest — a larger Medicaid discount shrinks Q1's wedge and strengthens
  the Q3 middle-squeeze.** Default stays parity (δ_Medicaid = 0.25), headline unchanged.
- **ADR-0020** — hs[g,t] dPCE shape + Q3 anchor revision (Session 4-B). DONE
  (2026-06-12). Q3 anchors re-derived [0.155, 0.140, 0.187] (old falling pair
  sign-conflicted with every observed series); 2000–2019 hs interior = observed
  dPCE shape re-levelled (Tier-B SHAPE-only). **Headline: Q3 wedge 2.81→1.79pp;
  Q1/Q2/B50 unchanged (shape is wedge-neutral; only hs[Q3,2000] moves the wedge).**
- **ADR-0015 §2 revision** + new commercial-leg ADR (Session 5, after the bake-off).
