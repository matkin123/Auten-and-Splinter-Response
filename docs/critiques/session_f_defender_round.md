# Session F follow-on — re-triage + defender round + user dispositions

**Date.** 2026-05-20 (Session F, same calendar day as the round-1 triage doc but a distinct logical session — see "What this is" below.)

**Inputs.**
- Round-1 triage: `docs/critiques/session_f_triage.md`.
- User-resurfaced α literature justification (2026-05-20 conversation; now formalized in ADR-0015).
- User scope clarification: the project is a narrow deflator critique of A&S, not a full distributional-accounting reframe.

**What this is.** A follow-on pass over the round-1 critique log after two pieces of new context arrived during the Session F conversation:

1. **The original literature triangulation for α = 0.5 was resurfaced.** It had been lost when V5/V6 transfer files were used to bootstrap this repository, and the round-1 triage attacked the missing-justification as a load-bearing gap. With the literature reasoning recovered and formalized in ADR-0015, the triage classification for the α critique (round-1 O1) collapses.

2. **The user clarified the project scope** during the defender-round discussion: the goal is "take A&S nominals at face value and re-deflate them by a basket that actually captures the inflation of the healthcare each group consumes." Several round-1 objections (O3 PSZ-asymmetry, O4 capital-owner-recipient, O7 NA-consistency, O9 employer-premium imputation, O12 inherited A&S positions) are narrowed out of scope by this clarification.

The doc has four sections:
1. **Re-triage table** — how each round-1 objection's severity changes after the new context.
2. **Defender round** — two-sided arguments for the surviving high-priority objections, with deliberate "where defense is weak" lines.
3. **Clarifying follow-ups** — deeper-dive responses to user questions on three of the defenses.
4. **User decisions and disposition** — what is closed, what is deferred, what is out of scope going into Session H.

---

## 1. Re-triage table

| ID | Round-1 claim (one line) | Round-1 severity | Re-triage severity | What changed |
| --- | --- | --- | --- | --- |
| O1 | α = 0.5 is unidentified | High | **Low** — Reject + Already flagged | ADR-0015 documents literature triangulation; α reclassified Tier-B in ANCHOR_AUDIT |
| O2 | KFF ≠ price; α-blend can't convert | High | High → **Closed via ADR-0015** | Defense is strong with ADR-0015 in place; user opted not to implement time-varying α(t) |
| O3 | Wedge framework should be applied to PSZ symmetrically | High | **Out of scope** | User scope clarification: deflator critique of A&S, not a PSZ comparison piece |
| O4 | Q3 wedge → capital owners, not provider payment | Med-High | **Defense not weak** | User: "the deflator A&S applies misses payer-mix-induced price heterogeneity" IS the framing |
| O5 | Disease-based / hedonic deflator places truth below BEA | High | High → **deferred to writeup limitations** | Memory entry `writeup-disease-based-deflators` captures handling guide |
| O6 | 1988-vs-2000/2019 framing inconsistency | High | High → **deferred** | Proposed remediation (ADR-0016 window shift to 2000→2019) deferred per user "skip Session G, move to Session H" directive |
| O7 | Group-specific deflators violate NA consistency (why healthcare not housing/food?) | Med-High | **Out of scope** | User scope clarification: not a full distributional-deflator program |
| O8 | No stated falsifying observation | Medium | Medium → writeup-stage | Unchanged |
| O9 | A&S nominal baseline embeds employer-premium imputation S&Z rejects | Med-High | **Low** | Post-follow-up correction: PSZ uses the same imputation rule as A&S; S&Z's critique is welfare-adjacent (scoped out by ADR-0014), not an alternative account-lens nominal. See O9 follow-up in §3. |
| O10 | Dickman 1988 Q1 spending share ≠ enrollee share | Medium | Medium → bundled with O6 | Bites at 1988 anchor; partially closes if window shifts (deferred with O6) |
| O11 | Real admin-price proxies (PFS/PPS/Medicaid FFS) are public; BEA is wrong proxy | Medium | Medium → limitations | Unchanged; persona itself flags this is in conservative direction (would *widen* the wedge) |
| O12 | Tax-unit / retained corp income inherited from A&S | Low-Med | **Out of scope** | Same scope clarification as O3, O7, O9 |

