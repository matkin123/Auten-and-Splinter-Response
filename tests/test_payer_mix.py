"""
tests/test_payer_mix.py — Regression locks for the CBO + MEPS payer-mix anchors.

Added in Session B (ADR-0013). Two layers:

  (1) Raw-data regression locks: dollar values pulled directly from CBO and MEPS
      CSVs in `data/raw/`. These cannot drift without an ADR.

  (2) Anchor-derivation locks: the 2000 and 2019 anchors in
      `src/shares_and_payer.py` must equal the MEPS-derived shares within ±0.5pp.

Plus the two sanity checks listed in NEXT_SESSIONS.md Session B exit criteria:

  (3) CBO 2019 vs MEPS 2019 admin/(admin+commercial) ratio — documented gap
      bounded at ±20pp (the conceptual gap between CBO premium-basis and MEPS
      expenditure-basis; see ADR-0013).

  (4) MEPS 2000 anchor falls within the cubic-spline envelope between Dickman
      1988 and MEPS 2019 (sanity bound, not exact equality).
"""
import sys
from pathlib import Path

import pandas as pd
import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_RAW = REPO_ROOT / "data" / "raw"
sys.path.insert(0, str(REPO_ROOT / "src"))


# --- Loaders ----------------------------------------------------------------

def _meps_total(year):
    return pd.read_csv(DATA_RAW / f"meps_hc_sop_total_{year}.csv", index_col=0)

def _cbo_ibtt_2018():
    df = pd.read_csv(DATA_RAW / "cbo_57061_comp_ibtt_1979_2018.csv")
    return df[(df.household_type == "all_households") & (df.year == 2018)].set_index("income_group")

def _cbo_ibtt_2019():
    df = pd.read_csv(DATA_RAW / "cbo_59509_comp_ibtt_1979_2020.csv")
    return df[(df.household_type == "all_households") & (df.year == 2019)].set_index("income_group")

def _cbo_mtt_2018():
    df = pd.read_csv(DATA_RAW / "cbo_57061_means_tested_transfers_1979_2018.csv")
    return df[(df.household_type == "all_households") & (df.year == 2018)].set_index("income_group")

def _cbo_mtt_2019():
    df = pd.read_csv(DATA_RAW / "cbo_59509_means_tested_transfers_1979_2020.csv")
    return df[(df.household_type == "all_households") & (df.year == 2019)].set_index("income_group")


def _derive_meps_shares(year):
    """Q1 ≈ Poor+Near-poor, Q2 ≈ Low income, Q3 ≈ Middle income.
    admin = Medicare+Medicaid+Other, commercial = Private, oop = Out of pocket.
    """
    df = _meps_total(year)
    groups = {"Q1": ["Negative or poor", "Near-poor"], "Q2": ["Low income"], "Q3": ["Middle income"]}
    out = {}
    for g, cols in groups.items():
        s = df[cols].sum(axis=1)
        tot = s.loc["Any source"]
        out[g] = {
            "admin": s.loc[["Medicare", "Medicaid", "Other"]].sum() / tot,
            "commercial": s.loc["Private"] / tot,
            "oop": s.loc["Out of pocket"] / tot,
        }
    return out


# --- (1) Raw-data regression locks ------------------------------------------

class TestCBORawValues:
    """CBO Pub 57061 and 59509 dollar values per quintile, verified."""

    def test_cbo_2018_q1_medicaid(self):
        assert _cbo_mtt_2018().loc["lowest_quintile", "medicaid_and_chip"] == 10200

    def test_cbo_2018_q1_medicare(self):
        assert _cbo_ibtt_2018().loc["lowest_quintile", "medicare"] == 2900

    def test_cbo_2018_q1_esi(self):
        assert _cbo_ibtt_2018().loc["lowest_quintile", "employer_contrib_health_ins"] == 800

    def test_cbo_2019_q1_medicaid(self):
        assert _cbo_mtt_2019().loc["lowest_quintile", "medicaid_and_chip"] == 11000

    def test_cbo_2019_q1_medicare(self):
        assert _cbo_ibtt_2019().loc["lowest_quintile", "medicare"] == 3500

    def test_cbo_2019_q1_esi(self):
        assert _cbo_ibtt_2019().loc["lowest_quintile", "employer_contrib_health_ins"] == 900

    def test_cbo_2019_q3_medicaid(self):
        assert _cbo_mtt_2019().loc["middle_quintile", "medicaid_and_chip"] == 3100

    def test_cbo_2019_q3_medicare(self):
        assert _cbo_ibtt_2019().loc["middle_quintile", "medicare"] == 5200

    def test_cbo_2019_q3_esi(self):
        assert _cbo_ibtt_2019().loc["middle_quintile", "employer_contrib_health_ins"] == 4100


