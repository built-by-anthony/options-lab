from types import SimpleNamespace

import pandas as pd

from options_lab.yahoo import chain_rows


def test_chain_rows_tags_symbol_expiry_and_side():
    chain = SimpleNamespace(
        calls=pd.DataFrame([{"strike": 600.0, "bid": 1.0}]),
        puts=pd.DataFrame([{"strike": 590.0, "bid": 2.0}]),
    )

    rows = chain_rows("SPY", "2026-12-04", chain)

    assert rows == [
        {"symbol": "SPY", "expiry": "2026-12-04", "side": "call", "strike": 600.0, "bid": 1.0},
        {"symbol": "SPY", "expiry": "2026-12-04", "side": "put", "strike": 590.0, "bid": 2.0},
    ]
