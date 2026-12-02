import time

import yfinance as yf
from yfinance.exceptions import YFRateLimitError

SYMBOLS = ["SPY", "QQQ", "TLT"]


def chain_rows(symbol: str, expiry: str, chain) -> list[dict]:
    rows = []
    for side, frame in (("call", chain.calls), ("put", chain.puts)):
        for record in frame.to_dict("records"):
            rows.append({"symbol": symbol, "expiry": expiry, "side": side, **record})
    return rows


def fetch_symbol(symbol: str, pause: float = 1.0, backoff: float = 60.0) -> list[dict]:
    ticket = yf.Ticker(symbol)
    rows = []
    for expiry in ticket.options:
        for attempt in (1, 2):
            try:
                rows += chain_rows(symbol, expiry, ticket.option_chain(expiry))
                break
            except YFRateLimitError:
                if attempt == 2:
                    raise
        time.sleep(backoff)
    return rows


def fetch_all(symbols: list[str] = SYMBOLS) -> list[dict]:
    rows = []
    for symbol in symbols:
        try:
            rows += fetch_symbol(symbol)
        except YFRateLimitError:
            print(f"{symbol}: rate limited twice, skipping")
    return rows
