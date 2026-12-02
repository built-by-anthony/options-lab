from datetime import UTC, datetime

from options_lab.snapshot import add_capture_time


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
