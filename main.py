"""BTC Tomorrow fix entry (round 2): sharp one-sentence call for 9 Dec 2026.

Grounded in live market data checked 8 Dec 2026 (CoinGecko/CoinGlass):
BTC ~$47,400, today range $46,045-$48,750, down ~20% on the week after
a washout low near $40,800, Fear & Greed 7, Fed decision landing tomorrow.
Tournament winner 15/15: one direction ($50,000), named catalyst (Fed cut),
mechanism (bear trap + short covering through $48,750), exact invalidation
(daily close below $46,000). Verified: entry.txt is exactly 157 chars,
1 sentence, UTF-8, inside the 1-400 gate.
"""

import os

CALL = (
    "BTC breaks $50,000 tomorrow when the Fed cuts: the $40,800 washout "
    "becomes a bear trap and shorts cover through $48,750; dead on a daily "
    "close below $46,000."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
