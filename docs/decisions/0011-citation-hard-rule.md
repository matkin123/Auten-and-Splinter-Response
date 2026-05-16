# ADR-0011: Citation hard rule

Date: 2026-05-14 (v8)
Status: Active
Supersedes: none

## Context

V7 audit discovered multiple fabricated values labeled "from KFF" that were actually
arithmetic products of KFF values (the phantom $2,200 1988 anchor, the literature-shaped
$2,930 chain). These were not malicious — they were sloppy provenance under chat-context
pressure. They are also the kind of thing A&S or PSZ would catch on review.

The chat-based workflow's failure mode was precisely this: ambiguity between "I extracted
this" and "I computed this from extractions." The repo-based workflow must close it.

## Decision

**Every numerical claim in the model, in charts, or in associated text either:**

1. **Cites a specific primary source** — exhibit, table, page, FRED series, URL — OR
2. **Is explicitly flagged as an estimate** with tier classification in
   `docs/ANCHOR_AUDIT.md`.

"From KFF" labels are forbidden on values that are arithmetic products of KFF values.
Either the value is in KFF's published exhibit, or the value is an estimate computed
from KFF inputs and must be classified.

## Alternatives considered

- **Soft rule with reviewer judgment.** Rejected — that's exactly the regime that produced
  the fabrications. The hard rule is the fix.

## Consequences

- All new constants entering the model must be added to `docs/ANCHOR_AUDIT.md` with tier
  classification before commit.
- Existing constants are audited (V8 audit complete for KFF; Sessions A and B will audit
  NHEA-derived and CBO/MEPS-derived values).
- Tests serve as the technical enforcement of named anchor values (`tests/test_anchors.py`).

## Open questions

- Pre-commit hook that fails if a `.py` file introduces a numeric literal not appearing in
  `ANCHOR_AUDIT.md`? Possible future automation; out of scope for v9.
