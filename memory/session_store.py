"""
SQLite-backed session persistence for KRAFT 2.0.

Schema:
  sessions(id TEXT PK, created_at TEXT, updated_at TEXT, messages TEXT, last_report TEXT)
  Dates stored as ISO-8601 UTC strings (e.g. "2026-06-01T10:00:00").
  messages stored as JSON array of {role, content} dicts.
"""
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

_DB = Path("data/sessions.db")


def _conn() -> sqlite3.Connection:
    _DB.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(_DB)
    con.execute(
        """CREATE TABLE IF NOT EXISTS sessions (
            id          TEXT PRIMARY KEY,
            created_at  TEXT NOT NULL,
            updated_at  TEXT NOT NULL,
            messages    TEXT NOT NULL DEFAULT '[]',
            last_report TEXT NOT NULL DEFAULT ''
        )"""
    )
    con.commit()
    return con


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")


def save_session(session_id: str, messages: list[dict], last_report: str = "") -> None:
    with _conn() as con:
        now = _now()
        con.execute(
            """INSERT INTO sessions (id, created_at, updated_at, messages, last_report)
               VALUES (?, ?, ?, ?, ?)
               ON CONFLICT(id) DO UPDATE SET
                   updated_at  = excluded.updated_at,
                   messages    = excluded.messages,
                   last_report = excluded.last_report""",
            (session_id, now, now, json.dumps(messages), last_report),
        )


def load_session(session_id: str) -> dict | None:
    with _conn() as con:
        row = con.execute(
            "SELECT messages, last_report, created_at FROM sessions WHERE id = ?",
            (session_id,),
        ).fetchone()
    if not row:
        return None
    return {
        "messages": json.loads(row[0]),
        "last_report": row[1],
        "created_at": row[2],
    }


def list_sessions() -> list[dict]:
    with _conn() as con:
        rows = con.execute(
            "SELECT id, created_at, updated_at FROM sessions ORDER BY updated_at DESC LIMIT 50"
        ).fetchall()
    return [{"id": r[0], "created_at": r[1], "updated_at": r[2]} for r in rows]
