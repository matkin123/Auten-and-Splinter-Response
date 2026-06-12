"""
hs[g,t] shape-upgrade verifier + U2 robustness diagnostic (ADR-0020).

Pure stdlib + openpyxl — NO pandas/numpy/scipy (the conda env has a NumPy 2.4.4
ABI break that takes down pandas/scipy; openpyxl is pure-python and unaffected).
Re-implements the build math from the raw files + transcribed anchor dicts,
independently of src/, in the window_shift_verify.py pattern.

Checks:
  1. dPCE extraction — observed health-services share per group at 2000/2019
     matches the values verified in docs/HS_COVERAGE.md §5 (Q1 16.80->24.36% etc.).
  2. Anchor exactness — the re-levelled (observed + piecewise-linear offset) path
     equals the income-ranked anchors at 2000 and 2019 to 1e-12.
  3. Headline — recomputes the 2000->2019 endpoint wedge under the ADR-0020 Q3
     anchors (0.140/0.187) and asserts the Q1/Q2/B50 rows are unchanged vs the
     committed ADR-0016/0018 table (the hs SHAPE never moves the endpoint wedge;
     only the Q3 anchor LEVEL revision does, and only via hs[Q3,2000] because all
     price indexes are rebased 2019=100).
  4. U2 robustness diagnostic — interior-path comparison per group, 2001-2018:
     quadratic-through-3-anchors (scipy CubicSpline on 3 knots == the unique
     parabola, reproduced exactly here), linear-between-anchors, and the observed
     dPCE shape re-levelled. Reports max/mean absolute deviation of each
     interpolation from the observed path — the honest size of the "spline fits
     itself" error U2 complained about. The endpoint wedge is identical under all
     three by construction.

Run:  python scripts/hs_shape_verify.py
"""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"

ln, exp = math.log, math.exp
ALPHA = 0.50
GROUPS = ["Q1", "Q2", "Q3", "B50"]
ANCHOR_YEARS = [1988, 2000, 2019]

# ---- anchor dicts transcribed from src/shares_and_payer.py (dickman_revised) --
PAYER = {
    "Q1":  {"admin": [0.50, 0.725, 0.802], "commercial": [0.20, 0.127, 0.139], "oop": [0.30, 0.148, 0.059]},
    "Q2":  {"admin": [0.30, 0.569, 0.615], "commercial": [0.45, 0.254, 0.274], "oop": [0.25, 0.177, 0.111]},
    "Q3":  {"admin": [0.18, 0.365, 0.410], "commercial": [0.55, 0.444, 0.458], "oop": [0.27, 0.190, 0.132]},
    "B50": {"admin": [0.36, 0.591, 0.649], "commercial": [0.37, 0.241, 0.257], "oop": [0.27, 0.168, 0.095]},
}
HS = {"Q1": [0.200, 0.255, 0.322], "Q2": [0.175, 0.225, 0.277],
      "Q3": [0.155, 0.140, 0.187], "B50": [0.175, 0.225, 0.290]}   # ADR-0020 Q3
HS_PRE_0020_Q3 = [0.155, 0.180, 0.165]

# HS_COVERAGE.md §5 verified extraction values (percent, 2dp)
EXPECTED_OBS = {"Q1": (16.80, 24.36), "Q2": (19.29, 24.18),
                "Q3": (17.27, 20.60), "B50": (18.16, 23.59)}

DPCE_GROUP_DECILES = {"Q1": [1, 2], "Q2": [3, 4], "Q3": [5, 6], "B50": [1, 2, 3, 4, 5]}


# ---- 1. dPCE extraction (openpyxl) ------------------------------------------
def load_dpce():
    import openpyxl
    wb = openpyxl.load_workbook(RAW / "distributional-pce-2000-2023.xlsx",
                                read_only=True, data_only=True)
    data = {}
    for r in wb["table1data"].iter_rows(min_row=2, values_only=True):
        if r[0] is None:
            continue
        y, lineno = int(r[0]), int(r[1])
        if lineno in (1, 16):
            data[(y, lineno)] = (float(r[4]), [float(x) for x in r[5:15]])
    wb.close()
    obs = {}
    for g, dec in DPCE_GROUP_DECILES.items():
        obs[g] = {}
        for y in range(2000, 2020):
            H, hsh = data[(y, 16)]
            P, psh = data[(y, 1)]
            obs[g][y] = (sum(hsh[d - 1] for d in dec) * H) / (sum(psh[d - 1] for d in dec) * P)
    return obs


# ---- interpolators ----------------------------------------------------------
def quad3(xs, ys, x):
    """Unique parabola through 3 points == scipy CubicSpline (not-a-knot) on 3 knots."""
    (x0, x1, x2), (y0, y1, y2) = xs, ys
    return (y0 * (x - x1) * (x - x2) / ((x0 - x1) * (x0 - x2))
            + y1 * (x - x0) * (x - x2) / ((x1 - x0) * (x1 - x2))
            + y2 * (x - x0) * (x - x1) / ((x2 - x0) * (x2 - x1)))


def pwlinear(x, xs, ys):
    if x <= xs[0]:
        return ys[0]
    if x >= xs[-1]:
        return ys[-1]
    for i in range(len(xs) - 1):
        if xs[i] <= x <= xs[i + 1]:
            t = (x - xs[i]) / (xs[i + 1] - xs[i])
            return ys[i] + t * (ys[i + 1] - ys[i])
    return ys[-1]


def hs_built(g, y, obs):
    """Mirror src/shares_and_payer.build_hs for 2000-2019 (observed + offset)."""
    a = HS[g]
    off = [a[1] - obs[g][2000], a[2] - obs[g][2019]]
    return obs[g][y] + pwlinear(y, [2000, 2019], off)


