import sqlite3
from pathlib import Path


class SentStore:
    """알림을 보낸 공고 ID를 SQLite에 기록."""

    def __init__(self, path: str | Path):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(path)
        with self.db:
            self.db.execute(
                "CREATE TABLE IF NOT EXISTS sent ("
                "job_id TEXT PRIMARY KEY, sent_at TEXT DEFAULT CURRENT_TIMESTAMP)"
            )

    def was_sent(self, job_id: str) -> bool:
        query = "SELECT 1 FROM sent WHERE job_id = ?"
        return self.db.execute(query, (job_id,)).fetchone() is not None

    def mark_sent(self, job_id: str) -> None:
        with self.db:
            self.db.execute("INSERT OR IGNORE INTO sent (job_id) VALUES (?)", (job_id,))

    def close(self) -> None:
        self.db.close()
