"""
run_pipeline.py - one-command rebuild: ingest -> warehouse -> quality gate ->
request bank -> Excel model. Notebooks are run/read separately (they're the
analysis narrative, not pipeline stages).

Run:  python src/run_pipeline.py     (MySQL running + .env configured)
"""
import runpy
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STAGES = ["01_ingest.py", "02_build_warehouse.py", "03_data_quality.py",
          "04_run_request_bank.py", "05_export_excel.py"]


def main() -> int:
    start = time.time()
    for stage in STAGES:
        print("\n" + "=" * 72 + f"\nSTAGE: {stage}\n" + "=" * 72)
        try:
            runpy.run_path(str(ROOT / stage), run_name="__main__")
        except SystemExit as e:
            if e.code:
                print(f"\nPipeline ABORTED at {stage} (exit {e.code}).")
                return int(e.code)
    print(f"\nPipeline complete in {time.time() - start:.1f}s.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