After re-triage, the surviving high-priority items going into the defender round were **O2, O3, O4, O5, O7, O9**. User scope clarifications and follow-up corrections later narrowed several of these. The Session H surface (round 2 of adversarial review) consists of the items not yet closed: **O5 (writeup), O6/O10 (deferred window question), O2 residuals (literature defense), O8 (writeup), O11 (writeup)**.

---

## 2. Defender round

For each high-priority critique surviving round-1 re-triage, a defense grounded in the same (or related) literature, followed by a deliberately blunt "where defense is weak" line. The weakness lines are the point of the exercise — motivated reasoning would defeat the purpose.

### O2 — "KFF is expenditure-per-enrollee, not a price; α-blend can't convert one into the other"

**Defense.** The model never claims KFF is a price index. It uses KFF as one of two inputs into a **blended** commercial measure: `commercial_price = pce_health^(1-α) · KFF^α`. The α-blend is precisely the decomposition the persona demands — it strips out a literature-calibrated share of the non-price content of premium growth and retains only the price component. The α = 0.5 weighting is sourced from HCCI 2014–2023 annual reports (commercial spending decomposes into ~60–90% price year by year, averaging ~70% for 2010–2019), Sheiner-Malinovskaya (Brookings 2016) and Hall-Jones (*QJE* 2007) (~60–70% price in total healthcare spending), corrected downward for Cutler-McClellan-Newhouse-Remler (*QJE* 1998) and Cutler-Rosen-Vijan (*NEJM* 2006) quality-adjustment evidence that pulls "true" price share below measured. The same Cooper-Craig-Gaynor-Van Reenen paper the persona cites against the model documents the structural ~50% commercial-vs-Medicare price-growth gap that the α-blended series preserves. The persona's "convert ×7.3 KFF into a price-only commercial factor" prescription is exactly what α = 0.5 does — it produces ~×4.50 over 1988→2019, or ~×3.4–5.9 across α ∈ {0.3, 0.7}. **Documented in ADR-0015.**

**Where defense is weak.** The model applies a **time-invariant α**. HCCI's own data shows year-by-year variation (91% price in 2019, lower in earlier years). A time-varying α(t) is the rigorous answer; α = 0.5 is the literature-anchored midpoint approximation. The persona is right that the sensitivity sweep bounds the answer but doesn't justify the central case — except that the central case *is* justified once the literature paragraph from ADR-0015 is visible. The defense rests entirely on that ADR being in place. (User decision: keep scalar α; the cost-benefit of time-varying α(t) is unfavorable — see §3 O2 follow-up.)

### O3 — "Wedge framework applies symmetrically to PSZ but the paper is silent"

