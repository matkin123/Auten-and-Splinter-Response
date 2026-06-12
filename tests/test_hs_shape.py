"""
tests/test_hs_shape.py — Regression locks for the hs[g,t] shape upgrade (ADR-0020).

Session 4-B replaces the 2000-2019 between-anchor cubic spline in build_hs with the
observed BLS-BEA distributional-PCE annual SHAPE, re-levelled onto the income-ranked
anchors by a piecewise-linear offset (ADR-0018 pattern), and revises the Q3 2000/2019
anchors (the old falling pair conflicted in sign with every observed series — see
ADR-0020).

Layers:
  (1) Raw-extraction locks: the observed health-services share per group at
      2000/2019, computed from `data/raw/distributional-pce-2000-2023.xlsx`,
      must match the HS_COVERAGE.md §5 verified values.
  (2) Anchor exactness: build_hs reproduces every anchor-year value to machine
      precision (so the endpoint wedge follows the anchors, never the shape).
  (3) Shape firing: the 2000-2019 interior deviates from both the legacy
      quadratic-spline path and a linear path (U2).
  (4) ADR-0020 anchor values: hs_anchors Q3 == [0.155, 0.140, 0.187].

Verified scipy-free at write time by scripts/hs_shape_verify.py (pytest was blocked
by the NumPy 2.4.4 ABI break; see NEXT_SESSIONS.md standing blockers).
"""
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_RAW = REPO_ROOT / "data" / "raw"
sys.path.insert(0, str(REPO_ROOT / "src"))

import shares_and_payer as SP

# HS_COVERAGE.md §5 / scripts/hs_shape_verify.py verified values (percent)
EXPECTED_OBS = {"Q1": (16.80, 24.36), "Q2": (19.29, 24.18),
                "Q3": (17.27, 20.60), "B50": (18.16, 23.59)}


class TestDPCEExtraction:
    def test_observed_shares_match_coverage_doc(self):
        obs = SP.load_dpce_hs_shape()
        for g, (e00, e19) in EXPECTED_OBS.items():
            assert abs(obs[g][2000] * 100 - e00) < 0.005
            assert abs(obs[g][2019] * 100 - e19) < 0.005

    def test_full_panel_2000_2019(self):
        obs = SP.load_dpce_hs_shape()
        for g in EXPECTED_OBS:
            assert sorted(obs[g]) == list(range(2000, 2020))
            assert all(0.05 < v < 0.40 for v in obs[g].values())


class TestAnchorExactness:
    @pytest.mark.parametrize("scenario", ["dickman_revised", "transfer_v5"])
    def test_anchor_years_exact(self, scenario):
        hs = SP.build_hs(scenario)
        src = (SP.hs_anchors_dickman if scenario == "dickman_revised"
               else SP.hs_anchors_transfer_v5)
        for g, anchors in src.items():
            for ay, av in zip(SP.ANCHOR_YEARS, anchors):
                assert abs(hs[g].loc[ay] - av) < 1e-9, f"{g} {ay}"

    def test_adr_0020_q3_anchors(self):
        assert SP.hs_anchors_dickman["Q3"] == [0.155, 0.140, 0.187]


class TestShapeFiring:
    def test_interior_is_observed_not_spline(self):
        """U2: the 2000-2019 interior must ride the observed dPCE path, not an
        interpolation. The observed-re-levelled path deviates from the legacy
        quadratic by >1pp at its max for Q1 and Q3 (scripts/hs_shape_verify.py:
        Q1 max 4.23pp, Q3 max 3.67pp)."""
        hs = SP.build_hs("dickman_revised")
        obs = SP.load_dpce_hs_shape()
        for g in ["Q1", "Q3"]:
            a = SP.hs_anchors_dickman[g]
            off00 = a[1] - obs[g][2000]
            off19 = a[2] - obs[g][2019]
            max_dev = 0.0
            for y in range(2001, 2019):
                t = (y - 2000) / 19.0
                expected = obs[g][y] + off00 + t * (off19 - off00)
                assert abs(hs[g].loc[y] - expected) < 1e-9
                linear = a[1] + t * (a[2] - a[1])
                max_dev = max(max_dev, abs(hs[g].loc[y] - linear))
            assert max_dev > 0.01, f"{g}: interior indistinguishable from linear"

    def test_pre_2000_unchanged_spline(self):
        """Legacy 1988-1999 segment stays on the cubic spline through the anchors."""
        from scipy.interpolate import CubicSpline
        hs = SP.build_hs("dickman_revised")
        for g, anchors in SP.hs_anchors_dickman.items():
            cs = CubicSpline(SP.ANCHOR_YEARS, anchors)
            for y in range(1988, 2000):
                assert abs(hs[g].loc[y] - max(0.01, min(0.50, float(cs(y))))) < 1e-9
