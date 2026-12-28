
import sqlite3
from pathlib import Path
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

DB_PATH = Path(__file__).parent / "habits.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS habits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                minutes INTEGER NOT NULL,
                date TEXT NOT NULL
            )
        """)

def get_today() -> str:
    """Return today's date in Indian Standard Time."""
    return datetime.now(
        ZoneInfo("Asia/Kolkata")
    ).strftime("%Y-%m-%d")

def log_habit(name: str, minutes: int) -> dict:
    """Save a completed activity reported by the user.

    Args:
        name: Name of the completed activity.
        minutes: Actual duration in minutes.
    """

    name = name.strip()

    if not name:
        return {"status": "error",
                "message": "Habit name is required."}

    if type(minutes) is not int or not 0 <= minutes <= 1440:
        return {"status": "error",
                "message": "Invalid duration."}

    today = get_today()

    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO habits (name, minutes, date)
            VALUES (?, ?, ?)
            """,
            (name, minutes, today)
        )

    return {
        "status": "success",
        "name": name,
        "minutes": minutes,
        "date": today
    }

def get_records(days: int = 7) -> list:
    """Retrieve habit records from the last specified days."""

    if type(days) is not int or not 1 <= days <= 365:
        raise ValueError("Days must be between 1 and 365.")

    today = datetime.fromisoformat(get_today()).date()
    start = today - timedelta(days=days - 1)

    with get_connection() as conn:
        conn.row_factory = sqlite3.Row

        rows = conn.execute(
            """
            SELECT id, name, minutes, date
            FROM habits
            WHERE date BETWEEN ? AND ?
            ORDER BY date DESC, id DESC
            """,
            (start.isoformat(), today.isoformat())
        ).fetchall()

    return [dict(row) for row in rows]

def get_report(days: int = 1) -> dict:
    """Calculate productivity over the last specified days.

    Args:
        days: Number of calendar days including today.
    """

    if type(days) is not int or not 1 <= days <= 365:
        return {"status": "error",
                "message": "Invalid reporting period."}

    records = get_records(days)

    total = sum(r["minutes"] for r in records)

    breakdown = {}

    for record in records:
        name = record["name"]
        breakdown[name] = (
            breakdown.get(name, 0)
            + record["minutes"]
        )

    return {
        "status": "success",
        "period_days": days,
        "total_minutes": total,
        "activities_logged": len(records),
        "breakdown": breakdown
    }

init_db()