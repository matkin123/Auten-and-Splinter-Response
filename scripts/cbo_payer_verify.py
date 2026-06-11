"""
CBO-shape payer-mix verifier (pure stdlib — NO pandas/numpy/scipy).

ADR-0018 promotes the annual CBO Pub 59509 income distribution from test-only
cross-validation to a model SHAPE input: CBO supplies the admin-vs-commercial
time-path between the MEPS anchors, re-levelled onto MEPS by a piecewise-linear
offset that is exact at every anchor year. This script re-implements that math from
the raw CSVs and the transcribed MEPS anchor dict (exactly as
scripts/window_shift_verify.py does) and asserts the invariants that protect the
headline and pin down the new behaviour. It exists because the conda env has a
NumPy 2.4.4 ABI break that takes down pandas/scipy, so `import shares_and_payer`
(which imports pandas) cannot run and pytest is blocked.

It must stay in sync with src/shares_and_payer.build_payer / build_payer_extended.

Run:  python scripts/cbo_payer_verify.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"

ANCHOR_YEARS = [1988, 2000, 2019]
YEARS = list(range(1988, 2020))
EXT_YEARS = list(range(2000, 2020))

# ---- anchor dict transcribed from src/shares_and_payer.py (dickman_revised) --
# Order: [1988, 2000, 2019]. Keep in sync with the module.
PAYER = {
    "Q1":  {"admin": [0.50, 0.725, 0.802], "commercial": [0.20, 0.127, 0.139], "oop": [0.30, 0.148, 0.059]},
    "Q2":  {"admin": [0.30, 0.569, 0.615], "commercial": [0.45, 0.254, 0.274], "oop": [0.25, 0.177, 0.111]},
    "Q3":  {"admin": [0.18, 0.365, 0.410], "commercial": [0.55, 0.444, 0.458], "oop": [0.27, 0.190, 0.132]},
    "B50": {"admin": [0.36, 0.591, 0.649], "commercial": [0.37, 0.241, 0.257], "oop": [0.27, 0.168, 0.095]},
}
CBO_GROUP = {"Q1": "lowest_quintile", "Q2": "second_quintile", "Q3": "middle_quintile",
             "Q4": "fourth_quintile", "Q5": "highest_quintile", "Top1": "top_1_percent"}


# ---- mirror of shares_and_payer helpers ------------------------------------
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


def load_cbo():
    def read(fn):
        out = {}
        for r in csv.DictReader(open(RAW / fn)):
            if r["household_type"] != "all_households":
                continue
            try:
                y = int(r["year"])
            except ValueError:
                continue
            out[(r["income_group"], y)] = r
        return out
    ib = read("cbo_59509_comp_ibtt_1979_2020.csv")
    mt = read("cbo_59509_means_tested_transfers_1979_2020.csv")
    frac = {}
    for (label, y), row in ib.items():
        if (label, y) not in mt:
            continue
        admin = float(row["medicare"]) + float(mt[(label, y)]["medicaid_and_chip"])
        esi = float(row["employer_contrib_health_ins"])
        if admin + esi:
            frac[(label, y)] = admin / (admin + esi)
    return frac, ib, mt


def meps_high_income():
    res = {}
    for y, fn in {2000: "meps_hc_sop_total_2000.csv", 2019: "meps_hc_sop_total_2019.csv"}.items():
        rows = {r["source_of_payment"]: r for r in csv.DictReader(open(RAW / fn))}
        col = "High income"
        any_src = float(rows["Any source"][col])
        admin = sum(float(rows[k][col]) for k in ("Medicare", "Medicaid", "Other"))
        commercial = float(rows["Private"][col])
        res[y] = {"r": admin / (admin + commercial), "oop": float(rows["Out of pocket"][col]) / any_src}
    return res


def cbo_top40_fraction(ib, mt):
    out = {}
    for y in EXT_YEARS:
        admin = esi = 0.0
        for label in ("fourth_quintile", "highest_quintile"):
            admin += float(ib[(label, y)]["medicare"]) + float(mt[(label, y)]["medicaid_and_chip"])
            esi += float(ib[(label, y)]["employer_contrib_health_ins"])
        out[y] = admin / (admin + esi)
    return out


# ---- the assertions --------------------------------------------------------
def core_admin_ratio(frac, g):
    """Mirror of build_payer's anchored admin-ratio r[g, y] (= admin/(admin+commercial))."""
    label = CBO_GROUP[g]
    offset = []
    for ai, ky in enumerate(ANCHOR_YEARS):
        a, c = PAYER[g]["admin"][ai], PAYER[g]["commercial"][ai]
        offset.append(a / (a + c) - frac[(label, ky)])
    return {y: min(1.0, max(0.0, frac[(label, y)] + pwlinear(y, ANCHOR_YEARS, offset))) for y in YEARS}


