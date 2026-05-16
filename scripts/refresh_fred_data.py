#!/usr/bin/env python3
"""
Refresh raw price series from FRED. Run this when you want to update the data.

Pulls four annual series and saves CSVs into data/raw/:
  - DHLCRG3A086NBEA  BEA PCE Healthcare price index (annual NSA, 2017=100)
  - CPIMEDNS         BLS CPI Medical Care (monthly NSA, 1982-84=100) → annual avg
  - DHLCRC1A027NBEA  BEA PCE Healthcare nominal $ (annual)
  - PCECA            BEA PCE total nominal $ (annual)

Notes:
  - FRED CSV endpoint: https://fred.stlouisfed.org/graph/fredgraph.csv?id=<SERIES>
  - No API key required for public series.
  - If you hit a "data not available" period (e.g. for revisions), FRED returns ".".
"""
import io
import csv
from pathlib import Path
from urllib.request import urlopen
from urllib.error import URLError

REPO_ROOT = Path(__file__).resolve().parent.parent
RAW = REPO_ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)


def fetch_fred(series_id: str) -> list[tuple[str, str]]:
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}"
    print(f"  GET {url}")
    with urlopen(url, timeout=30) as r:
        text = r.read().decode("utf-8")
    rows = list(csv.reader(io.StringIO(text)))
    header, *body = rows
    # FRED CSV: DATE,<series_id> — second column name varies by release
    out = []
    for row in body:
        if len(row) >= 2 and row[1] != ".":
            out.append((row[0], row[1]))
    return out


def write_annual(series_id: str, out_name: str, col_name: str, year_filter: tuple[int, int] | None = None):
    rows = fetch_fred(series_id)
    out_path = RAW / out_name
    lo, hi = year_filter if year_filter else (-10**9, 10**9)
    with open(out_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", col_name])
        for (date, val) in rows:
            year = int(date.split("-")[0])
            if lo <= year <= hi:
                w.writerow([year, val])
    print(f"  ✓ wrote {out_path.name}  ({sum(1 for _ in open(out_path)) - 1} rows)")


def write_monthly_then_annualize(series_id: str, out_name: str, col_name: str,
                                  year_filter: tuple[int, int]):
    """For CPIMEDNS: pull monthly, compute annual averages."""
    rows = fetch_fred(series_id)
    lo, hi = year_filter
    by_year: dict[int, list[float]] = {}
    for (date, val) in rows:
        year = int(date.split("-")[0])
        if lo <= year <= hi:
            try:
                by_year.setdefault(year, []).append(float(val))
            except ValueError:
                pass
    out_path = RAW / out_name
    with open(out_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", col_name])
        for year in sorted(by_year):
            vals = by_year[year]
            if len(vals) >= 6:   # require at least 6 monthly obs for an annual avg
                w.writerow([year, f"{sum(vals)/len(vals):.3f}"])
    print(f"  ✓ wrote {out_path.name}  ({sum(1 for _ in open(out_path)) - 1} annual rows)")


def main():
    print("Pulling BEA PCE Healthcare chain-type price index (DHLCRG3A086NBEA)...")
    write_annual("DHLCRG3A086NBEA", "pce_health_raw.csv", "pce_health_2017base",
                 year_filter=(1988, 2019))

    print("Pulling BLS CPI Medical Care (CPIMEDNS), annualizing...")
    write_monthly_then_annualize("CPIMEDNS", "cpi_med_raw.csv", "cpi_med_19821984base",
                                  year_filter=(1988, 2019))

    print("Pulling BEA PCE Healthcare nominal $ (DHLCRC1A027NBEA)...")
    pce_health_nom = fetch_fred("DHLCRC1A027NBEA")
    print("Pulling BEA PCE total nominal $ (PCECA)...")
    pce_total_nom = fetch_fred("PCECA")

    health_by_year = {int(d.split("-")[0]): float(v) for (d, v) in pce_health_nom}
    total_by_year  = {int(d.split("-")[0]): float(v) for (d, v) in pce_total_nom}
    out_path = RAW / "pce_nominal_and_share.csv"
    with open(out_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", "pce_health_nom_B", "pce_total_nom_B", "s_health_aggregate"])
        for year in range(1988, 2020):
            if year in health_by_year and year in total_by_year:
                h = health_by_year[year]
                t = total_by_year[year]
                w.writerow([year, h, t, h / t])
    print(f"  ✓ wrote {out_path.name}")

    print("\nAll FRED series refreshed.  KFF EHBS premiums need manual update — see scripts/README_KFF.md")


if __name__ == "__main__":
    try:
        main()
    except URLError as e:
        raise SystemExit(f"Network error talking to FRED: {e}")
