"""
α Sensitivity Analysis (Action 5 of priority list).

Runs the full model at α ∈ {0.0, 0.3, 0.5, 0.7, 1.0} for both anchor scenarios
and both base years (1988, 2000). Produces a table of:
   gap_pp at 2019 (PCE-indexed − alt-indexed)
   share_dissolved (gap / A&S growth)

For each (α, group, scenario, base_year) cell.

Output:
   sensitivity_results.csv (long format)
   sensitivity_table.txt (formatted pivot tables)
"""
import sys
import pandas as pd
import numpy as np
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import deflators
from paths import DATA_DERIVED

ALPHAS = [0.0, 0.3, 0.5, 0.7, 1.0]
SCENARIOS = ['dickman_revised', 'transfer_v5']
BASE_YEARS = [1988, 2000]
GROUPS = ['Q1', 'Q2', 'Q3', 'B50']

OUT_DIR = DATA_DERIVED

def run_sensitivity():
    all_rows = []
    for scenario in SCENARIOS:
        for alpha in ALPHAS:
            defl = deflators.build_deflators(
                alpha=alpha, anchor_scenario=scenario, verbose=False)
            real_pce, real_alt = deflators.compute_real_income(defl)
            for base_year in BASE_YEARS:
                res = deflators.headline_results(real_pce, real_alt, base_year=base_year)
                res['alpha'] = alpha
                res['scenario'] = scenario
                all_rows.append(res)
    full = pd.concat(all_rows, ignore_index=True)
    return full

def format_pivot(full, scenario, base_year, value_col):
    sub = full[(full['scenario'] == scenario) & (full['base_year'] == base_year)]
    pivot = sub.pivot(index='alpha', columns='group', values=value_col)
    pivot = pivot[GROUPS]   # column order
    return pivot

if __name__ == '__main__':
    full = run_sensitivity()
    full.to_csv(OUT_DIR / 'sensitivity_results.csv', index=False)
    print(f"Saved long-format results: {OUT_DIR / 'sensitivity_results.csv'}")

    print("\n" + "="*80)
    print("α SENSITIVITY TABLE")
    print("="*80)

    out_lines = []
    for scenario in SCENARIOS:
        for base_year in BASE_YEARS:
            header = f"\n--- Scenario: {scenario}  |  Base year: {base_year} ---"
            print(header)
            out_lines.append(header)

            # Gap in percentage points
            pivot_gap = format_pivot(full, scenario, base_year, 'gap_pp')
            label = f"\nGap at 2019 (PCE-indexed − alt-indexed, percentage points):"
            print(label)
            print(pivot_gap.round(2).to_string())
            out_lines.append(label)
            out_lines.append(pivot_gap.round(2).to_string())

            # Share of A&S growth dissolved
            pivot_share = format_pivot(full, scenario, base_year, 'share_dissolved')
            label = f"\nShare of A&S growth dissolved (gap / A&S growth):"
            print(label)
            print((pivot_share * 100).round(1).to_string() + "  [%]")
            out_lines.append(label)
            out_lines.append((pivot_share * 100).round(1).to_string() + "  [%]")

    with open(OUT_DIR / 'sensitivity_table.txt', 'w') as f:
        f.write("\n".join(out_lines))
    print(f"\nSaved formatted table: {OUT_DIR / 'sensitivity_table.txt'}")

    # ---- Key bookend interpretation ----
    print("\n" + "="*80)
    print("KEY INTERPRETATION")
    print("="*80)
    print("""
At α = 0 (A&S's implicit assumption: commercial inflation = administered inflation):
  Gap should be near zero for all groups — confirms the wedge is α-dependent.

At α = 0.5 (HCCI midpoint, our baseline):
  Look at the gap. This is what we would send to Luigi.

At α = 1.0 (maximalist, all commercial growth is price-and-loading):
  This is an upper bound. If even the maximalist is small, the headline doesn't hold.

If the gap is monotonically increasing in α and the α=0.5 result is meaningful,
the story is robust within the empirically defensible range α ∈ [0.3, 0.7].
""")
