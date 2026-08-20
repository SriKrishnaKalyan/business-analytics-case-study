"""
db.py - MySQL connection helper (same .env pattern as the credit-risk project).

Credentials come from the git-ignored `.env`; CI overrides with a single
DB_URL pointing at its MySQL service container. URL.create() escapes special
characters in passwords safely.
"""
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

DATABASE = os.getenv("MYSQL_DATABASE", "olist")


def _mysql_url(with_db: bool = True) -> URL:
    return URL.create(
        "mysql+pymysql",
        username=os.getenv("MYSQL_USER", "root"),
        password=os.getenv("MYSQL_PASSWORD", ""),
        host=os.getenv("MYSQL_HOST", "localhost"),
        port=int(os.getenv("MYSQL_PORT", "3306")),
        database=DATABASE if with_db else None,
    )


def get_engine():
    override = os.getenv("DB_URL")
    if override:
        return create_engine(override, pool_pre_ping=True)
    return create_engine(_mysql_url(with_db=True), pool_pre_ping=True)


def ensure_database() -> None:
    if os.getenv("DB_URL"):
        return
    server = create_engine(_mysql_url(with_db=False))
    with server.connect() as conn:
        conn.execute(text(
            f"CREATE DATABASE IF NOT EXISTS {DATABASE} "
            "CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci"))
    server.dispose()
