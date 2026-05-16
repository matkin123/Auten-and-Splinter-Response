# /sensitivity

Run the α sensitivity sweep over {0.0, 0.3, 0.5, 0.7, 1.0} and report.

## Steps

1. **For each α in {0.0, 0.3, 0.5, 0.7, 1.0}:**
   - Run `python src/sensitivity.py --alpha=$α` (or equivalent in your build).
   - Capture the headline wedges per group (Q1, Q2, Q3, B50) at 2019 vs 1988.

2. **Produce a table:**

   | α   | Q1 wedge (pp) | Q2 wedge (pp) | Q3 wedge (pp) | B50 wedge (pp) |
   | --- | --- | --- | --- | --- |
   | 0.0 |  |  |  |  |
   | 0.3 |  |  |  |  |
   | 0.5 |  |  |  |  |
   | 0.7 |  |  |  |  |
   | 1.0 |  |  |  |  |

3. **Flag any value that diverges > 10%** from the α=0.5 baseline ratio without an ADR
   justifying the divergence. This is a sanity check, not a hard rule — large
   sensitivities at the boundaries (α=0 and α=1) are expected.

4. **Save the table** to `output/sensitivity/sensitivity-<YYYY-MM-DD>.md` and report.

## Robustness defense

The critique's defensible bracket is **α ∈ [0.3, 0.7]**. The headline reports α=0.5.
If the headline disappears outside [0.3, 0.7], the result is fragile and should be
restated more carefully — *not* hidden.

## Do NOT

- Change α=0.5 as the baseline without writing an ADR superseding ADR-0003.
- Drop α=0 or α=1 from the sweep because they look bad — those are the bounds.
- Round wedge values to whole numbers; report to 0.1 pp precision.