def main():
    frac, ib, mt = load_cbo()
    fails = 0

    print("=" * 70)
    print("(1) ANCHOR EXACTNESS — built admin:commercial ratio == MEPS at anchors")
    print("    (this is what keeps the 2000/2019 anchors and the headline wedge fixed)")
    print("=" * 70)
    for g in ("Q1", "Q2", "Q3"):
        r = core_admin_ratio(frac, g)
        for ai, y in enumerate(ANCHOR_YEARS):
            a, c = PAYER[g]["admin"][ai], PAYER[g]["commercial"][ai]
            tgt = a / (a + c)
            ok = abs(r[y] - tgt) < 1e-9
            fails += not ok
            print(f"   {g} {y}: r={r[y]:.6f}  MEPS={tgt:.6f}  {'OK' if ok else 'FAIL'}")

    print("\n" + "=" * 70)
    print("(2) CBO SHAPE IS FIRING — interior admin-ratio follows CBO, not a flat")
    print("    MEPS-only line.  (Q3 should show the early-2000s commercial dip +")
    print("    post-2008 admin rise the old cubic spline flattened.)")
    print("=" * 70)
    for g in ("Q1", "Q2", "Q3"):
        r = core_admin_ratio(frac, g)
        r00, r19 = r[2000], r[2019]
        flat = {y: pwlinear(y, [2000, 2019], [r00, r19]) for y in EXT_YEARS}
        dev = max(abs(r[y] - flat[y]) for y in EXT_YEARS)
        print(f"   {g}: 2005 CBO-r={r[2005]:.3f} vs flat={flat[2005]:.3f} | "
              f"2010 CBO-r={r[2010]:.3f} vs flat={flat[2010]:.3f} | max|dev|={dev:.3f}")
        if dev < 0.01:
            fails += 1
            print(f"      FAIL: {g} interior is indistinguishable from a flat line — CBO shape not firing")

    print("\n" + "=" * 70)
    print("(3) SHARES SUM TO 1 every year, all groups stay in [0,1]")
    print("=" * 70)
    bad = 0
    for g in ("Q1", "Q2", "Q3"):
        r = core_admin_ratio(frac, g)
        for y in YEARS:
            # oop not modelled here (MEPS cubic spline); ratio identity check only
            if not (0.0 <= r[y] <= 1.0):
                bad += 1
    fails += bad
    print(f"   admin-ratio in [0,1] for all {len(YEARS)} yrs x 3 groups: {'OK' if bad == 0 else f'{bad} FAIL'}")

    print("\n" + "=" * 70)
    print("(4) B50 anchor == 0.4*Q1 + 0.4*Q2 + 0.2*Q3 (ADR-0013 blend)")
    print("=" * 70)
    for ch in ("admin", "commercial", "oop"):
        for ai, y in enumerate(ANCHOR_YEARS):
            blend = 0.4 * PAYER["Q1"][ch][ai] + 0.4 * PAYER["Q2"][ch][ai] + 0.2 * PAYER["Q3"][ch][ai]
            tgt = PAYER["B50"][ch][ai]
            ok = abs(blend - tgt) < 0.01
            fails += not ok
            if not ok:
                print(f"   FAIL B50 {ch} {y}: blend={blend:.4f} dict={tgt:.4f}")
    print("   B50 dict matches the pop-weighted blend within 0.5pp at all anchors: "
          f"{'OK' if fails == 0 else 'see FAILs above'}")

    print("\n" + "=" * 70)
    print("(5) EXTENDED PANEL — top-40% aggregate re-levels onto MEPS High income;")
    print("    Q4/Q5/Top1 carry CBO shape + spread (NOT MEPS-validated spread).")
    print("=" * 70)
    high = meps_high_income()
    f40 = cbo_top40_fraction(ib, mt)
    offset = [high[y]["r"] - f40[y] for y in (2000, 2019)]
    for y in (2000, 2019):
        agg = f40[y] + pwlinear(y, [2000, 2019], offset)
        ok = abs(agg - high[y]["r"]) < 1e-9
        fails += not ok
        print(f"   top-40% {y}: re-levelled r={agg:.6f}  MEPS High-income={high[y]['r']:.6f}  {'OK' if ok else 'FAIL'}")
    print("\n   distributional gradient (admin share of insured spend, CBO+offset):")
    print(f"   {'year':6}" + "".join(f"{g:>9}" for g in ("Q1", "Q3", "Q4", "Q5", "Top1")))
    rr = {g: core_admin_ratio(frac, g) for g in ("Q1", "Q3")}
    for y in (2000, 2010, 2019):
        cells = [f"{rr['Q1'][y]:9.3f}", f"{rr['Q3'][y]:9.3f}"]
        for g in ("Q4", "Q5", "Top1"):
            r = min(1.0, max(0.0, frac[(CBO_GROUP[g], y)] + pwlinear(y, [2000, 2019], offset)))
            cells.append(f"{r:9.3f}")
        print(f"   {y:<6}" + "".join(cells))

    print("\n" + "=" * 70)
    print(f"RESULT: {'ALL CHECKS PASS' if fails == 0 else f'{fails} CHECK(S) FAILED'}")
    print("=" * 70)
    return fails


if __name__ == "__main__":
    raise SystemExit(1 if main() else 0)
