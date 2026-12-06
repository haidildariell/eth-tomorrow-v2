"""ETH Tomorrow: Sharpest Price Call Wins — entry v2.

Prints the single Dec 7 closing-price call for ETH, with its thesis
and its falsifiable invalidation condition. Deterministic: the same
text on every run, no input, no network, no file reads.
"""

CALL = "ETH closes at $1,438 on Dec 7."

THESIS = (
    "The Dec 4 flush liquidated $3.76B of longs and left perp funding "
    "deeply negative, so the crowded side is now short — and the $1,494 "
    "short-liquidation cluster is the only magnet left on the board. "
    "Thin weekend books let spot drive price through the $1,424 "
    "24-hour high into that pocket, triggering partial short "
    "liquidations, but sellers at the cluster itself plus the $70M "
    "Dec 4 ETF outflow cap the move, so the close lands beneath "
    "$1,494, never through it."
)

INVALIDATION = (
    "Wrong if ETH prints a 6-hour close below $1,242 — that lower low "
    "kills the squeeze-toward-resistance structure."
)

ENTRY = " ".join([CALL, THESIS, INVALIDATION])


def build_entry():
    # Every part must name a concrete price level, or the entry is broken.
    for part in (CALL, THESIS, INVALIDATION):
        assert "$" in part, "entry part missing a price level"
    return ENTRY


def main():
    print(build_entry())


if __name__ == "__main__":
    main()