**Defense.** The methodological framework is symmetric; the paper has a scope. The audience target (Capitalisn't, Bethany McLean, Luigi Zingales) is calibrated to the A&S headline because the A&S headline is currently the load-bearing claim in the public debate. PSZ-symmetric application can be acknowledged in the limitations section with a back-of-envelope sketch: applied to PSZ DINA, Medicaid imputations enter the bottom of the distribution at full government-spending dollar value and are deflated by aggregate PCE that grew faster than the Medicaid administered-price trajectory — implying PSZ *understates* B50 real stagnation. The wedge runs in opposite directions for the two frameworks; this is consistent with the personas' own observation that the framework is "framework-orthogonal." That's a strength of the framework, not a weakness — it doesn't pre-determine the political direction of the answer.

**Where defense is weak.** The defense collapses to "we acknowledged it in a footnote." If the sketch isn't actually computed and presented, the defense is hollow. The persona's *deeper* point — that selective application looks partisan even when it isn't — is real and isn't fully neutralized by a paragraph. A reader who wants the full PSZ-symmetric run gets only a directional sketch, which they can fairly call insufficient. (User decision: out of scope. The project is a narrow deflator critique of A&S; a PSZ comparison is a possible future extension but not v9 scope.)

### O4 — "Q3 wedge is monopoly rent flowing to capital owners, not a payment for healthcare"

**Defense.** This is account-lens-adjacent (where does the nominal dollar go?) but it's adjacent to a *different* account-lens question than ours. Our project asks: given A&S's nominal income figures, does the single PCE deflator A&S applies correctly capture the real-price exposure each income group faces? That's narrowly true regardless of where the gap dollar ultimately accrues. Cooper-Craig-Gaynor-Van Reenen (2019) document the structural gap between commercial and administered prices; that gap is what the model measures. The interpretation that "much of the Q3 wedge reflects a labor → capital transfer" strengthens the qualitative finding (commercial-price growth is paying for something other than care) and is named in the writeup limitations alongside the wedge result.

**Where defense was rated weak in round 1 — and the user correction.** I (Claude) originally flagged that the headline rhetoric "B50 real growth dissolves" depends on the framing that Q3 is *worse off* in a welfare-relevant sense, and that the persona could fairly say "your wedge is a hospital-system-rent measurement wearing a real-income-of-the-middle-class costume." **User clarified that this framing is exactly the intended one**: "'the deflator A&S applies misses payer-mix-induced price heterogeneity'" IS the framing. The defense as a *measurement* claim ("A&S applies the wrong deflator") is not weak; only the *welfare* interpretation of the wedge as "Q3 is worse off" would be weak, and that welfare interpretation is not what the project claims. The Cooper-rent observation enters the writeup as a *strengthening* footnote (commercial-price growth is paying for something other than care) rather than as a critique the model has to absorb.

### O5 — "Hedonic / disease-based literature places the right healthcare deflator below BEA"

**Defense.** The disease-based and quality-adjustment literature is asking a *level* question (what is the welfare-equivalent price of treating disease X?). Our deflator critique is asking a *spread* question (how does the nominal price each group faces differ from the aggregate PCE that A&S uses?). These can both be valid simultaneously. The cross-group wedge is what drives the headline, and the wedge between BEA, CPI Medical, and KFF is structurally a payer-mix story — even if all three series are above the "true" hedonic deflator, the spread between them is what matters for the critique. The BEA disease-based experimental index (Aizcorbe-Nestoriak 2011, Dunn-Rittmueller-Whitmire 2015) runs ~0.5–1.0 pp/yr below standard PCE Healthcare; the cross-group wedge survives.

**Where defense is weak.** The level claim does affect the headline framing. If "real" healthcare prices grew much less than any of our three series, then *every* income group's real income growth is higher than the model implies — A&S becomes *more* right about levels, even if our group-specific wedge is still real. The framing "X% of A&S's B50 growth dissolves" gets shakier because it depends on the choice of which absolute deflator level to anchor the comparison to. The defense survives as a methodological move ("we're measuring the spread") but not as a level-claim ("B50 households really had less real growth than A&S said"). (User decision: handle in writeup limitations; do not change the model. The writeup-stage guidance is captured in the memory entry `writeup-disease-based-deflators` — see §3 O5 follow-up for the layman's explanation that underpins it.)

### O7 — "Group-specific deflators violate national-accounting consistency; why healthcare and not housing/food?"

**Defense.** Healthcare has **structural payer-mix-induced price heterogeneity** that housing and food do not. The same procedure has a different price for a Medicaid enrollee, a Medicare enrollee, and a commercial enrollee — those are administered fee schedules vs negotiated rates, set by different mechanisms with different growth dynamics. Housing tenure (own vs rent) and food category (at-home vs away) shift consumer *baskets* across income groups, but the price growth *for any single category* (rents, bread) is broadly common — the landlord doesn't charge the Q1 tenant a different rent than the Q3 tenant for the same apartment. Healthcare's payer-mix asymmetry is institutionally distinct and warrants the structural exception.

**Where defense is weak.** The persona's deeper challenge stands: if the principle is right, the program is owed. We are picking one category — the one that most affects A&S's headline. A fair critic can say that's selective even when the structural mechanism is real. (User decision: out of scope. The project is a narrow deflator critique of A&S, not a full distributional-deflator program across all PCE categories.)

### O9 — "A&S nominal baseline embeds the employer-premium imputation that S&Z rejects"

