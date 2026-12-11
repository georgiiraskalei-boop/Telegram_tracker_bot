from pathlib import Path
import sqlite3
from datetime import datetime, timezone


class ExpenseStorage:
    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS expenses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    chat_id INTEGER NOT NULL,
                    amount REAL NOT NULL,
                    date TEXT NOT NULL,
                    category TEXT NOT NULL,
                    raw_text TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
                """
            )
            conn.commit()

    def add_expense(
        self,
        chat_id: int,
        amount: float,
        date: str,
        category: str,
        raw_text: str,
    ) -> int:
        created_at = datetime.now(timezone.utc).isoformat()
        with self._connect() as conn:
            cursor = conn.execute(
                """
                INSERT INTO expenses (chat_id, amount, date, category, raw_text, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (chat_id, amount, date, category, raw_text, created_at),
            )
            conn.commit()
            return int(cursor.lastrowid)

    def get_recent(self, chat_id: int, limit: int = 5) -> list[dict]:
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT id, amount, date, category, created_at
                FROM expenses
                WHERE chat_id = ?
                ORDER BY id DESC
                LIMIT ?
                """,
                (chat_id, limit),
            ).fetchall()
        return [dict(row) for row in rows]