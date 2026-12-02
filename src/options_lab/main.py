import sys
from collections import Counter
from datetime import UTC, datetime
from pprint import pprint

from options_lab.snapshot import write_snapshot
from options_lab.yahoo import fetch_all


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "landing"
    captured_at = datetime.now(UTC)
    rows = fetch_all()
    if not rows:
        raise SystemExit("no rows fetched")
    path = write_snapshot(rows, captured_at, root=root)
    print(f"wrote {len(rows)} rows to {path}")
    print(dict(Counter(row["symbol"] for row in rows)))
    pprint(rows[:3])


if __name__ == "__main__":
    main()
