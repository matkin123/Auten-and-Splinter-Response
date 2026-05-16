# /new-adr

Create a new ADR file in `docs/decisions/`.

## Workflow

1. **Find the highest existing ADR number** in `docs/decisions/` and increment by one.
2. **Filename:** `NNNN-<kebab-case-title>.md` (zero-padded to 4 digits).
3. **Use the template:** `docs/decisions/ADR-template.md`.
4. **Fill in every section.** Do not leave "TBD" except in placeholder ADRs explicitly
   marked `Status: Proposed` that a named future session will finalize (see ADR-0012,
   ADR-0013 for the pattern).
5. **If this supersedes an existing ADR:**
   - In the old ADR: change Status to `Superseded by ADR-NNNN`, add a link.
   - In the new ADR: set `Supersedes: ADR-NNNN`.
6. **Update `CLAUDE.md`** if the new ADR introduces a convention or changes the "Current
   state" section.

## When NOT to write an ADR

- Typos, formatting, refactors.
- Test-only changes.
- New constant added but methodology unchanged → add to `docs/ANCHOR_AUDIT.md` only.
- Bug fixes that don't change methodology → commit message is enough.

ADRs are for **methodology, data, or architectural decisions** that future sessions need
to understand and respect. They are not a changelog.

## Output discipline

One ADR per invocation. End the session after committing it.
