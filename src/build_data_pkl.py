"""
Build the shared data pickle that all four charts consume.

Uses real FRED + KFF data (prices_real) and the Q1/Q2/Q3/B50 panel structure
with the Dickman-revised 1988 payer-mix scenario as baseline.

Writes:
    src/data.pkl          chart-ready price + deflator state
    src/income_data.pkl   chart-ready income series (PCE-deflated + alt-deflated)
"""
import pickle
import sys
from pathlib import Path

# Allow `python src/build_data_pkl.py` from repo root, or `python build_data_pkl.py` from src/
sys.path.insert(0, str(Path(__file__).resolve().parent))

import pandas as pd

import prices_real as P
import shares_and_payer as SP
from deflators import build_deflators, compute_real_income
from paths import INCOME_AT_CSV, DATA_PKL, INCOME_DATA_PKL

# Build the baseline α=0.5, Dickman-revised model
defl = build_deflators(alpha=0.50, anchor_scenario='dickman_revised', verbose=True)
real_pce, real_alt = compute_real_income(defl)

# Income (after-tax) from the A&S extract
inc = pd.read_csv(INCOME_AT_CSV, index_col='year')

YEARS = list(range(1988, 2020))

D = dict(
    YEARS=YEARS,
    pce=defl['pce'],
    pce_health=P.pce_health,
    cpi_med=P.cpi_med,
    commercial_nominal=P.commercial_nominal,
    s_health_aggregate=P.s_health_aggregate,
    alt=defl['alt'],
    ghi=defl['ghi'],
    hs=defl['hs'],
    payer=defl['payer'],
    pce_ex_health=defl['pce_ex_health'],
    commercial_price=defl['commercial_price'],
    alpha=0.50,
    scenario='dickman_revised',
)

I = dict(
    at=inc,         # after-tax (A&S Sheet C3-Avg Inc, after-tax)
    real_alt=real_alt,
    real_pce=real_pce,
)

with open(DATA_PKL, 'wb') as f:
    pickle.dump(D, f)
with open(INCOME_DATA_PKL, 'wb') as f:
    pickle.dump(I, f)

print("\n✓ data.pkl and income_data.pkl saved (REAL data, Dickman-revised, α=0.5)")
print(f"\nIncome series available: {list(inc.columns)}")
print(f"\nDeflator groups: {list(defl['alt'].keys())}")
