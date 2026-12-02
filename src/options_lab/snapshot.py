from datetime import datetime


def add_capture_time(rows: list[dict], captured_at: datetime) -> list[dict]:
    return [{**row, "captured_at": captured_at} for row in rows]
