"""Run SQL against the course database.

  python run.py "SELECT * FROM juice_products"         run a query you type
  python run.py exercises/sql/01_read_the_shelf.sql    run a query in a file
  python run.py --tables                               list tables and columns
  python run.py "SELECT ..." --csv out.csv             save the result for Excel
"""
from __future__ import annotations

import argparse
import sqlite3
import sys
from pathlib import Path

import pandas as pd

DB = Path(__file__).parent / "data" / "pricing.db"


def connect() -> sqlite3.Connection:
    if not DB.exists():
        sys.exit("No database yet. Build it first:  python scripts/build_database.py")
    return sqlite3.connect(f"file:{DB}?mode=ro", uri=True)  # read-only: you cannot break it


def query(con: sqlite3.Connection, sql: str) -> pd.DataFrame:
    """Run one query and return the rows as a table."""
    cur = con.execute(sql)
    return pd.DataFrame(cur.fetchall(), columns=[c[0] for c in cur.description])


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("query", nargs="?", help="SQL text, or the path of a .sql file")
    p.add_argument("--tables", action="store_true", help="list every table and its columns")
    p.add_argument("--csv", metavar="FILE", help="save the result to a CSV file")
    p.add_argument("--rows", type=int, default=30, help="rows to print (default 30)")
    a = p.parse_args()
    con = connect()
    if a.tables:
        for (t,) in con.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY 1").fetchall():
            cols = [c[1] for c in con.execute(f"PRAGMA table_info({t})")]
            print(f"\n{t}\n  " + ", ".join(cols))
        return
    if not a.query:
        p.print_help()
        return
    path = Path(a.query) if a.query.endswith(".sql") else None
    sql = path.read_text(encoding="utf-8") if path else a.query
    if not any(x.strip() and not x.strip().startswith("--") for x in sql.splitlines()):
        sys.exit(f"{a.query} has no query in it yet. Write one under the comments.")
    try:
        df = query(con, sql)
    except sqlite3.Error as err:
        sys.exit(f"The database could not run that query: {err}")
    with pd.option_context("display.max_columns", 40, "display.width", 160):
        print(df.head(a.rows).to_string(index=False))
    print(f"\n{len(df):,} rows" + (f" (showing {a.rows})" if len(df) > a.rows else ""))
    if a.csv:
        df.to_csv(a.csv, index=False)
        print(f"Saved to {a.csv}")


if __name__ == "__main__":
    main()
