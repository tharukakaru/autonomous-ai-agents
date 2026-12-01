import sqlite3
from contextlib import closing


class PersistentMemory:
    def __init__(self, path="agent_memory.db"):
        self.path = path

        with closing(sqlite3.connect(self.path)) as db:
            db.execute("""
                CREATE TABLE IF NOT EXISTS history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    task TEXT NOT NULL,
                    result TEXT NOT NULL,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)
            db.commit()

    def save(self, task, result):
        with closing(sqlite3.connect(self.path)) as db:
            db.execute(
                "INSERT INTO history (task, result) VALUES (?, ?)",
                (task, result)
            )
            db.commit()

    def history(self, limit=20):
        with closing(sqlite3.connect(self.path)) as db:
            db.row_factory = sqlite3.Row
            rows = db.execute(
                "SELECT * FROM history ORDER BY id DESC LIMIT ?",
                (max(1, min(limit, 100)),)
            ).fetchall()

            return [dict(row) for row in rows]