class TestMEPSRawValues:
    """MEPS HC Source-of-Payment totals, verified."""

    def test_meps_2019_any_source_poor(self):
        assert _meps_total(2019).loc["Any source", "Negative or poor"] == 253643.0

    def test_meps_2019_medicaid_poor(self):
        assert _meps_total(2019).loc["Medicaid", "Negative or poor"] == 100880.0

    def test_meps_2019_private_middle(self):
        assert _meps_total(2019).loc["Private", "Middle income"] == 245003.0

    def test_meps_2000_any_source_poor(self):
        assert _meps_total(2000).loc["Any source", "Negative or poor"] == 78641.0

    def test_meps_2000_medicare_middle(self):
        assert _meps_total(2000).loc["Medicare", "Middle income"] == 39142.0


# --- (2) Anchor-derivation locks --------------------------------------------

ANCHOR_TOL = 0.005  # ±0.5pp on any anchor cell

class TestAnchorsMatchMEPS:
    """Anchors in src/shares_and_payer.py must equal MEPS-derived shares (±0.5pp)."""

    @pytest.fixture(scope="class")
    def anchors_dickman(self):
        from shares_and_payer import payer_anchors_dickman
        return payer_anchors_dickman

    @pytest.fixture(scope="class")
    def meps_2000(self):
        return _derive_meps_shares(2000)

    @pytest.fixture(scope="class")
    def meps_2019(self):
        return _derive_meps_shares(2019)

    @pytest.mark.parametrize("g", ["Q1", "Q2", "Q3"])
    @pytest.mark.parametrize("ch", ["admin", "commercial", "oop"])
    def test_anchor_matches_meps_2000(self, anchors_dickman, meps_2000, g, ch):
        anchor = anchors_dickman[g][ch][1]   # index 1 = 2000
        meps = meps_2000[g][ch]
        assert abs(anchor - meps) < ANCHOR_TOL, (
            f"{g} {ch} 2000: anchor {anchor:.4f} vs MEPS {meps:.4f}"
        )

    @pytest.mark.parametrize("g", ["Q1", "Q2", "Q3"])
    @pytest.mark.parametrize("ch", ["admin", "commercial", "oop"])
    def test_anchor_matches_meps_2019(self, anchors_dickman, meps_2019, g, ch):
        anchor = anchors_dickman[g][ch][2]   # index 2 = 2019
        meps = meps_2019[g][ch]
        assert abs(anchor - meps) < ANCHOR_TOL, (
            f"{g} {ch} 2019: anchor {anchor:.4f} vs MEPS {meps:.4f}"
        )

    @pytest.mark.parametrize("ch", ["admin", "commercial", "oop"])
    def test_b50_pop_weighted(self, anchors_dickman, meps_2019, ch):
        """B50 = 0.4·Q1 + 0.4·Q2 + 0.2·Q3 (ADR-0013)."""
        expected = (0.4 * meps_2019["Q1"][ch] + 0.4 * meps_2019["Q2"][ch]
                    + 0.2 * meps_2019["Q3"][ch])
        actual = anchors_dickman["B50"][ch][2]
        assert abs(actual - expected) < ANCHOR_TOL, (
            f"B50 {ch} 2019: anchor {actual:.4f} vs pop-weighted {expected:.4f}"
        )


# --- (3) CBO vs MEPS reconciliation ----------------------------------------

