#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes one sharp two-sentence BTC call for tomorrow (9 Dec 2026) to
/output/entry.txt. The call commits to one direction, one target, one
named 24-hour catalyst with its mechanism, and one exact invalidation
price. No network, no input, fully deterministic.
"""

CALL = (
    "Tomorrow BTC runs to $50,000 as the rebound off Saturday's $40,875 "
    "washout low keeps climbing: reclaiming the $48,767 December 7 high "
    "forces shorts to cover into the $50,000 round-number magnet. "
    "Dead if BTC closes the day below $45,000."
)


def main() -> None:
    import os

    # Gate check, same bounds the sealed scorer enforces: 1-400 chars.
    assert 1 <= len(CALL) <= 400, "call must be 1-400 characters"
    assert CALL.strip(), "call must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
