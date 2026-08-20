"""
01_ingest.py  -  INGEST stage (fully automated, no Kaggle account needed).

Downloads both datasets anonymously via `kagglehub` (public datasets need no
credentials) and lands them in data/raw/:

  * Olist Brazilian E-Commerce - 9 CSVs, ~100k orders, 2016-2018. The main
    case-study data. License: CC BY-NC-SA 4.0.
  * Cookie Cats - the mobile-game A/B test (90k players) for the experiment
    readout. Framed as a separate product-analytics engagement.

kagglehub caches downloads under ~/.cache/kagglehub, so re-runs are instant.

Run:  python src/01_ingest.py
"""
import shutil
from pathlib import Path

import kagglehub

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

DATASETS = {
    "olistbr/brazilian-ecommerce": "olist",
    "yufengsui/mobile-games-ab-testing": "cookie_cats",
}


def ingest() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    for slug, label in DATASETS.items():
        print(f"Fetching {slug} ...")
        src = Path(kagglehub.dataset_download(slug))
        copied = 0
        for f in sorted(src.rglob("*.csv")):
            dest = RAW / f.name
            if not dest.exists():
                shutil.copy2(f, dest)
            copied += 1
        print(f"  {label}: {copied} CSV file(s) -> {RAW}")
    print("\nRaw data ready:")
    for f in sorted(RAW.glob("*.csv")):
        print(f"  {f.name:48s} {f.stat().st_size/1e6:7.1f} MB")


if __name__ == "__main__":
    ingest()
