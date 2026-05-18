# Critiques

One file per open or resolved critique. File naming: `<short-slug>.md`.

A "critique" is a methodological challenge — usually surfaced via `/critique` or by
external review — that doesn't yet have a resolution path captured in an ADR. Once the
critique is addressed, link to the resolving ADR and mark Status: Resolved.

## Adjacent reference docs

- `literature_library.md` — published methodological literature used to ground the v9
  adversarial-review personas (Session D output, feeds Session E). Not a critique file;
  it is the substrate from which Session-E critiques will be generated.

## Format

```markdown
# <Critique title>

Status: Open | Resolved (ADR-NNNN)
Severity: Low | Medium | High
Source: Reviewer name / chat session / self-audit / external review

## Claim
What the critic argues.

## Stakes
What changes in the headline result if the critic is right.

## Resolution path
What data extraction or methodology change closes the issue.

## Status detail
If resolved: link to resolving ADR and one-line summary.
If open: blocking? what work is needed?
```

## Currently open

(empty as of repo init — Session A and B have placeholder ADRs in `../decisions/`;
create critique files only for issues raised but not yet committed to a resolution path.)

## Currently resolved

- `tornqvist-constant-weights-resolved.md` — example, see file.
- `kff-fabricated-anchors-resolved.md` — example, see file.
