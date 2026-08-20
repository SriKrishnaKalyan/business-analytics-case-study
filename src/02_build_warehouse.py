"""
02_build_warehouse.py - LOAD the Olist tables into MySQL.

Applies the cleaning rules the EDA established, at load time:
  * reviews deduped to the LATEST review per order (EDA trap #4);
  * English category names joined onto products (EDA trap #5);
  * datetimes parsed properly;
  * everything else loaded faithfully - analysis-time filters (e.g. delivered
    only) live in the queries, where they're visible and auditable.

The DDL is explicit and typed (sql/create_tables.sql). Comments are stripped
before splitting on ';' - a lesson learned the hard way in the credit-risk
project.

Run:  python src/02_build_warehouse.py     (MySQL must be running; see .env)
"""
import sys
from pathlib import Path

import pandas as pd
from sqlalchemy import text

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.db import ensure_database, get_engine  # noqa: E402

RAW = ROOT / "data" / "raw"
DDL = ROOT / "sql" / "create_tables.sql"

DATE_COLS = {
    "orders": ["order_purchase_timestamp", "order_approved_at",
               "order_delivered_carrier_date", "order_delivered_customer_date",
               "order_estimated_delivery_date"],
    "order_reviews": ["review_creation_date", "review_answer_timestamp"],
    "order_items": ["shipping_limit_date"],
}


def load_frames() -> dict[str, pd.DataFrame]:
    customers = pd.read_csv(RAW / "olist_customers_dataset.csv")
    orders = pd.read_csv(RAW / "olist_orders_dataset.csv",
                         parse_dates=DATE_COLS["orders"])
    items = pd.read_csv(RAW / "olist_order_items_dataset.csv",
                        parse_dates=DATE_COLS["order_items"])
    payments = pd.read_csv(RAW / "olist_order_payments_dataset.csv")

    reviews = pd.read_csv(RAW / "olist_order_reviews_dataset.csv",
                          parse_dates=DATE_COLS["order_reviews"])
    n0 = len(reviews)
    reviews = (reviews.sort_values("review_creation_date")
                      .drop_duplicates("order_id", keep="last"))
    print(f"reviews deduped to latest per order: {n0:,} -> {len(reviews):,}")

    products = pd.read_csv(RAW / "olist_products_dataset.csv")
    translation = pd.read_csv(RAW / "product_category_name_translation.csv")
    products = products.merge(translation, on="product_category_name", how="left")
    products = products.rename(columns={"product_category_name_english":
                                        "product_category_english"})
    products = products[["product_id", "product_category_name",
                         "product_category_english", "product_weight_g",
                         "product_length_cm", "product_height_cm",
                         "product_width_cm"]]

    sellers = pd.read_csv(RAW / "olist_sellers_dataset.csv")

    return {"customers": customers, "orders": orders, "order_items": items,
            "order_payments": payments, "order_reviews": reviews,
            "products": products, "sellers": sellers}


def build() -> None:
    frames = load_frames()
    ensure_database()
    engine = get_engine()

    ddl = DDL.read_text(encoding="utf-8")
    ddl = "\n".join(line.split("--", 1)[0] for line in ddl.splitlines())
    with engine.begin() as conn:
        for stmt in [s.strip() for s in ddl.split(";") if s.strip()]:
            conn.execute(text(stmt))

    for name, df in frames.items():
        df.to_sql(name, engine, if_exists="append", index=False,
                  chunksize=5000, method="multi")
        with engine.connect() as conn:
            n = conn.execute(text(f"SELECT COUNT(*) FROM {name}")).scalar()
        print(f"  {name:16s} {n:>9,} rows loaded")

    engine.dispose()
    print("\nWarehouse ready (database: olist).")


if __name__ == "__main__":
    build()