**Defense (after correction — see §3 O9 follow-up).** The original round-1 defender treated this as an account-lens nominal-imputation objection, but the persona's framing was sleight-of-hand: **both A&S and PSZ impute employer premiums at premium-dollar value** in their pre-tax income series, following BEA NIPA labor-compensation conventions. The S&Z 2020 (NBER WP 27921) attack on A&S's ESI imputation is not "A&S uses premium-dollar imputation when PSZ doesn't" — it is that premium-dollar imputation (a rule PSZ also uses) overstates the welfare-equivalent value of the insurance contract the worker receives, due to loading, profit, admin overhead, and welfare wedge. This is welfare-adjacent (closer to the FHL 2019 / Hall-Jones 2007 territory that ADR-0014 scopes out) rather than an alternative account-lens nominal.

**Where defense is weak.** The Q3-specific exposure point — premium-dollar imputations have grown faster than wages, so Q3 compensation in both A&S and PSZ grows faster than wage-only measurement — is real, but it's a property of the BEA NIPA convention both frameworks use. It's not specifically about A&S, and the project's scope (accept A&S nominals at face value) explicitly takes onboard these inherited conventions. (User decision: out of scope. Same scope clarification as O3/O7/O12.)

---

## 3. Clarifying follow-ups

After the defender round, the user asked deeper questions on three of the defenses. The responses below are the substantive analytical content from that exchange.

### O2 follow-up — time-varying α(t) feasibility

**The structural identity.** α(t) is the fraction of `log(KFF_growth_t) − log(BEA_PCE_health_growth_t)` attributable to *price* in year t. A year-by-year series means measuring the commercial price growth and the commercial non-price growth separately for each year.

**Public data availability by window** (assuming a primary analysis window of 2000→2019; the table covers the alternative 1988-base window too):

| Window | Source | Tier | Notes |
| --- | --- | --- | --- |
| 2010–2023 | **HCCI Annual Reports / HCCUR** | **A** | Direct year-by-year decomposition of commercial ESI spending into price vs utilization, by service category. ~91% price in 2019; lower in recession-affected years. |
| 2003–2010 | **Aizcorbe-Liebman SCB (2015)** + **Dunn-Liebman-Shapiro SCB** | **B** | BEA reconciliation work that backed out commercial price vs utilization for the 2000s. Time series not continuously published; chained across 3-4 SCB articles with methodology seams. |
| 2000–2002 | **Smith-Heffler-Freeland Health Affairs** + CMS NHE methodology papers | **B/C** | Aggregate NHE decompositions; commercial-specific share would need a Tier-C assumption that commercial mirrored aggregate. |
| 1988–1999 | None at commercial-specific resolution | **C** | Effectively unavailable. Would need aggregate-NHE assumptions or constant-α segment. |

**Implementation complexity.** Moderate. Add `data/raw/hcci_price_utilization_2010_2023.csv` and `data/derived/alpha_t.csv`; update the deflator construction (currently scalar α) to consume α(t) as a series; update tests for the new shape; restructure sensitivity sweep to operate on scaled versions of the central α(t) series. **Effort: 1–2 days.**

**Honest read on what it buys.** HCCI shows α rising over time as utilization growth slowed post-2010. A central α(t) series likely averages ~0.55–0.65 for 2000–2019, slightly above the constant α = 0.5 — headline wedge magnitudes would tilt down modestly. The defensibility gain is real (Tier-A annual calibration for the recent half of the primary window).

**User decision.** Keep scalar α = 0.5. "The cost benefit isn't worth it. Since the aggregate value [of] alpha is roughly 0.5 over this period, let's just keep it." Codified in ADR-0015 §3.

### O5 follow-up — disease-based deflators in plain English

**What the standard indices measure.** BEA PCE Healthcare, BLS CPI Medical, and KFF EHBS all measure the price of *inputs* to healthcare — what does a hospital day cost, what does a primary-care visit cost, what does a health-insurance premium cost. They track those input prices through time.

**The problem.** Healthcare isn't really sold by inputs; it's sold by *treatment of a condition*. The mix of inputs used to treat a heart attack in 1988 was very different from the mix in 2019: more inpatient days then, more stents and medication now. The standard indices treat the 1988 hospital-day-heavy bundle and the 2019 stent-heavy bundle as two different things being priced separately — they don't ask "what does it cost to treat one heart attack today vs 1988?" They ask "what's the price of a hospital day today vs 1988?" and "what's the price of a stent today vs 1988?" as separate questions.

