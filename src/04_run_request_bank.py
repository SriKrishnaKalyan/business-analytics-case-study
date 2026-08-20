"""
04_run_request_bank.py - execute every request-bank query, export the results.

Each sql/rb*.sql runs against the MySQL warehouse; results land in
exports/request_bank/<name>.csv (these also feed the Power BI dashboard and
the Excel workbook). The printed output is the analyst's eyeball check.

Run:  python src/04_run_request_bank.py
"""
import sys
from pathlib import Path

import pandas as pd
from sqlalchemy import text

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.db import get_engine  # noqa: E402

SQL_DIR = ROOT / "sql"
OUT_DIR = ROOT / "exports" / "request_bank"


def run() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    engine = get_engine()
    files = sorted(SQL_DIR.glob("rb*.sql"))
    print(f"Running {len(files)} request-bank queries...\n")
    for f in files:
        query = f.read_text(encoding="utf-8")
        df = pd.read_sql(text(query), engine)
        out = OUT_DIR / f"{f.stem}.csv"
        df.to_csv(out, index=False)
        print("=" * 78)
        print(f"{f.stem}  ({len(df)} rows -> {out.name})")
        with pd.option_context("display.width", 120, "display.max_columns", 12):
            print(df.head(12).to_string(index=False))
        print()
    engine.dispose()
    print("All request-bank exports written.")


if __name__ == "__main__":
    run()
