"""
Step 1: Extract A&S after-tax income data and PCE deflator from the official replication file.

Output: income_at.csv (1988-2019, Q1/Q2/Q3/Q4/Q5/B50) and pce_deflator.csv (1988-2019, indexed 2019=100)

Verifies against transfer file checkpoints:
  AT Q1[1988]=15387, Q1[2019]=24348
  AT Q2[1988]=20803, Q2[2019]=32222
  AT B50[1988]=18851, B50[2019]=29308
  PCE[1988]=53.0845

NEW: also extracts Q3 (P40-60) — the median worker / "Q3-as-key-group" of the v6 design.
"""
import sys
import pandas as pd
import numpy as np
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import DATA_RAW, AS_XLSX

AS_FILE = AS_XLSX   # data/raw/AutenSplinter-IncomeIneq.xlsx (downloaded by scripts/download_as_data.sh)
OUT_DIR = DATA_RAW

# ---- C3-Avg Inc: income series ----
df_inc = pd.read_excel(AS_FILE, sheet_name='C3-Avg Inc', header=None)

# Year rows: 8 (year=1960) through 67 (year=2019) → 60 rows
# Verified column mapping per transfer file Section 2.2 (after-tax income, per #individuals):
#   Q1=13, Q2=14, Q3=15, Q4=16, Q5=17; B50=51
N_YEARS = 60   # 1960..2019 inclusive
year_range = slice(8, 8 + N_YEARS)

years = df_inc.iloc[year_range, 0].astype(float).astype(int).values
at_q1  = df_inc.iloc[year_range, 13].astype(float).values
at_q2  = df_inc.iloc[year_range, 14].astype(float).values
at_q3  = df_inc.iloc[year_range, 15].astype(float).values
at_q4  = df_inc.iloc[year_range, 16].astype(float).values
at_q5  = df_inc.iloc[year_range, 17].astype(float).values
at_b50 = df_inc.iloc[year_range, 51].astype(float).values

inc_df = pd.DataFrame({
    'Q1': at_q1, 'Q2': at_q2, 'Q3': at_q3, 'Q4': at_q4, 'Q5': at_q5, 'B50': at_b50
}, index=years)
inc_df.index.name = 'year'

# Restrict to 1988-2019 (analysis window). 1961, 1963, 1965 are NaN; everything 1988+ is filled.
inc_88_19 = inc_df.loc[1988:2019]
assert inc_88_19.isna().sum().sum() == 0, "Unexpected NaN in 1988-2019 income series"

inc_88_19.to_csv(OUT_DIR / 'income_at.csv')
print(f"Saved income_at.csv: years {inc_88_19.index.min()}-{inc_88_19.index.max()}, "
      f"cols {list(inc_88_19.columns)}")

# ---- C0-Ref Stats: PCE deflator ----
df_ref = pd.read_excel(AS_FILE, sheet_name='C0-Ref Stats', header=None)
# Year rows: 5 (year=1960) through 64 (year=2019). PCE is col 23, stored as P_2019/P_yr.
ref_year_range = slice(5, 65)
ref_years = df_ref.iloc[ref_year_range, 0].astype(float).astype(int).values
pce_raw = df_ref.iloc[ref_year_range, 23].astype(float).values

pce_inv = pd.Series(pce_raw, index=ref_years)
pce_inv.index.name = 'year'
# Convert P_2019/P_yr → standard index where 2019=100
pce_2019 = pce_inv.loc[2019]
pce = 100.0 * pce_2019 / pce_inv
pce.name = 'PCE'

pce_88_19 = pce.loc[1988:2019]
pce_88_19.to_csv(OUT_DIR / 'pce_deflator.csv')
print(f"Saved pce_deflator.csv: years {pce_88_19.index.min()}-{pce_88_19.index.max()}")

# ---- Verification against transfer file ----
print("\n=== Verification against transfer file V5 ===")
checks = [
    ('PCE[1988]',        pce_88_19.loc[1988],            53.0845, 0.001),
    ('PCE[2019]',        pce_88_19.loc[2019],           100.0000, 0.001),
    ('AT Q1[1988]',      inc_88_19.loc[1988, 'Q1'],       15387, 5),
    ('AT Q1[2019]',      inc_88_19.loc[2019, 'Q1'],       24348, 5),
    ('AT Q2[1988]',      inc_88_19.loc[1988, 'Q2'],       20803, 5),
    ('AT Q2[2019]',      inc_88_19.loc[2019, 'Q2'],       32222, 5),
    ('AT B50[1988]',     inc_88_19.loc[1988, 'B50'],      18851, 5),
    ('AT B50[2019]',     inc_88_19.loc[2019, 'B50'],      29308, 5),
]
all_pass = True
for name, actual, expected, tol in checks:
    ok = abs(actual - expected) < tol
    flag = "✓" if ok else "✗"
    print(f"  {flag} {name:18s} actual={actual:>10.4f}  expected={expected:>10.4f}")
    if not ok:
        all_pass = False

# Derived D5 for completeness/appendix later
D5_at = 5*inc_88_19['B50'] - 2*inc_88_19['Q1'] - 2*inc_88_19['Q2']
print(f"\nDerived D5 (for appendix only): "
      f"D5[1988]={D5_at.loc[1988]:.0f} (expect 21876), "
      f"D5[2019]={D5_at.loc[2019]:.0f} (expect 33398)")

# Newly extracted Q3 (P40-60) — the new "median worker" panel
print(f"\nNew Q3 series (P40-60 after-tax):")
print(f"  Q3[1988] = {inc_88_19.loc[1988, 'Q3']:.0f}")
print(f"  Q3[2000] = {inc_88_19.loc[2000, 'Q3']:.0f}")
print(f"  Q3[2019] = {inc_88_19.loc[2019, 'Q3']:.0f}")
print(f"  Q3 growth 1988→2019 = {100*inc_88_19.loc[2019,'Q3']/inc_88_19.loc[1988,'Q3'] - 100:.1f}%")

print(f"\nAll checkpoints pass: {all_pass}")
