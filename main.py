#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — entry writer.

Writes a single short Bitcoin outlook text to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys

ENTRY = "Bitcoin trades near $47,100 on 8 December, down 21% in a week after flushing to $40,864 on 6 December, then snapping back to a $48,094 close on 7 December. The flush reset funding and leverage; what matters now is spot ETF flows and the Federal Reserve's rate decision on 10 December. A cut with dovish guidance lifts risk assets into thin holiday liquidity; a hawkish hold caps the bounce near $50,000. Halving-era supply stays tight and exchange balances keep falling, so the sellers are mostly forced, not structural. Christmas Day call: $52,000, range $46,000-$58,000, confidence 55%. Wrong if BTC closes below $44,000 before 20 December, or spot ETF flows print net negative for five straight sessions."

OUTPUT_FILENAME = "entry.txt"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    text = ENTRY.strip()
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