**The disease-based fix.** A disease-based price index holds the disease constant and asks: what does it cost to treat one episode of [heart attack / diabetes / breast cancer] today vs in some base year? The unit is *outcome*, not *input*. If medical technology has improved enough that 2019 heart-attack treatment is both cheaper *and* dramatically more effective than 1988 heart-attack treatment, a disease-based index captures that; an input-based index doesn't.

**The headline magnitudes.** Cutler-McClellan-Newhouse-Remler (1998) built such an index for heart attacks 1983–1994 and found the disease-based index grew **about 3 pp/yr slower** than the standard medical CPI. Aizcorbe-Nestoriak (2011) generalized this. BEA's experimental disease-based index (SCB 2015/2017/2018) runs about 0.5–1.0 pp/yr slower than standard BEA PCE Healthcare population-wide.

**Why the persona thinks this matters for us.** "Every one of your three deflators is an input-side index. They all overstate 'true' healthcare price growth. The 'right' deflator grows much more slowly than any of yours. If you used the right deflator, everyone's real healthcare growth would look much faster than your model implies — and A&S's choice to deflate by aggregate PCE (which embeds overstated healthcare prices) is less wrong than your critique says."

**Why it doesn't undermine the project.** Three reasons:

1. **The project measures a spread, not a level.** Even if all three input-side deflators overstate true price growth by some quality-adjustment correction, the spread between commercial-side and administered-side growth survives.
2. **Disease-based indices answer a different question.** Welfare/quality, adjacent to the WTP literature ADR-0014 scopes out. Our question is the narrower "is A&S applying a deflator that captures the price growth each group's basket actually faces?"
3. **KFF + α calibration is structurally better for the project's question.** The α-blend directly measures the price share of premium growth — exactly the structural identity needed for the cross-payer spread. Disease-based indices don't decompose by payer, so they can't answer the cross-group question.

**Writeup posture.** Lead with the *spread* framing. Avoid the *level* framing "B50 real growth dissolves" without qualification. One paragraph in limitations naming the disease-based literature and Boskin Commission alongside the welfare-lens scope-out from ADR-0014.

**Where this guidance lives going forward.** Memory entry `writeup-disease-based-deflators` was created in this commit for future writeup-stage Claude chats. Linked from `MEMORY.md`.

### O9 follow-up — PSZ treatment of employer-paid premiums (and correction of my earlier overclaim)

My round-1 defender treated the Distributional persona's invocation of S&Z 2020 as if S&Z rejects A&S's specific employer-premium imputation rule. **That was an overclaim.** The accurate picture:

**Both A&S and PSZ impute employer-paid premiums to workers at premium-dollar value** in their pre-tax income series. PSZ (2018 QJE) follows the BEA NIPA convention: employer-paid health insurance premiums are part of employee compensation, added to wages in factor income / pre-tax national income. Workers receive the premium-dollar value as an in-kind component of labor compensation. A&S does the same thing — premium-dollar imputation to the worker.

**Where A&S and PSZ actually differ** (not on ESI imputation):

| Dimension | A&S | PSZ |
| --- | --- | --- |
| ESI premium imputation rule | Worker gets premium dollars | Worker gets premium dollars (same) |
| Medicare imputation | Allocated by enrollment / age | Allocated by enrollment / age (similar) |
| Medicaid imputation | Allocated by recipient | Allocated by recipient (similar) |
| Tax unit | Tax unit | Adult equivalent |
| Undistributed corporate income | Smaller share to top, more spread | Larger share to top owners |
| Retained earnings, capital gains | Different rules | Different rules |
| Pass-through allocation | Different rules | Different rules |

**The actual S&Z 2020 critique of A&S on ESI** (NBER WP 27921 §4): not "A&S uses premium-dollar imputation when PSZ doesn't" — but "premium-dollar imputation in general (a rule PSZ also uses) overstates the welfare-equivalent value of the insurance contract the worker receives." This is welfare-adjacent, closer to FHL 2019 / Hall-Jones 2007 (ADR-0014 scoped-out territory) than to an alternative account-lens nominal.

