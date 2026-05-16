# ADR-0007: V7 literature-shaped KFF 1988–1998 chain

Date: 2026-04 (v7)
Status: **Superseded by ADR-0009**
Supersedes: V5 phantom $2,200 anchor + geometric interpolation

## Context

V7 audit discovered the original $2,200 1988 KFF anchor was fabricated. Initial fix used
a literature-shaped chain combining GAO HEHS-97-122 + Health Affairs 1991 estimates,
producing a 1988 level of $2,930. Cumulative 1988→2019 corrected from ×9.4 to ×7.0.

## Decision (now superseded)

Use literature-shaped chain anchored at 1988 = $2,930.

## Why superseded

V8 critique: even $2,930 is **not** a KFF-published level. KFF publishes only growth
rates for 1988–1990 (Exhibit 1.2 of 2002 EHBS), and no levels pre-1999. Any "$X in 1988"
is an external construct.

ADR-0009 replaces this with benchmark-and-NHEA-indicator interpolation.

## Historical value

This ADR is retained for audit trail only. **The V7 chain values are NOT used in the
current model.** Anyone reviewing pre-v8 charts should know the values reflected this
superseded chain.
