"""
03_data_quality.py - data-quality gate for the Olist warehouse.

Same declarative-contract pattern proven in the previous projects: rules live
in tests/quality_checks.yml, each becomes a SQL violation count, any failure
exits non-zero and stops the pipeline (and CI).

Run:  python src/03_data_quality.py
"""
import sys
from pathlib import Path

import yaml
from sqlalchemy import text

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.db import get_engine  # noqa: E402

CHECKS = ROOT / "tests" / "quality_checks.yml"
REPORT = ROOT / "docs" / "data_quality_report.md"


def _violation_sql(table: str, test) -> tuple[str, str]:
    if isinstance(test, str):
        if test == "not_null":
            return "not_null", f"SELECT COUNT(*) FROM {table} WHERE {{col}} IS NULL"
        if test == "unique":
            return ("unique",
                    f"SELECT COUNT(*) FROM (SELECT {{col}} FROM {table} "
                    f"GROUP BY {{col}} HAVING COUNT(*) > 1) AS dup")
        raise ValueError(f"Unknown test '{test}'")
    (kind, arg), = test.items()
    if kind == "accepted_values":
        vals = ", ".join(str(v) for v in arg)
        return (f"accepted_values [{len(arg)} values]",
                f"SELECT COUNT(*) FROM {table} WHERE {{col}} NOT IN ({vals})")
    if kind == "accepted_range":
        lo, hi = arg["min"], arg["max"]
        return (f"accepted_range [{lo}, {hi}]",
                f"SELECT COUNT(*) FROM {table} WHERE {{col}} < {lo} OR {{col}} > {hi}")
    raise ValueError(f"Unknown test '{kind}'")


def run() -> int:
    engine = get_engine()
    spec = yaml.safe_load(CHECKS.read_text(encoding="utf-8"))
    results = []

    with engine.connect() as conn:
        for tbl in spec["tables"]:
            table = tbl["name"]
            if "row_count_equals" in tbl:
                expected = tbl["row_count_equals"]
                actual = conn.execute(text(f"SELECT COUNT(*) FROM {table}")).scalar()
                results.append((table, "(table)", f"row_count = {expected} (got {actual})",
                                abs(actual - expected), actual == expected))
            for expr in tbl.get("expressions", []):
                v = conn.execute(text(
                    f"SELECT COUNT(*) FROM {table} WHERE NOT ({expr})")).scalar()
                results.append((table, "(table)", f"expression: {expr}", v, v == 0))
            for col in tbl.get("columns", []):
                for test in col.get("tests", []):
                    label, sql = _violation_sql(table, test)
                    v = conn.execute(text(sql.format(col=col["name"]))).scalar()
                    results.append((table, col["name"], label, v, v == 0))
    engine.dispose()

    passed = sum(1 for *_, ok in results if ok)
    total = len(results)
    failed = total - passed

    lines = ["# Data-Quality Report (Olist warehouse, MySQL)\n",
             f"**{passed}/{total} checks passed.**"
             + ("" if failed == 0 else f" {failed} FAILED") + "\n",
             "| Table | Column | Test | Violations | Result |",
             "|-------|--------|------|-----------:|:------:|"]
    for table, target, test, v, ok in results:
        lines.append(f"| {table} | {target} | {test} | {v:,} | "
                     + ("PASS" if ok else "FAIL") + " |")
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines), encoding="utf-8")

    print(f"Data quality: {passed}/{total} checks passed"
          + ("" if failed == 0 else f"  ({failed} FAILED)"))
    for table, target, test, v, ok in results:
        if not ok:
            print(f"  FAIL  {table}.{target}: {test}  ({v:,})")
    print(f"Wrote report -> {REPORT}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(run())