**Net effect on the round-1 defender.** Round-1 O9 severity drops from Med-High to Low. The persona was reading S&Z slightly wrong (invoking a welfare critique as if it were a nominal-rule critique), and the round-1 defender propagated that error. The writeup limitations need one careful sentence distinguishing "PSZ uses a different imputation rule" (false) from "S&Z's welfare critique applies to A&S's and PSZ's imputations equally" (true).

**User decision.** Out of scope for v9 (same scope clarification as O3/O7/O12 — project is a narrow deflator critique of A&S, accepting inherited NIPA conventions).

---

## 4. User decisions and disposition

| ID | User decision | Disposition for Session H+ |
| --- | --- | --- |
| O1 | Closed by ADR-0015 (this commit) | **Closed** |
| O2 | Keep scalar α = 0.5. Time-varying α(t) not worth the cost. | **Closed via ADR-0015** (residual: if Session H attacks the literature triangulation, revisit time-varying) |
| O3 | Out of scope — project is narrow deflator critique of A&S. PSZ comparison may be a future extension. | **Out of scope** |
| O4 | "The deflator A&S applies misses payer-mix-induced price heterogeneity" IS the framing. Defense not weak. | **Closed (re-classified)** |
| O5 | Acknowledge in writeup limitations; do not change the model. Captured in memory entry `writeup-disease-based-deflators`. | **Deferred to writeup** |
| O6 | Window shift to 2000→2019 (proposed ADR-0016) deferred. User opted to skip Session G and move to Session H. | **Deferred** — Session H may re-surface |
| O7 | Out of scope — same scope clarification as O3. | **Out of scope** |
| O8 | Writeup-stage falsification criteria; not blocking. | **Deferred to writeup** |
| O9 | Out of scope — same scope clarification as O3. | **Out of scope** |
| O10 | Bundled with O6 deferral. Bites at 1988 anchor; partially closes if window shifts. | **Deferred** |
| O11 | Writeup-stage limitations note. Persona itself notes this is in conservative direction (would *widen* the wedge if implemented). | **Deferred to writeup** |
| O12 | Out of scope — same scope clarification as O3. | **Out of scope** |

**Net Session F outcome.** O1 closed via ADR-0015 (this commit). O4 closed via user clarification that the spread-framing IS the intended framing. O5 deferred to writeup via memory entry. O6 and O10 deferred per user "skip Session G, move to Session H" directive. O3, O7, O9, O12 narrowed out of scope by user scope clarification (the project is a narrow deflator critique). O8, O11 routed to writeup-stage limitations. Model code, anchors, tests unchanged.

---

## 5. Going into Session H

**Surviving open concerns to test in round 2.** Session H should be designed to probe whether new personas, attacking from different angles, converge on these issues or whether they surface entirely new ones:

1. **The deferred window question (O6 / O10).** The framing-inconsistency caveat in the 1988 payer-mix anchors is the largest internal-consistency gap that round 1 surfaced and the most likely round-2 attack point. If Session H personas attack it again, the case for ADR-0016 (window shift to 2000→2019) returns to the queue. The reasoning is captured in the deferred-decisions log below for the next chat to pick up.

2. **The literature triangulation behind α (O2 residual).** The Session F defense depends on ADR-0015 being read as authoritative. A Session H persona who attacks the triangulation directly — disputing, for example, whether HCCI's ~0.7 and Sheiner-Malinovskaya's ~0.65 are comparable measurements — would press here. If pressed effectively, the time-varying α(t) refusal in ADR-0015 §3 should be reconsidered.

3. **The spread-vs-level narrative tension (O5, O11).** Not an objection per se, but a writeup-stage tension between the defensible "spread between deflators" framing and the more rhetorical "B50 real growth dissolves" level framing. Session H personas attacking the level framing would press the writeup posture documented in `writeup-disease-based-deflators` memory.

**Surfaces round 1 mostly missed** (per the round-1 triage stopping-rule check) that round 2 might attack:
- The Tier-C `hs[g, t]` healthcare-share anchors (touched by Distributional D3 framing-inconsistency but the Tier-C midpoints themselves not engaged).
- The back-cast KFF 1989-1998 series from ADR-0012 (no round-1 persona attacked it).
- The B50-as-cohort vs. B50-as-period assumption (no round-1 persona raised).

