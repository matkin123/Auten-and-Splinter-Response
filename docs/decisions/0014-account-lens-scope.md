# ADR-0014: Account-lens scope; welfare-lens (WTP) explicitly out of scope

Date: 2026-05-18 (Session D follow-up)
Status: Active
Supersedes: none

## Context

The v9 adversarial-review cycle (Session D's literature library, Sessions E–H
of personas and triage) was set up to surface methodological objections to
our deflator critique of A&S 2024. While building the library, Entry 9
(Finkelstein, Hendren, Luttmer 2019, *JPE* 127(6) — "The Value of Medicaid")
was flagged as the entry most likely to produce a load-bearing methodology
fork: if Medicaid is valued at $0.20–$0.40 per dollar of government spending
by recipients, then a deflator-based reading of slow administered-price
growth as "Q1 getting more real consumption" is welfare-ambiguous.

This is the entry point to the broader **willingness-to-pay (WTP) literature**
on healthcare transfers — Finkelstein & McKnight on Medicare's welfare value,
Hall & Jones (2007) on the rising marginal utility of health spending, and
adjacent work on the wedge between the cost of public health insurance and
its consumption-equivalent value to recipients. That literature challenges
any nominal-dollar interpretation of healthcare consumption growth.

The project must decide whether the v9 critique cycle engages with that
literature as a methodological alternative or treats it as adjacent
scholarship that is acknowledged but not pursued.

## Decision

**This project takes the account-lens approach, not the welfare-lens
approach. The WTP literature is acknowledged as a limitation in any
write-up, but is explicitly out of scope as a methodology to engage with.**

In one sentence: we ask "if you accept A&S's nominal income figures, what
real-growth number falls out when you deflate each group by its own
payer-weighted basket?" We do not ask "what is the welfare-equivalent
consumption gain represented by those nominal dollars?"

## Scope boundary

**In scope (account-lens).**
- A&S nominal income series, accepted as published.
- Group-specific deflators built from payer-mix-weighted price series.
- Sensitivity over α, payer-mix anchors, and 1988-anchor scenarios.
- The wedge between A&S's single-PCE real-growth claim and our
  re-deflated real-growth claim.

**Out of scope (welfare-lens).**
- WTP-based scaling of Medicaid or Medicare nominal dollars before
  deflating. (E.g., applying FHL's 0.2–0.4 discount factor to Q1
  Medicaid-financed consumption.)
- Hall & Jones-style arguments that healthcare consumption growth
  reflects rising marginal utility of health, and therefore any deflator
  comparison is the wrong question.
- Any framework that re-weights nominal healthcare dollars by their
  consumption-equivalent welfare value.

## Why this scope, not a wider one

1. **Audience match.** The target audience (Capitalisn't / Bethany McLean /
   Luigi Zingales) is calibrated to a deflator-choice argument about A&S's
   single-deflator headline. The wedge that argument produces is concrete,
   reproducible, and has a clean structure (which group, which payer,
   which price series). A WTP-rescaling argument is conceptually deeper but
   shifts the conversation from "A&S got the deflator wrong" to "the
   nominal numbers themselves don't mean what you think" — a different and
   less audience-tractable claim.

2. **Methodological coherence.** A deflator critique that accepts A&S
   nominal income but rejects A&S deflator is a clean methodological move.
   A critique that rejects both the nominal accounting *and* the deflator
   becomes a "throw out the whole framework" argument, which loses the
   force of the surgical critique and lands closer to the PSZ
   alternative-framework position.

3. **Defensibility under review.** Treating Medicaid-financed consumption
   at its account-lens value (cost-equivalent dollars) is what A&S, PSZ,
   CBO DHI, and the BEA NIPAs all do. Adopting that convention puts the
   burden of justification on the welfare-lens critic, not on us. If we
   incorporated WTP scaling we would have to defend a specific scaling
   factor, year by year, group by group — a much larger empirical surface.

4. **Empirical tractability.** WTP factors are estimated for specific
   programs at specific points in time (FHL 2019 is one experiment in one
   state in one decade). Time-varying WTP weights for Medicaid + Medicare
   + ESI + OOP from 1988 to 2019 do not exist in the literature.
   Integrating WTP scaling would require either constant weights (which
   the WTP literature itself does not support) or an empirical
   construction we are not equipped to defend.

## How this surfaces in the write-up

The WTP literature is **named** in the limitations section of any public
write-up: "A separate body of work (Finkelstein, Hendren, Luttmer 2019;
Hall and Jones 2007) questions the welfare value of healthcare transfers
and would complicate the welfare interpretation of our findings; that
debate is acknowledged but not engaged with here." This makes clear that
the omission is deliberate and informed, not an oversight.

## Consequences for the v9 critique cycle

- **Session E (persona drafting).** The distributional-referee persona
  is told that welfare-lens objections are *acknowledged* by the project
  but *not engaged with*, and that the persona should focus on
  account-lens objections (e.g., framing inconsistency in payer-mix
  anchors, POVCAT-blend issues, sensitivity to α). If the persona
  generates a WTP-style critique anyway, Session F triage classifies it
  "Acknowledged limitation — out of scope by ADR-0014" rather than
  treating it as a load-bearing fork.
- **Literature library Entry 9 (FHL 2019).** Updated to mark
  out-of-scope-by-design. Kept in the library because the project
  acknowledges the literature; not used to ground persona objections.
- **Round-2 candidate Hall & Jones (2007).** Removed from the round-2
  candidate list in the library; the welfare-lens debate is settled at
  the scope level.

## Alternatives considered

- **Engage with WTP partially.** Add a sensitivity-table column for
  WTP-discounted Q1 consumption (e.g., scale Q1 Medicaid spending by 0.3
  before deflating). *Rejected:* opens the door to debates about which
  WTP factor to use, year-varying factors, and Medicare/ESI/OOP WTP
  values — none of which the literature settles cleanly. Introduces more
  attack surface than it closes.
- **Welfare-lens as the primary frame.** *Rejected:* shifts the project
  from a deflator critique to a healthcare-welfare critique. Out of step
  with the audience and the analytical move that motivated the project.
- **Silent on WTP.** *Rejected:* would invite the objection "did you
  consider FHL?" from any reviewer who knows the literature. Explicit
  acknowledgment + scope-out is the defensible posture.

## Citations / evidence

- Finkelstein, Hendren, Luttmer (2019), "The Value of Medicaid: Interpreting
  Results from the Oregon Health Insurance Experiment," *JPE* 127(6):2836–
  2874 — the WTP literature entry point. See literature library Entry 9.
- Hall and Jones (2007), "The Value of Life and the Rise in Health
  Spending," *QJE* 122(1):39–72 — adjacent welfare-of-health-spending
  argument. Out of scope by this ADR.
- CLAUDE.md: "We accept every nominal income figure A&S report. The
  critique is about deflator choice only." This ADR elaborates that
  scope to additionally rule out welfare-lens re-interpretations of
  the nominal series.

## Open questions

None at the scope-decision level. A future project — separate from this
one — could productively engage the welfare-lens framework against A&S
and against this project's deflator critique. That is not a v9 task and
not a Capitalisn't write-up task.
