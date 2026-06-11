"""
Regression locks on Tier-A verified values from TRANSFER_FILE_V6.md
§ "Headline values verified against primary source".

Tests read raw CSVs in data/raw/ directly rather than going through src/ modules.
This decouples them from refactors in deflators.py, prices_real.py, etc.
that Sessions A and B will perform.

Added in later sessions:
- tests/test_kff_chain.py     (Session A)
- tests/test_payer_mix.py     (Session B)
"""
import pandas as pd
import pytest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_RAW = REPO_ROOT / "data" / "raw"

# Tolerances (deliberately tight — Tier-A values should not drift)
PRICE_RATIO_TOL = 0.005   # +/- 0.5% on cumulative ratios
INDEX_TOL = 0.01          # +/- 1% on individual index values
DOLLAR_TOL = 5            # +/- $5 on A&S real-income figures
SHARE_TOL = 0.001         # +/- 0.1pp on share-of-PCE values


# Loaders -----------------------------------------------------------------

def _pce_health():
    return pd.read_csv(DATA_RAW / "pce_health_raw.csv",
                       index_col="year")["pce_health_2017base"]

def _cpi_med():
    return pd.read_csv(DATA_RAW / "cpi_med_raw.csv",
                       index_col="year")["cpi_med_19821984base"]

def _pce_shares():
    return pd.read_csv(DATA_RAW / "pce_nominal_and_share.csv", index_col="year")

def _at_income():
    return pd.read_csv(DATA_RAW / "income_at.csv", index_col="year")

def _pce_deflator():
    return pd.read_csv(DATA_RAW / "pce_deflator.csv", index_col="year")["PCE"]


# Tests -------------------------------------------------------------------

class TestFREDPriceSeries:
    """Tier-A FRED extractions. Cannot drift without an ADR."""

    def test_bea_pce_healthcare_1988(self):
        # FRED DHLCRG3A086NBEA
        assert abs(_pce_health().loc[1988] - 38.745) < INDEX_TOL

    def test_bea_pce_healthcare_2019(self):
        assert abs(_pce_health().loc[2019] - 103.688) < INDEX_TOL

    def test_bea_pce_healthcare_cumulative_ratio(self):
        s = _pce_health()
        ratio = s.loc[2019] / s.loc[1988]
        assert abs(ratio - 2.676) < PRICE_RATIO_TOL

    def test_bls_cpi_medical_cumulative_ratio(self):
        # FRED CPIMEDNS, annualized
        s = _cpi_med()
        ratio = s.loc[2019] / s.loc[1988]
        assert abs(ratio - 3.595) < PRICE_RATIO_TOL

    def test_aggregate_pce_health_share_1988(self):
        df = _pce_shares()
        assert abs(df.loc[1988, "s_health_aggregate"] - 0.1231) < SHARE_TOL

    def test_aggregate_pce_health_share_2019(self):
        df = _pce_shares()
        assert abs(df.loc[2019, "s_health_aggregate"] - 0.1712) < SHARE_TOL


class TestAutenSplinterExtraction:
    """Tier-A A&S extractions from AutenSplinter-IncomeIneq.xlsx (cached as CSVs)."""

    def test_pce_deflator_1988(self):
        # A&S sheet C0-Ref Stats col 23 (rebased to 2019=100)
        assert abs(_pce_deflator().loc[1988] - 53.0845) < INDEX_TOL

    def test_at_q1_1988(self):
        # A&S sheet C3-Avg Inc col 13, real (2019-$) after-tax
        assert abs(_at_income().loc[1988, "Q1"] - 15387) < DOLLAR_TOL

    def test_at_q2_1988(self):
        assert abs(_at_income().loc[1988, "Q2"] - 20803) < DOLLAR_TOL

    def test_at_b50_1988(self):
        assert abs(_at_income().loc[1988, "B50"] - 18851) < DOLLAR_TOL

    def test_at_b50_2019(self):
        assert abs(_at_income().loc[2019, "B50"] - 29308) < DOLLAR_TOL

    def test_as_b50_real_growth(self):
        """A&S's reported B50 real growth 1988-2019. Legacy-window reference: since
        ADR-0016 the headline denominator is the 2000->2019 window, and this ×1.553
        is the 1988-base legacy sensitivity. Value unchanged; still a Tier-A lock."""
        df = _at_income()
        growth = df.loc[2019, "B50"] / df.loc[1988, "B50"]
        assert abs(growth - 1.553) < 0.005   # +55.5% +/- 0.5pp