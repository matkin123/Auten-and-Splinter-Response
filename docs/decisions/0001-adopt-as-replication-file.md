# ADR-0001: Adopt A&S replication file directly

Date: 2026-04 (v5)
Status: Active
Supersedes: none

## Context

A&S (2024) published their income tabulation from tax data. Reproducing it would require
SOI / IRS microdata access and adds no methodological value to our critique, which
attacks deflator choice, not income definition.

## Decision

Use A&S's published replication file `AutenSplinter-IncomeIneq.xlsx` directly. Accept
their nominal income figures (broad after-tax concept, P0–20 through Top 1%) as given.

## Alternatives considered

- **Independent re-tabulation from SOI microdata.** Rejected — duplicative effort that
  doesn't affect the deflator question.
- **Use PSZ income series.** Rejected — we want the cleanest possible "same income,
  different deflator" comparison.

## Citations / evidence

- Auten, G. & Splinter, D. (2024). "Income Inequality in the United States: Using Tax
  Data to Measure Long-Term Trends." *Journal of Political Economy* 132(7), 2179–2227.
  DOI: 10.1086/728741.
- Replication archive: https://github.com/johniselin-econ/evasion_inequality

## Consequences

- All nominal income figures are A&S's.
- Any error or omission in A&S's tabulation flows through unchanged.
- A&S cannot dismiss our critique on "you used the wrong income series" grounds.