If Session H surfaces objections that round 1 missed on these surfaces and that round 1's defenses don't cover, the model is not yet stable. If Session H plateaus on the same surfaces as round 1 with new framings, the cycle is converging and writeup-stage work can begin.

---

## 6. Deferred decisions log

Two decisions were proposed in Session F but explicitly deferred to a later session. Recorded here so the next Claude chat can pick them up without losing context.

### Deferred: ADR-0016 — primary analysis window shift to 2000→2019

**Proposed in.** Session F conversation, 2026-05-20.

**Status.** Deferred. User opted to skip Session G entirely (no model code changes) and move directly to Session H (adversarial-review round 2).

**The case for the shift** (summarized for whoever picks this up):

- **1988 KFF EHBS data is a backward chain, not a primary published series.** First published KFF value is 1999 ($5,791). The 1988–1998 series in this repo is derived from KFF-published benchmark rates (1989, 1990, 1996, 1998, 1999) chained with CMS NHE Table 21 per-enrollee PHI YoY growth for non-benchmark years. Tier-A by source-rate provenance but a *derived* series, not a primary observation.
- **1988 Q2/Q3 payer-mix anchors use a "median worker" framing inconsistent with 2000/2019 MEPS POVCAT anchors.** The ⚠️ caveat in `ANCHOR_AUDIT.md` payer-mix section; flagged by Distributional D3 as "the single most internally-inconsistent move."
- **2000 anchors are Tier-A across the board.** KFF published (1999 + 2000 values are real observations), MEPS HC POVCAT payer-mix (ADR-0013), CBO DHI alignment.
- **The cubic-spline path (ADR-0009) fits through heterogeneously-framed anchors** → overstates 1988→2000 admin-share growth → inflates Q3 wedge. The 2000 cut eliminates this entirely.
- **HCCI commercial price calibration window** overlaps half the 2000→2019 primary window directly (2010–2019); at 1988-base only a third of the window has Tier-A HCCI coverage.
- **Headline magnitudes.** Q1 wedge over 2000→2019: +3.4pp / **15%** of A&S B50 growth dissolved (vs +7.4pp / 13% at 1988-base). The percentage framing is *stronger* at 2000-base, not weaker — A&S's reported B50 growth is also smaller over 2000-2019.

**The cost of the shift.** One ADR (0016); CLAUDE.md "Headline result" table refresh; chart spec update; test pass to retire or quarantine the 1988-anchor regression tests; appendix note explaining why 1988 was originally chosen and why it isn't anymore. Estimated effort: ~1 day.

**Why deferred.** User opted to defer pending Session H feedback: if round 2 personas re-surface the framing-inconsistency objection, ADR-0016 returns to the queue. If they don't, the window question may be reconsidered as a writeup-stage choice (1988 vs 2000 as the headline framing).

### Deferred: Time-varying α(t)

**Proposed in.** Session F O2 follow-up conversation, 2026-05-20.

**Status.** Considered in ADR-0015 §3 and rejected on cost-benefit grounds (1-2 days implementation vs modest defensibility gain since the aggregate literature-implied α averages ≈ 0.5 over the full window). Documented in ADR-0015 §3 alternatives.

**Reopen if.** A Session H or later adversarial round attacks the time-invariant α assumption directly and the attack isn't deflected by the existing scalar-α literature triangulation.

---

## Files changed in this Session F follow-on commit

- `docs/decisions/0015-alpha-literature-justification.md` (new) — preserves the literature triangulation behind α = 0.5 that was lost in V5/V6 → repo migration. Reclassifies α from Tier-C to Tier-B.
- `docs/ANCHOR_AUDIT.md` — α tier reclassified C → B with reference to ADR-0015; "what would close the gaps" item 3 (HCCI calibration) marked superseded.
- `CLAUDE.md` — "Open methodological exposure" α line updated from "round-number default" to "literature-anchored midpoint" with ADR-0015 reference.
- `docs/critiques/session_f_defender_round.md` (this file).
- Memory: `writeup_disease_based_deflators.md` — handling guide for the O5 critique at writeup stage, auto-loaded for future Claude chats. Linked from `MEMORY.md`.

No model code, anchor values, or tests touched. pytest 69/69 expected to remain green.
