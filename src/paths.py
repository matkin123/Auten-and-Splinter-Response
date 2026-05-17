"""
paths.py — repo-relative path resolution.

All modules and scripts import REPO_ROOT, DATA_RAW, DATA_DERIVED, OUTPUTS_DIR
from here. This is the only place that knows where the repo root is.

Layout assumed:
    REPO_ROOT/
        src/             ← this file lives here
        data/raw/        ← primary-source CSVs + A&S xlsx
        data/derived/    ← model outputs (sensitivity etc.)
        outputs/         ← rendered PNGs
"""
from pathlib import Path

SRC_DIR       = Path(__file__).resolve().parent
REPO_ROOT     = SRC_DIR.parent
DATA_RAW      = REPO_ROOT / "data" / "raw"
DATA_DERIVED  = REPO_ROOT / "data" / "derived"
OUTPUTS_DIR   = REPO_ROOT / "outputs"
DOCS_DIR      = REPO_ROOT / "docs"

# Specific commonly-accessed files
AS_XLSX             = DATA_RAW / "AutenSplinter-IncomeIneq.xlsx"
PCE_DEFLATOR_CSV    = DATA_RAW / "pce_deflator.csv"
INCOME_AT_CSV       = DATA_RAW / "income_at.csv"
PCE_HEALTH_RAW_CSV  = DATA_RAW / "pce_health_raw.csv"
CPI_MED_RAW_CSV     = DATA_RAW / "cpi_med_raw.csv"
PCE_NOMINAL_CSV     = DATA_RAW / "pce_nominal_and_share.csv"
KFF_FAMILY_CSV      = DATA_RAW / "kff_family_premium.csv"
NHEA_TABLE_21_XLSX  = DATA_RAW / "nhea_table_21.xlsx"

# Intermediate pickles (written by build_data_pkl, read by chart scripts)
DATA_PKL          = SRC_DIR / "data.pkl"
INCOME_DATA_PKL   = SRC_DIR / "income_data.pkl"

# Ensure derived & outputs dirs exist
DATA_DERIVED.mkdir(parents=True, exist_ok=True)
OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
