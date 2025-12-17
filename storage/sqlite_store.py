# storage/sqlite_store.py

import sqlite3
from pathlib import Path
from datetime import datetime


class SQLiteStore:
    """
    SQLite-backed persistent store for tick data.
    """

    def __init__(self, db_path: Path):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS ticks (
                    timestamp TEXT,
                    symbol TEXT,
                    price REAL,
                    qty REAL
                )
            """)
            conn.commit()

    def insert_tick(self, tick: dict):
        """
        Inserts a single tick into SQLite.
        """
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                "INSERT INTO ticks VALUES (?, ?, ?, ?)",
                (
                    tick["timestamp"].isoformat(),
                    tick["symbol"],
                    tick["price"],
                    tick["qty"],
                ),
            )
            conn.commit()
