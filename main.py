"""BTC Tomorrow: Sharpest Price Call Wins.

Writes one sentence predicting tomorrow's (9 Dec 2026) BTC price to
$MAKEFUN_OUTPUT_DIR/entry.txt. Runs offline: every number below was
checked against live sources on 8 Dec 2026 and baked in as a constant.

Grounded facts (checked 8 Dec 2026, ~07:00 WIB / 00:00 UTC):
- BTC traded near $47,800, after breaking above $48,000 intraday
  (CoinGecko via Bybit: $47,797 at 07:39 UTC; PANews: broke $48,000).
- Saturday's low was about $40,800, the weakest in nearly three years
  (Cointelegraph, 8 Dec 2026).
- The selloff was driven by the NSA post-quantum warning plus AI
  encryption rumors; Anthropic and OpenAI said Saturday their findings
  pose no immediate threat, and BTC rebounded about 19% off the low.
- Daily RSI hit 11.4, a record oversold extreme (Cointelegraph).
- Wednesday 9 Dec is the FOMC meeting: a 25bp hike is expected with
  unanimous odds per CME FedWatch (Cointelegraph).
- $50,000 is the first resistance and the bullish trigger; $45,000 is
  the bearish trigger (Coin Edition, 8 Dec 2026).
"""

import os

# The call, drafted and sharpened through the maximize cycle (see README).
ENTRY = (
    "BTC reclaims $50,000 tomorrow as the quantum-panic unwind carries "
    "the oversold bounce off Saturday's $40,800 low into Wednesday's "
    "FOMC, where a 25bp hike is already expected; a daily close below "
    "$45,000 kills the call."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
