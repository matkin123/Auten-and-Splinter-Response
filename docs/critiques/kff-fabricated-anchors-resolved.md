# KFF 1988 anchor was fabricated, downstream chain was wrong

Status: Resolved (ADR-0008, ADR-0009, ADR-0011)
Severity: High
Source: V7 self-audit, V8 verification.

## Claim

V5/V6 used a 1988 KFF family-premium anchor of $2,200, labeled "from KFF." V7 audit
found the value was fabricated — not in any KFF publication. V7 fix used a literature-
shaped chain producing $2,930, but V8 found this too was not KFF-published. KFF
publishes no level pre-1999; only growth rates for 1988, 1989, 1990, 1993, 1996, 1998.

## Stakes

The fabricated 1988 anchor inflated the 1988→2019 cumulative ratio to ×9.4 (V5) or
×7.0 (V7). After audit and re-anchoring at 1999=$5,791 with NHEA-indicator
back-chaining, the cumulative ratio settles closer to the value implied by
KFF/HIAA-published benchmark growth rates throughout the segment.

More importantly: the citation rule was being silently violated. Any reviewer asking
"where does $2,200 come from in KFF?" would have surfaced the issue immediately.

## Resolution path

Three coordinated ADRs:

- **ADR-0008** clarifies which years are KFF-canonical and which are growth-rate-only.
- **ADR-0009** adopts benchmark-and-NHEA-indicator interpolation.
- **ADR-0011** institutes the citation hard rule preventing recurrence.

Implementation: Session A.

## Status detail

Resolved at the methodology level by ADRs 0008/0009/0011. Implementation-resolved when
Session A is merged, ADR-0012 is finalized, and `tests/test_kff_chain.py` is green.
