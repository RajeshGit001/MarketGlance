"""
settings.py
===========
Global constants & data handling rules.
"""

# ------------------------------------------------------------------
# DATE FORMATS
# ------------------------------------------------------------------

DATE_FORMAT_DDMMYYYY = "%d-%m-%Y"
DATE_FORMAT_YYYYMMDD = "%Y-%m-%d"

# ------------------------------------------------------------------
# NUMERIC SCALE RULES
# ------------------------------------------------------------------
# IMPORTANT:
# We DO NOT normalize Lakhs/Crores at ingestion time.
# Raw values are stored exactly as in CSV.
# Any conversion happens ONLY in derived views.
# ------------------------------------------------------------------

PRESERVE_RAW_NUMBERS = True

# ------------------------------------------------------------------
# INGESTION BEHAVIOR
# ------------------------------------------------------------------

APPEND_ONLY = True
FAIL_ON_SCHEMA_MISMATCH = True
