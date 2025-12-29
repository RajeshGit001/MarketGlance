# MarketGlance – Clean Architecture

## Objective
MarketGlance ingests NSE daily market files (Pre-Open + Bhavcopy),
stores them safely in DuckDB, and produces reliable market insights.

This architecture is designed to be:
- Append-only
- Auditable
- Non-destructive
- Easy to rebuild
- Easy to extend

---

## Core Principles

1. One CSV type → One DuckDB table
2. No column mixing across instruments
3. No transformations during ingestion
4. Derived logic happens only after raw data is stored
5. DuckDB accessed only via Python (no CLI dependency)
6. Files are auto-detected and incrementally appended
7. Duplicate prevention is mandatory

---

## Data Flow (High Level)

Raw CSV Files
    ↓
02_ingest (append-only raw tables)
    ↓
03_validate (sanity & integrity checks)
    ↓
04_transform (units, normalization, derived fields)
    ↓
05_query (views, joins, analytics)

---

## Tables Are Immutable
Raw tables are never updated.
If logic changes → new derived table or view.

This guarantees reproducibility.
