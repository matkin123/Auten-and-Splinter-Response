# /critique

Attack the current model state from the perspective of a named hostile reviewer. Do not
soften. The point is to surface real weaknesses, not to validate.

## Default reviewers

- **A&S themselves**: defending their JPE result. Likely lines: PCE captures actual
  consumer-paid prices, healthcare-share differences across quintiles are smaller than
  this critique claims, ESI imputation already corrects for the relevant story.
- **Piketty / Saez / Zucman**: agreeing the deflator matters but pushing for full
  DINA-style reconstruction. Likely lines: this critique still treats ESI imputed value
  as income, doesn't reach the underlying pre-tax/transfer story.
- **HCCI economist**: pushing α downward. Likely lines: HCCI commercial data shows
  most of post-2010 premium growth is utilization and quality, not price.
- **A health-economics referee (Cutler tradition)**: hedonic-adjustment line. Likely
  lines: nominal medical price indexes are known to overstate inflation by missing
  quality gains; the wedge is partly illusory.

## Workflow

1. **Pick a reviewer.** State who, and what their priors are.
2. **Identify the single strongest line of attack** against the current ADRs and model
   state. Quote the specific ADR or value being attacked.
3. **Identify the data or methodology change** that would close the attack.
4. **Classify:** is this an open issue (write a critique file in `docs/critiques/`) or
   already addressed (cite the resolving ADR)?
5. **If open**, the critique file must include:
   - Reviewer perspective
   - Claim
   - Severity (Low / Medium / High)
   - Resolution path
   - Blocking (yes / no)
6. **Do not produce a defense before fully articulating the attack.**

## Output discipline

Single critique per `/critique` invocation. If you find multiple lines of attack, finish
one, commit the critique file, then run `/critique` again for the next.
