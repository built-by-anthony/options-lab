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
    ticker = yf.Ticker(symbol)
    rows = []
    backed_off = False
    for expiry in ticker.options:
        while True:
            try:
                rows += chain_rows(symbol, expiry, ticker.option_chain(expiry))
                break
            except YFRateLimitError:
                if backed_off:
                    raise
                print(f"{symbol}: rate limited at {expiry}, waiting {backoff:.0f}s", flush=True)
                backed_off = True
                time.sleep(backoff)
        time.sleep(pause)
    return rows


def fetch_all(symbols: list[str] = SYMBOLS) -> list[dict]:
    rows = []
    for symbol in symbols:
        try:
            symbol_rows = fetch_symbol(symbol)
            rows += symbol_rows
            print(f"{symbol}: {len(symbol_rows)} rows", flush=True)
        except YFRateLimitError:
            print(f"{symbol}: rate limited twice, skipping", flush=True)
    return rows
