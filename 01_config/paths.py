"""
paths.py
========
Canonical filesystem paths for MarketGlance project.

RULES:
- Do NOT hardcode paths anywhere else
- All ingestion scripts must import from here
- Paths reflect ACTUAL folder structure on disk
"""

from pathlib import Path

# ------------------------------------------------------------------
# PROJECT ROOTS
# ------------------------------------------------------------------

PROJECT_ROOT = Path(r"D:\Pre-Open_Hub")
SCRIPTS_ROOT = PROJECT_ROOT / "Scripts" / "MarketGlance"

# ------------------------------------------------------------------
# PRE-OPEN DATA
# ------------------------------------------------------------------

CASH_PREOPEN_DIR = PROJECT_ROOT / "PreOpen" / "Cash_PreOpenData"
FNO_PREOPEN_DIR  = PROJECT_ROOT / "PreOpen" / "FnO_PreOpenData"

# ------------------------------------------------------------------
# CASH BHAVCOPY
# ------------------------------------------------------------------

CASH_BHAVCOPY_DIR = PROJECT_ROOT / "Bhavcopy" / "CashBhavCopy"

# Example file:
# sec_bhavdata_full_01122025.csv

# ------------------------------------------------------------------
# F&O BHAVCOPY (CORRECTED & VERIFIED)
# ------------------------------------------------------------------

FNO_BHAVCOPY_EXTRACTED_DIR = (
    PROJECT_ROOT
    / "Bhavcopy"
    / "F&OBhavCopy"
    / "_extracted"
)

# Structure:
# _extracted/
#   └── DDMMYY/
#       ├── foDDMMYY.csv   (Futures)
#       └── opDDMMYY.csv   (Options)

# ------------------------------------------------------------------
# DATABASE
# ------------------------------------------------------------------

DUCKDB_DIR = PROJECT_ROOT / "DuckDB"
DUCKDB_PATH = DUCKDB_DIR / "marketglance.duckdb"

# ------------------------------------------------------------------
# SAFETY CHECKS
# ------------------------------------------------------------------

def validate_paths() -> None:
    """
    Validate that all critical paths exist.
    Fail fast if something is wrong.
    """
    required_dirs = [
        CASH_PREOPEN_DIR,
        FNO_PREOPEN_DIR,
        CASH_BHAVCOPY_DIR,
        FNO_BHAVCOPY_EXTRACTED_DIR,
    ]

    for d in required_dirs:
        if not d.exists():
            raise FileNotFoundError(f"Required path missing: {d}")

    DUCKDB_DIR.mkdir(parents=True, exist_ok=True)
