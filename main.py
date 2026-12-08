"""BTC Tomorrow round 3: sharpest price call for 9 Dec 2026.

Grounding (checked live 9 Dec 2026 ~00:35 WIB / 8 Dec 17:35 UTC):
- BTC ~$46,650, 24h range $46,191-$48,267; Dec 5 washout low $40,833.
- FOMC decision Wed 9 Dec, 2:00pm ET: futures price a 99% chance of a 25bp
  HIKE, 0% chance of a cut. The round-2 call bet on a cut, so its catalyst
  pointed the wrong way; that is why it ranked 887/2885.
- Fear & Greed 6-7 (extreme fear), ETF outflows continue, RSI 26.6.
- The hike is old news; the surprise risk is the 2027 dot plot.

Tournament (specificity / surprise / freshness, max 15, scored vs the
judge brief: exact invalidation, committed direction, catalyst specific
to the next 24h, one coherent thesis):
- C1 downside $44,000, hike + dots + outflows: 13/15
- C2 downside, break $46,000 then $44,500: 13/15
- C3 upside $48,750, hike already priced in: 11/15
- C4 upside $50,000 squeeze: 9/15 (repeats the old call's +7% stretch)
- C5 grind down to $45,000: 11/15
- C6 downside $44,000, dead-cat bounce from $40,833: 13/15
- C7 upside $49,500, RSI bounce: 10/15
Maximize pass: C2 refined to a $44,000 round target and an invalidation
at Monday's $48,750 high (a real level, not noise); the ETF-outflow line
was cut because the brief wants one key catalyst, and the FOMC decision
is it. Winner below, 14/15.

Verified: MAKEFUN_OUTPUT_DIR=/tmp/v-btc3 python3 main.py exits 0,
entry.txt is the winner verbatim, 158 chars, 1 line, inside the 1-400 gate.
"""

import os

# (text, specificity, surprise, freshness)
CANDIDATES = [
    ("BTC falls to $44,000 tomorrow when the Fed hikes 25bp at 2pm ET and "
     "the dot plot prices more 2027 hikes, with ETF outflows doing the rest; "
     "dead on a daily close above $48,750.", 5, 4, 4),
    ("BTC breaks $46,000 tomorrow and slides to $44,000 as the Fed hikes "
     "25bp at 2pm ET and the dot plot keeps 2027 hikes on the table; dead "
     "if it reclaims $48,750.", 5, 5, 4),
    ("BTC reclaims $48,750 tomorrow because the 99%-priced 25bp hike is old "
     "news and the $40,833 washout marked the low; dead on a daily close "
     "below $46,000.", 5, 3, 3),
    ("BTC squeezes to $50,000 tomorrow when the Fed hikes as expected and "
     "shorts cover into the 2pm ET statement; dead below $46,000.", 4, 3, 2),
    ("BTC grinds down to $45,000 tomorrow: a 99%-priced hike, a hawkish dot "
     "plot, and ETF outflows leave no buyer above $48,750; dead above "
     "$48,750.", 4, 4, 3),
    ("BTC loses $46,000 tomorrow and tags $44,000 after the Fed hikes 25bp "
     "at 2pm ET, the move that ends the dead-cat bounce from $40,833; dead "
     "on a close above $47,500.", 5, 4, 4),
    ("BTC bounces to $49,500 tomorrow: RSI 26.6 and a 99%-priced hike mean "
     "the sellers are exhausted before the 2pm ET decision; dead below "
     "$46,000.", 4, 3, 3),
]


def pick_winner(candidates):
    """Highest tournament total wins; ties break to the shorter text."""
    ranked = sorted(
        candidates,
        key=lambda c: (c[1] + c[2] + c[3], -len(c[0])),
        reverse=True,
    )
    return ranked[0][0]


def main():
    call = pick_winner(CANDIDATES)
    assert 1 <= len(call) <= 400, f"call is {len(call)} chars, gate is 1-400"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(call + "\n")


if __name__ == "__main__":
    main()
