from datetime import UTC, datetime

import pyarrow.parquet as pq

from options_lab.snapshot import add_capture_time, write_snapshot


def test_every_row_gets_the_same_capture_time():
    captured_at = datetime(2026, 12, 2, 14, 35, tzinfo=UTC)
    rows = [{"symbol": "SPT"}, {"symbol": "QQQ"}]

    result = add_capture_time(rows, captured_at)

    assert [r["captured_at"] for r in result] == [captured_at, captured_at]


def test_original_fields_are_kept():
    captured_at = datetime(2026, 12, 2, 14, 35, tzinfo=UTC)

    result = add_capture_time([{"symbol": "SPY", "bid": 1.0}], captured_at)

    assert result[0]["symbol"] == "SPY"
    assert result[0]["bid"] == 1.0


def test_write_snapshot_partitions_by_new_york_date(tmp_path):
    captured_at = datetime(2026, 12, 2, 14, 35, tzinfo=UTC)  # 09:35 ET

    path = write_snapshot([{"symbol": "SPY"}], captured_at, root=str(tmp_path))

    assert path == f"{tmp_path}/dt=2026-12-02/snapshot_093500.parquet"


def test_written_rows_carry_capture_time(tmp_path):
    captured_at = datetime(2026, 12, 2, 14, 35, tzinfo=UTC)

    path = write_snapshot([{"symbol": "SPY"}, {"symbol": "QQQ"}], captured_at, root=str(tmp_path))

    table = pq.read_table(path).to_pylist()
    assert [r["captured_at"] for r in table] == [captured_at, captured_at]
