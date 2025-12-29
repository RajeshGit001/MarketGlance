# Table Design Rules

## Raw Tables
- Schema follows CSV columns exactly
- No renaming
- No unit conversion
- No regex parsing
- One file row = one table row

## Mandatory Metadata Columns (added by ingestion)
- source_file
- load_date
- load_ts

## Numeric Units
- Crore / Lakh values stored as numeric
- Conversion logic ONLY in transform layer

## Never Allowed
- Joining cash & FNO in raw tables
- Renaming columns during ingest
- Dropping columns during ingest
