"""
duckdb_conn.py
==============
Central DuckDB connection factory.
All DB access MUST go through this module.
"""

import duckdb
from .paths import DUCKDB_PATH


def get_connection(read_only: bool = False) -> duckdb.DuckDBPyConnection:
    """
    Returns a DuckDB connection with safe defaults.
    """
    con = duckdb.connect(
        database=str(DUCKDB_PATH),
        read_only=read_only
    )

    # Safe settings
    con.execute("PRAGMA threads=4;")
    con.execute("PRAGMA enable_progress_bar=false;")

    return con