class TestCBOvsMEPSReconciliation:
    """CBO measures premiums (input to insurance); MEPS measures provider payments
    (output of insurance). The gap on admin/(admin+commercial) is methodological;
    ADR-0013 bounds it at ±20pp and documents that MEPS is the chosen primary source."""

    @pytest.mark.parametrize("cbo_g,meps_g", [
        ("lowest_quintile", "Q1"),
        ("second_quintile", "Q2"),
        ("middle_quintile", "Q3"),
    ])
    def test_cbo_meps_admin_ratio_within_20pp(self, cbo_g, meps_g):
        ib = _cbo_ibtt_2019()
        mt = _cbo_mtt_2019()
        admin_cbo = ib.loc[cbo_g, "medicare"] + mt.loc[cbo_g, "medicaid_and_chip"]
        com_cbo = ib.loc[cbo_g, "employer_contrib_health_ins"]
        r_cbo = admin_cbo / (admin_cbo + com_cbo)

        meps = _derive_meps_shares(2019)[meps_g]
        r_meps = meps["admin"] / (meps["admin"] + meps["commercial"])

        assert abs(r_cbo - r_meps) < 0.20, (
            f"{meps_g}: CBO={r_cbo:.3f}, MEPS={r_meps:.3f}, gap exceeds 20pp"
        )

    @pytest.mark.parametrize("cbo_g", ["lowest_quintile", "second_quintile", "middle_quintile"])
    def test_cbo_year_stability_2018_2019(self, cbo_g):
        """CBO admin:commercial ratio should be stable year-over-year (±5pp)."""
        ib18, mt18 = _cbo_ibtt_2018(), _cbo_mtt_2018()
        ib19, mt19 = _cbo_ibtt_2019(), _cbo_mtt_2019()
        r18 = ((ib18.loc[cbo_g, "medicare"] + mt18.loc[cbo_g, "medicaid_and_chip"])
               / (ib18.loc[cbo_g, "medicare"] + mt18.loc[cbo_g, "medicaid_and_chip"]
                  + ib18.loc[cbo_g, "employer_contrib_health_ins"]))
        r19 = ((ib19.loc[cbo_g, "medicare"] + mt19.loc[cbo_g, "medicaid_and_chip"])
               / (ib19.loc[cbo_g, "medicare"] + mt19.loc[cbo_g, "medicaid_and_chip"]
                  + ib19.loc[cbo_g, "employer_contrib_health_ins"]))
        assert abs(r18 - r19) < 0.05, f"{cbo_g}: CBO 2018={r18:.3f}, 2019={r19:.3f}, gap > 5pp"


# --- (4) Spline-envelope sanity --------------------------------------------

class TestSplineEnvelope:
    """MEPS 2000 anchor should sit between Dickman 1988 anchor and MEPS 2019.
    This is a sanity bound: shares can be non-monotone in principle, but a 2000
    value outside the [1988, 2019] envelope would suggest a transcription error
    or a structural break we should think about explicitly."""

    @pytest.mark.parametrize("g,ch", [
        ("Q1", "admin"), ("Q1", "commercial"), ("Q1", "oop"),
        ("Q2", "admin"), ("Q2", "commercial"), ("Q2", "oop"),
        ("Q3", "admin"), ("Q3", "commercial"), ("Q3", "oop"),
    ])
    def test_2000_within_1988_to_2019_envelope(self, g, ch):
        from shares_and_payer import payer_anchors_dickman
        v88 = payer_anchors_dickman[g][ch][0]
        v00 = payer_anchors_dickman[g][ch][1]
        v19 = payer_anchors_dickman[g][ch][2]
        lo, hi = sorted([v88, v19])
        # Allow 5pp slack outside the strict envelope (real-world series often
        # overshoot at the midpoint; this is a sanity bound, not a hard constraint).
        assert lo - 0.05 <= v00 <= hi + 0.05, (
            f"{g} {ch} 2000={v00:.3f} outside envelope [{v88:.3f}, {v19:.3f}]"
        )