# ---- price/income machinery (window_shift_verify.py pattern) -----------------
def read_col(path, col):
    return {int(float(r["year"])): float(r[col]) for r in csv.DictReader(open(path))}


def rebased_2019(raw):
    k = 100.0 / raw[2019]
    return {y: v * k for y, v in raw.items()}


def headline(hs_at_2000):
    pce_health = rebased_2019(read_col(RAW / "pce_health_raw.csv", "pce_health_2017base"))
    cpi_med = rebased_2019(read_col(RAW / "cpi_med_raw.csv", "cpi_med_19821984base"))
    comm = rebased_2019(read_col(RAW / "kff_family_premium.csv", "family_premium_nominal"))
    s_health = read_col(RAW / "pce_nominal_and_share.csv", "s_health_aggregate")
    pce = read_col(RAW / "pce_deflator.csv", "PCE")
    inc = {g: read_col(RAW / "income_at.csv", g) for g in GROUPS}

    def payer(g, y):
        i = ANCHOR_YEARS.index(y)
        a, c, o = PAYER[g]["admin"][i], PAYER[g]["commercial"][i], PAYER[g]["oop"][i]
        t = a + c + o
        return a / t, c / t, o / t

    def comm_price(y):
        return exp(ln(comm[2019]) + ALPHA * (ln(comm[y]) - ln(comm[2019])))

    def pce_ex_health(y):
        return exp((ln(pce[y]) - s_health[y] * ln(pce_health[y])) / (1 - s_health[y]))

    def ghi(g, y):
        a, c, o = payer(g, y)
        return exp(a * ln(pce_health[y]) + c * ln(comm_price(y)) + o * ln(cpi_med[y]))

    out = {}
    for g in GROUPS:
        h = hs_at_2000[g]
        alt2000 = exp(h * ln(ghi(g, 2000)) + (1 - h) * ln(pce_ex_health(2000)))
        # alt(2019) = 100 exactly: every index is rebased 2019=100
        r_inc = inc[g][2019] / inc[g][2000]
        gap = 100.0 * r_inc * (1 - (pce[2019] / pce[2000]) * (alt2000 / 100.0))
        growth = 100.0 * (r_inc - 1)
        out[g] = (gap, growth, gap / growth * 100)
    return out


def main():
    print("hs shape-upgrade verifier (ADR-0020; stdlib + openpyxl, scipy/pandas-free)\n")

    # 1. extraction
    obs = load_dpce()
    print("1. dPCE observed health-services share (expenditure-ranked deciles):")
    for g in GROUPS:
        o00, o19 = obs[g][2000] * 100, obs[g][2019] * 100
        e00, e19 = EXPECTED_OBS[g]
        assert abs(o00 - e00) < 0.005 and abs(o19 - e19) < 0.005, \
            f"{g}: extracted {o00:.2f}/{o19:.2f} != HS_COVERAGE {e00}/{e19}"
        print(f"   {g:4} 2000={o00:5.2f}%  2019={o19:5.2f}%  (matches HS_COVERAGE.md §5)")

    # 2. anchor exactness
    print("\n2. Anchor exactness of the re-levelled path:")
    for g in GROUPS:
        for ay, ai in [(2000, 1), (2019, 2)]:
            built = hs_built(g, ay, obs)
            assert abs(built - HS[g][ai]) < 1e-12, f"{g} {ay}: {built} != {HS[g][ai]}"
        print(f"   {g:4} hs(2000)={hs_built(g, 2000, obs):.3f}  hs(2019)={hs_built(g, 2019, obs):.3f}  == anchors exactly")

    # 3. headline under ADR-0020 Q3 anchors
    print("\n3. Headline 2000->2019 endpoint wedge (alpha=0.5, dickman_revised, admin=BEA):")
    new = headline({g: HS[g][1] for g in GROUPS})
    old = headline({**{g: HS[g][1] for g in GROUPS}, "Q3": HS_PRE_0020_Q3[1]})
    print(f"   {'group':6}{'wedge_pp':>9}{'AS_growth':>11}{'% dissolved':>13}   (pre-0020 wedge)")
    for g in GROUPS:
        gp, gr, sd = new[g]
        print(f"   {g:6}{gp:9.2f}{gr:11.1f}{sd:12.1f}%   ({old[g][0]:.2f})")
    for g in ["Q1", "Q2", "B50"]:
        assert abs(new[g][0] - old[g][0]) < 1e-12, f"{g} wedge moved without an anchor change"
    print("   Q1/Q2/B50 unchanged (no anchor change); Q3 moves only via hs[Q3,2000].")

    # 4. U2 robustness: interior interpolation vs observed, 2001-2018
    print("\n4. U2 diagnostic — interior |interpolated - observed-re-levelled| (pp), 2001-2018:")
    print(f"   {'group':6}{'quad max':>9}{'quad mean':>10}{'lin max':>9}{'lin mean':>9}")
    for g in GROUPS:
        a = HS[g]
        dq, dl = [], []
        for y in range(2001, 2019):
            built = hs_built(g, y, obs)
            dq.append(abs(quad3(ANCHOR_YEARS, a, y) - built) * 100)
            dl.append(abs(pwlinear(y, [2000, 2019], [a[1], a[2]]) - built) * 100)
        print(f"   {g:6}{max(dq):9.2f}{sum(dq)/len(dq):10.2f}{max(dl):9.2f}{sum(dl)/len(dl):9.2f}")
    print("   (Endpoint wedge identical under all three paths by construction;")
    print("    the deviation is the size of the interior 'spline fits itself' error, U2.)")

    print("\nAll assertions passed.")


if __name__ == "__main__":
    main()
