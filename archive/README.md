# Archive

Legacy transfer files from the chat-based workflow. **Do not edit.** These are source
material for the ADRs and docs in the new repo.

- `TRANSFER_FILE_V5.md` — pre-v6 long-form reference (literature review, A&S replication
  archive details, v5-era methodology appendix).
- `TRANSFER_FILE_V6.md` — end-v8 state. Includes the two open items now captured as
  Session A and Session B in `../NEXT_SESSIONS.md`.

When a Claude Code session needs context not in `../CLAUDE.md` or `../docs/`, check V6
first, then V5. Once content has been migrated into ADRs or docs, mark it as migrated in
the table below — do not edit the transfer files themselves.

## Migration status

| V5/V6 content | Migrated to | Status |
| --- | --- | --- |
| A&S replication archive structure (V5 §4) | `../docs/DATA_SOURCES.md` | ✓ |
| Tornqvist methodology (V5 §7) | ADR-0002 | ✓ |
| α-blend justification (V5 ledger) | ADR-0003 | ✓ |
| Dickman 1988 anchor (V5 ledger) | ADR-0004 | ✓ |
| Two-scenario reporting (V5 ledger) | ADR-0005 | ✓ |
| Q1/Q2/Q3/B50 panel decision (V6 ledger) | ADR-0006 | ✓ |
| V7 literature-shaped KFF chain | ADR-0007 (superseded) | ✓ |
| KFF data lineage clarification (V8 ledger) | ADR-0008 | ✓ |
| Benchmark-and-NHEA-indicator method (V8) | ADR-0009 | ✓ |
| 1988 base year with flag (V8) | ADR-0010 | ✓ |
| Citation hard rule (V8) | ADR-0011 | ✓ |
| Chart style spec (V6) | `../docs/STYLE_GUIDE.md` | ✓ |
| Headline result table (V6) | `../CLAUDE.md` | ✓ |
| Headline verified anchor values (V6) | `../tests/test_anchors.py` | ✓ |
| ANCHOR_AUDIT.md content (V6) | `../docs/ANCHOR_AUDIT.md` | pending port |
| Existing `src/` code (V8) | `../src/` | pending port |
| 2000-base headline numbers (V6) | unported (low priority) | — |
| Literature review (V5 §1-2) | unported (referenced as-needed) | — |
| DINA / fiscal income context (V5 §3) | unported (referenced as-needed) | — |

## Rule

Anything still listed "pending" or "unported" lives in the transfer files. Once you need
it, port it (don't paraphrase from memory) and tick the row.
