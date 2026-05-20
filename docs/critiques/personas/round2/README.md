# Round 2 — adversarial review (Session H)

## What this directory is

Three reviewer-persona prompts for the **second** round of the v9
adversarial-review cycle. Round 1 (`../chicago_skeptic.md`,
`../health_econ.md`, `../distributional_referee.md`) was generated in
Session E and triaged in Session F (`../../session_f_triage.md`,
`../../session_f_defender_round.md`). Round 2 is generated in Session H.

The round-2 personas attack the model from angles round 1 did not press.
The convergence test from the v9 plan:

> If new objections converge with round 1's surviving issues, those are
> real. If they're entirely new, round 1 missed things and the model
> isn't stable yet.

This means the round-2 personas are *not* primed to attack the surviving
round-1 items (O5 spread-vs-level, O6/O10 framing inconsistency, O8
falsifier, O11 admin-price proxy, O2-residual α triangulation). They are
designed to come from genuinely different angles. Where convergence
happens anyway, that is the real signal.

## Persona design (different surfaces than round 1)

| Round-1 persona | Surface attacked |
| --- | --- |
| Chicago skeptic | Theoretical defense of A&S single-deflator choice; methodological discipline |
| Health-econ methodologist | Measurement layer of each price series (KFF, CPI Medical, BEA PCE Healthcare) |
| Distributional referee | Internal consistency of the account-lens scope; nominal-baseline inheritance |

| Round-2 persona | Surface attacked (new in round 2) |
| --- | --- |
| **Replication / data-infrastructure skeptic** (`replication_skeptic.md`) | The *data construction* beneath the framework: KFF 1988–1998 back-chain (ADR-0012), cubic spline through Tier-C `hs[g, t]` anchors, B50-as-period vs B50-as-cohort composition, one-at-a-time vs joint sensitivity |
| **National-accounts / aggregation referee** (`national_accounts_referee.md`) | *Aggregation identity*: do the group-specific deflators sum back to BEA PCE Healthcare? α-triangulation rigor across heterogeneous measurement objects (HCCI commercial-only + Sheiner-Malinovskaya aggregate + Cutler hedonic). Implicit BEA-as-proxy choice |
| **Long-run quantitative-history skeptic** (`long_run_historian.md`) | *Magnitude prior* and headline rhetoric: is 5–8 pp big or small for a deflator-choice critique? Does "X% of B50 growth dissolves" survive once spread-not-level framing is honest? What positive claim survives the accumulated Session F scope narrowings? |

## Scope guards inherited from Session F

Round-2 personas must respect the following narrowings, recorded in
`session_f_defender_round.md`. The user clarified the project scope during
that session, and several round-1 objections were classified out of scope
on that basis. Round 2 personas should not re-litigate these:

1. **ADR-0014 — welfare-lens / WTP arguments are out of scope.** No
   Finkelstein-Hendren-Luttmer, Hall and Jones, or any
   Medicaid-WTP-rescale-by-0.2-to-0.4 critique.
2. **The project is a narrow deflator critique of A&S, not a PSZ
   comparison.** PSZ-symmetric application is acknowledged in limitations
   but the model does not re-execute DINA.
3. **The project is not a NIPA-program-wide deflator program.** The
   "why healthcare and not housing/food?" challenge is acknowledged as a
   structural-exception argument; the program-wide demand is out of scope.
4. **The model accepts A&S nominal income figures at face value.** The
   S&Z 2020 critique of A&S's employer-premium imputation is welfare-
   adjacent (per the round-1 follow-up correction); the project does not
   engage with alternative nominal-imputation rules, tax-unit choices, or
   undistributed-corporate-income treatment.
5. **The intended framing is "the deflator A&S applies misses payer-mix-
   induced price heterogeneity" — a spread claim, not a level claim.** The
   Q3 wedge does not require Q3 to be welfare-worse-off; "B50 real growth
   dissolves" is shorthand for the spread between A&S's single deflator
   and the payer-mix-aware deflator.

Each persona file restates these guards inline; a fresh-session reader of
the prompt does not need to read this README first.

## How to use these prompts

Identical procedure to round 1:

1. Open a fresh Claude (or other capable LLM) session.
2. Paste the prompt block from one persona file — from "You are…" through
   the end of the output template. Do not paste the file header or this
   README.
3. The persona returns a critique in the structured-output template.
4. Save the response to `responses/<persona>_response.md`.
5. Repeat for the other two personas, each in its own fresh session.

When all three responses are in, the next session triages them parallel to
`session_f_triage.md`: unique-objection log, severity, classification, fix
path, and a convergence check against round 1.

## Stopping rule (from `v9_plan` memory)

- If round-2 personas converge on the same surfaces as round 1 with new
  framings, the cycle is **converging** → writeup-stage work can begin
  (Sessions I/J).
- If round-2 personas surface objections that round 1 missed *and* whose
  defenses are not already in the round-1 / Session F record, the model
  is **not yet stable** → round 3.
- Surfaces round 1 mostly missed that round 2 deliberately probes:
  Tier-C `hs[g, t]` healthcare-share anchors, the back-cast KFF 1989–1998
  series from ADR-0012, B50-as-cohort vs B50-as-period. If round 2 finds
  load-bearing problems on these surfaces, treat that as a "round 1
  missed things" signal even if no other surface lights up.

## Library grounding

Round 2 reuses `../../literature_library.md` entries 1, 4, 5, 6, 7, 8
from round 1 and adds entries 10 (Aguiar & Bils 2015), 11 (Dunn-Liebman-
Shapiro 2015/2018), and 12 (Gordon 2016). The persona-to-entries mapping
is at the bottom of the library file.
