"""
tests/test_kff_chain.py — Regression locks for the NHEA-indicator KFF chain.

Exit criteria from NEXT_SESSIONS.md Session A:
  - chain[1989] / chain[1988]  ∈ [1.17, 1.19]  (KFF/HIAA 18.0%)
  - chain[1990] / chain[1989]  ∈ [1.13, 1.15]  (KFF/HIAA ~13.5%)
  - chain[1999]               == 5791 (exact)

Added in Session A. See ADR-0012 for algorithm specification.
"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from kff_chain import build_kff_chain


@pytest.fixture(scope="module")
def chain():
    return build_kff_chain()


class TestKFFChainAnchors:
    """Tier-A regression locks on the NHEA-indicator KFF series."""

    def test_1988_1989_growth_kff_hiaa(self, chain):
        """chain[1989]/chain[1988] must reproduce KFF/HIAA 18% growth."""
        ratio = chain[1989] / chain[1988]
        assert 1.17 <= ratio <= 1.19, (
            f"chain[1989]/chain[1988] = {ratio:.4f}; expected ∈ [1.17, 1.19]"
        )

    def test_1989_1990_growth_kff_hiaa(self, chain):
        """chain[1990]/chain[1989] must reproduce KFF/HIAA ~13.5% growth."""
        ratio = chain[1990] / chain[1989]
        assert 1.13 <= ratio <= 1.15, (
            f"chain[1990]/chain[1989] = {ratio:.4f}; expected ∈ [1.13, 1.15]"
        )

    def test_1999_exact_anchor(self, chain):
        """chain[1999] must equal the KFF published level $5,791 exactly."""
        assert chain[1999] == 5791, (
            f"chain[1999] = {chain[1999]}; expected 5791"
        )

    def test_1996_kff_kpmg_rate(self, chain):
        """chain[1996]/chain[1995] must reproduce KPMG 0.8% growth."""
        ratio = chain[1996] / chain[1995]
        assert abs(ratio - 1.008) < 0.0005, (
            f"chain[1996]/chain[1995] = {ratio:.5f}; expected 1.008 ± 0.0005"
        )

    def test_1998_kff_kpmg_rate(self, chain):
        """chain[1998]/chain[1997] must reproduce KPMG 3.7% growth."""
        ratio = chain[1998] / chain[1997]
        assert abs(ratio - 1.037) < 0.0005, (
            f"chain[1998]/chain[1997] = {ratio:.5f}; expected 1.037 ± 0.0005"
        )

    def test_chain_monotone_increasing(self, chain):
        """Premiums should never decline year-over-year in 1988–2019."""
        for y in range(1989, 2020):
            assert chain[y] > chain[y - 1], (
                f"chain[{y}] = {chain[y]:.0f} ≤ chain[{y-1}] = {chain[y-1]:.0f}"
            )

    def test_1988_level_reasonable(self, chain):
        """chain[1988] should be in the historically documented range $2,600–3,100."""
        assert 2600 <= chain[1988] <= 3100, (
            f"chain[1988] = {chain[1988]:.0f}; expected $2,600–$3,100"
        )
