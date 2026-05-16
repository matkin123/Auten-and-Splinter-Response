# ADR-0006: Q1/Q2/Q3/B50 panels (replaces V5 D1–D5 deciles)

Date: 2026-04 (v6 chat)
Status: Active
Supersedes: V5 D1+D2 / D3+D4 / D5 decile structure

## Context

V5 used D1+D2 / D3+D4 / D5 deciles. This required computing derived residuals from A&S's
published quintile data, introducing arithmetic error and reviewer confusion. Q3 (median
worker, ESI-heavy) was not separately visualized — but Q3 is the most attackable group
for A&S, because ESI imputation does the most work there.

## Decision

Use A&S's published quintiles directly: Q1, Q2, Q3, plus the B50 aggregate. Four panels.
No derived residuals.

## Alternatives considered

- **Keep D1–D5.** Rejected — introduces arithmetic that adds nothing methodologically;
  A&S publish quintiles directly so use them.
- **Q1–Q5.** Rejected — Q4 and Q5 aren't the story. B50 is the headline.

## Consequences

- All 4 charts (Charts 1, 2, 3, 4) follow this structure.
- B50 is now an explicit panel, not just a footnote — strengthens the headline.
- Q3 panel makes the ESI-imputation attack legible.
