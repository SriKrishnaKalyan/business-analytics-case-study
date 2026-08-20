"""
test_project.py - the checks that matter for an analytics case study:
the warehouse grain holds, the request bank runs, the headline numbers that
the memos quote are reproducible, and the A/B stats are sane.
"""
import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

RAW = ROOT / "data" / "raw"
RB = ROOT / "exports" / "request_bank"


def _db_reachable() -> bool:
    try:
        from sqlalchemy import text
        from src.db import get_engine
        eng = get_engine()
        with eng.connect() as conn:
            conn.execute(text("SELECT 1"))
        eng.dispose()
        return True
    except Exception:
        return False


DB = pytest.mark.skipif(not _db_reachable(), reason="MySQL not reachable")


@DB
def test_warehouse_grain_and_dedupe():
    from sqlalchemy import text
    from src.db import get_engine
    eng = get_engine()
    with eng.connect() as conn:
        assert conn.execute(text("SELECT COUNT(*) FROM orders")).scalar() == 99441
        dup = conn.execute(text(
            "SELECT COUNT(*) FROM (SELECT order_id FROM order_reviews "
            "GROUP BY order_id HAVING COUNT(*) > 1) d")).scalar()
        assert dup == 0  # the latest-review-per-order guarantee
    eng.dispose()


@DB
def test_grain_trap_numbers_hold():
    """RB-03: the naive fan-out join must inflate revenue vs the honest totals."""
    df = pd.read_csv(RB / "rb03_finance_revenue_reconciliation.csv")
    a, b, c = df.total_brl.values
    assert a < b < c          # items < payments < wrong-join
    assert c - a > 500_000    # the inflation is material, not rounding


@pytest.mark.skipif(not (RB / "rb07_cx_reviews_vs_lateness.csv").exists(),
                    reason="request bank not run")
def test_lateness_review_gap():
    """The 1.7-star gap the memos are built on."""
    df = pd.read_csv(RB / "rb07_cx_reviews_vs_lateness.csv").set_index("delivery_outcome")
    gap = df.loc["on_time", "avg_score"] - df.loc["late", "avg_score"]
    assert gap > 1.5


@pytest.mark.skipif(not (RAW / "cookie_cats.csv").exists(), reason="data not ingested")
def test_ab_result_reproduces():
    """gate_30 beats gate_40 on day-7 retention, significantly."""
    from statsmodels.stats.proportion import proportions_ztest
    cc = pd.read_csv(RAW / "cookie_cats.csv")
    g = cc.groupby("version").agg(n=("userid", "count"), x=("retention_7", "sum"))
    z, p = proportions_ztest(g.x.values, g.n.values)
    assert g.loc["gate_30", "x"] / g.loc["gate_30", "n"] > \
           g.loc["gate_40", "x"] / g.loc["gate_40", "n"]
    assert p < 0.01


def test_excel_model_exists_with_formulas():
    from openpyxl import load_workbook
    path = ROOT / "excel" / "category_model.xlsx"
    if not path.exists():
        pytest.skip("excel model not built")
    wb = load_workbook(path)
    assert {"data", "summary", "what_if"} <= set(wb.sheetnames)
    assert str(wb["what_if"]["F8"].value).startswith("=")  # live formulas, not values
