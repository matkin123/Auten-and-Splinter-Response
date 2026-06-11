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

Session 2 (ADR-0018) adds layer (5): CBO Pub 59509 is promoted from cross-validation
to the payer-mix SHAPE input — it supplies the annual admin-vs-commercial time-path,
re-levelled onto MEPS at the anchors by a piecewise-linear offset. The new
TestCBOShapeInput locks (a) the built series still reproduces the MEPS anchors exactly
(so the headline wedge is unchanged), (b) the CBO interior shape is actually firing,
and (c) the extended all-quintiles + top-1% panel is well-formed. No existing verified
value changed — the anchors are reproduced to machine precision.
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


# --- (5) CBO shape input (ADR-0018) -----------------------------------------

def _meps_admin_ratio(year, g):
    """MEPS admin/(admin+commercial) for a core group at an anchor year."""
    s = _derive_meps_shares(year)[g]
    return s["admin"] / (s["admin"] + s["commercial"])


class TestCBOShapeInput:
    """ADR-0018: build_payer now rides the observed CBO Pub 59509 annual admin-vs-
    commercial path, MEPS-anchored. These lock the new behaviour."""

    @pytest.fixture(scope="class")
    def payer(self):
        from shares_and_payer import build_payer
        return build_payer("dickman_revised")

    # (a) anchors reproduced exactly by the BUILT series (headline unchanged) --
    @pytest.mark.parametrize("g", ["Q1", "Q2", "Q3"])
    @pytest.mark.parametrize("year", [2000, 2019])
    def test_built_series_matches_meps_at_anchors(self, payer, g, year):
        row = payer[g].loc[year]
        meps = _derive_meps_shares(year)[g]
        for ch in ("admin", "commercial", "oop"):
            assert abs(row[ch] - meps[ch]) < ANCHOR_TOL, (
                f"{g} {ch} {year}: built {row[ch]:.4f} vs MEPS {meps[ch]:.4f} "
                f"(CBO offset must cancel the basis gap at anchors)"
            )

    def test_built_b50_at_anchors(self, payer):
        """B50 built series == 0.4*Q1+0.4*Q2+0.2*Q3 of the built series at anchors."""
        for year in (2000, 2019):
            for ch in ("admin", "commercial", "oop"):
                blend = (0.4 * payer["Q1"].loc[year, ch] + 0.4 * payer["Q2"].loc[year, ch]
                         + 0.2 * payer["Q3"].loc[year, ch])
                assert abs(payer["B50"].loc[year, ch] - blend) < ANCHOR_TOL

    # (b) CBO shape is firing — interior departs from a flat MEPS-only line ----
    def test_cbo_shape_fires_in_interior(self, payer):
        """Q3 admin-ratio in the interior must depart from the straight MEPS-only
        2000->2019 line by >3pp (CBO shows an early-2000s commercial dip the old
        bare spline could not). If this is ~flat, the CBO path is not wired in."""
        df = payer["Q3"]
        r = df["admin"] / (df["admin"] + df["commercial"])
        r00, r19 = _meps_admin_ratio(2000, "Q3"), _meps_admin_ratio(2019, "Q3")
        flat_2005 = r00 + (2005 - 2000) / (2019 - 2000) * (r19 - r00)
        assert abs(r.loc[2005] - flat_2005) > 0.03, (
            f"Q3 2005 admin-ratio {r.loc[2005]:.3f} ~= flat {flat_2005:.3f}; "
            f"CBO shape not firing"
        )

    @pytest.mark.parametrize("g", ["Q1", "Q2", "Q3", "B50"])
    def test_shares_sum_to_one(self, payer, g):
        s = payer[g].sum(axis=1)
        assert (s.sub(1.0).abs() < 1e-9).all(), f"{g} payer shares do not sum to 1"

    # (c) extended all-quintiles + top-1% panel is well-formed -----------------
    @pytest.fixture(scope="class")
    def ext(self):
        from shares_and_payer import build_payer_extended
        return build_payer_extended("dickman_revised")

    def test_extended_panel_has_top_groups(self, ext):
        for g in ("Q1", "Q2", "Q3", "B50", "Q4", "Q5", "P81_90", "P91_95", "P96_99", "Top1"):
            assert g in ext, f"extended panel missing {g}"
            assert list(ext[g].index) == list(range(2000, 2020))

    @pytest.mark.parametrize("g", ["Q4", "Q5", "Top1"])
    def test_extended_shares_sum_to_one(self, ext, g):
        s = ext[g].sum(axis=1)
        assert (s.sub(1.0).abs() < 1e-9).all(), f"extended {g} shares do not sum to 1"

    def test_extended_admin_gradient_declines(self, ext):
        """Admin share of insured spend should fall as income rises (2019):
        Q1 > Q3 > Q4. The within-top spread is CBO-basis (not MEPS-validated)."""
        def ratio(g):
            row = ext[g].loc[2019]
            return row["admin"] / (row["admin"] + row["commercial"])
        assert ratio("Q1") > ratio("Q3") > ratio("Q4"), (
            f"gradient not monotone: Q1={ratio('Q1'):.3f} Q3={ratio('Q3'):.3f} "
            f"Q4={ratio('Q4'):.3f}"
        )
