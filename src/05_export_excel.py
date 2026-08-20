"""
05_export_excel.py - build the Excel deliverable (category what-if model).

Queries category-level performance from MySQL and writes
excel/category_model.xlsx with three sheets:

  data     - one row per category (revenue, orders, freight, review score)
  summary  - headline stats driven by live Excel formulas (not pasted values)
  what_if  - a small margin model: two yellow input cells (take rate %,
             freight subsidy %) flow through formulas to category-level
             profitability. Change the inputs, watch the answer move - that's
             the "model" part of business analysis.

The pivot table is deliberately left for YOU to build (20 min, guide in
excel/PIVOT_GUIDE.md) so the skill is genuinely yours.

Run:  python src/05_export_excel.py
"""
import sys
from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter
from sqlalchemy import text

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.db import get_engine  # noqa: E402

OUT_XLSX = ROOT / "excel" / "category_model.xlsx"
OUT_CSV = ROOT / "exports" / "category_performance.csv"

QUERY = """
SELECT
    p.product_category_english                          AS category,
    COUNT(DISTINCT i.order_id)                          AS orders,
    ROUND(SUM(i.price), 2)                              AS revenue,
    ROUND(SUM(i.freight_value), 2)                      AS freight,
    ROUND(AVG(r.review_score), 2)                       AS avg_review_score
FROM order_items i
JOIN products p       ON p.product_id = i.product_id
LEFT JOIN order_reviews r ON r.order_id = i.order_id
WHERE p.product_category_english IS NOT NULL
GROUP BY p.product_category_english
HAVING COUNT(DISTINCT i.order_id) >= 100
ORDER BY revenue DESC
"""


def build() -> None:
    engine = get_engine()
    df = pd.read_sql(text(QUERY), engine)
    engine.dispose()
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT_CSV, index=False)
    print(f"{len(df)} categories -> {OUT_CSV.name}")

    wb = Workbook()
    bold = Font(bold=True)
    input_fill = PatternFill("solid", fgColor="FFF2CC")   # yellow = editable
    header_fill = PatternFill("solid", fgColor="D9E1F2")

    # ---- Sheet 1: data ------------------------------------------------------
    ws = wb.active
    ws.title = "data"
    headers = list(df.columns)
    ws.append(headers)
    for c in range(1, len(headers) + 1):
        ws.cell(1, c).font = bold
        ws.cell(1, c).fill = header_fill
    for row in df.itertuples(index=False):
        ws.append(list(row))
    for c, w in enumerate([28, 10, 14, 12, 16], start=1):
        ws.column_dimensions[get_column_letter(c)].width = w
    n = len(df) + 1  # last data row

    # ---- Sheet 2: summary (live formulas) ----------------------------------
    s = wb.create_sheet("summary")
    s["A1"] = "Category performance - summary (formula-driven)"
    s["A1"].font = Font(bold=True, size=13)
    rows = [
        ("Categories", f"=COUNTA(data!A2:A{n})"),
        ("Total revenue (R$)", f"=SUM(data!C2:C{n})"),
        ("Total freight (R$)", f"=SUM(data!D2:D{n})"),
        ("Freight as % of revenue", f"=SUM(data!D2:D{n})/SUM(data!C2:C{n})"),
        ("Top category (by revenue)", f"=INDEX(data!A2:A{n},MATCH(MAX(data!C2:C{n}),data!C2:C{n},0))"),
        ("Weighted avg review score",
         f"=SUMPRODUCT(data!E2:E{n},data!C2:C{n})/SUM(data!C2:C{n})"),
        ("Revenue share of top 5",
         f"=SUM(LARGE(data!C2:C{n},1),LARGE(data!C2:C{n},2),LARGE(data!C2:C{n},3),"
         f"LARGE(data!C2:C{n},4),LARGE(data!C2:C{n},5))/SUM(data!C2:C{n})"),
    ]
    for i, (label, formula) in enumerate(rows, start=3):
        s.cell(i, 1, label).font = bold
        s.cell(i, 2, formula)
    s["B6"].number_format = "0.0%"
    s["B9"].number_format = "0.0%"
    s.column_dimensions["A"].width = 30
    s.column_dimensions["B"].width = 22

    # ---- Sheet 3: what-if margin model --------------------------------------
    w = wb.create_sheet("what_if")
    w["A1"] = "What-if: marketplace margin by category"
    w["A1"].font = Font(bold=True, size=13)
    w["A3"] = "INPUTS (edit the yellow cells)"
    w["A3"].font = bold
    w["A4"] = "Olist take rate (% of item revenue)"
    w["B4"] = 0.10
    w["A5"] = "Freight subsidy Olist absorbs (% of freight)"
    w["B5"] = 0.20
    for cell in ("B4", "B5"):
        w[cell].fill = input_fill
        w[cell].number_format = "0.0%"

    w["A7"] = "Category"; w["B7"] = "Revenue"; w["C7"] = "Freight"
    w["D7"] = "Take (R$)"; w["E7"] = "Freight cost (R$)"; w["F7"] = "Net margin (R$)"
    w["G7"] = "Margin % of revenue"
    for c in range(1, 8):
        w.cell(7, c).font = bold
        w.cell(7, c).fill = header_fill
    top15 = min(15, len(df))
    for i in range(top15):
        r = 8 + i
        w.cell(r, 1, f"=data!A{2+i}")
        w.cell(r, 2, f"=data!C{2+i}")
        w.cell(r, 3, f"=data!D{2+i}")
        w.cell(r, 4, f"=B{r}*$B$4")
        w.cell(r, 5, f"=C{r}*$B$5")
        w.cell(r, 6, f"=D{r}-E{r}")
        w.cell(r, 7, f"=F{r}/B{r}")
        w.cell(r, 7).number_format = "0.00%"
    total_row = 8 + top15
    w.cell(total_row, 1, "TOTAL (top 15)").font = bold
    for col, letter in [(2, "B"), (3, "C"), (4, "D"), (5, "E"), (6, "F")]:
        w.cell(total_row, col, f"=SUM({letter}8:{letter}{total_row-1})").font = bold
    w.cell(total_row, 7, f"=F{total_row}/B{total_row}").number_format = "0.00%"
    for c, width in enumerate([28, 13, 12, 12, 15, 15, 18], start=1):
        w.column_dimensions[get_column_letter(c)].width = width

    OUT_XLSX.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT_XLSX)
    print(f"Wrote {OUT_XLSX.name}: sheets data / summary / what_if "
          f"({top15}-category margin model, 2 input cells)")


if __name__ == "__main__":
    build()
