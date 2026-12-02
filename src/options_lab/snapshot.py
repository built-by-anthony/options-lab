import os
from datetime import datetime
from zoneinfo import ZoneInfo

import pyarrow as pa
import pyarrow.parquet as pq

LANDING_ROOT = "/Volumes/options_lab/raw/landing"
NEW_YORK = ZoneInfo("America/New_York")


def add_capture_time(rows: list[dict], captured_at: datetime) -> list[dict]:
    return [{**row, "captured_at": captured_at} for row in rows]


def write_snapshot(rows: list[dict], captured_at: datetime, root: str = LANDING_ROOT) -> str:
    local = captured_at.astimezone(NEW_YORK)
    path = f"{root}/dt={local:%Y-%m-%d}/snapshot_{local:%H%M%S}.parquet"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    pq.write_table(pa.Table.from_pylist(add_capture_time(rows, captured_at)), path)
    return path
