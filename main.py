"""ETH forecast for tomorrow (make.fun bounty).

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
one price call, the thesis behind it, and the level at which the idea
is wrong. The judge ranks the sharpness of the argument, not the call
that lands closest.

Deterministic: no network, no clock, no randomness. The entry text is
one constant at the top, so it is easy to change.
"""
import os
from pathlib import Path

# --- The entry (edit this constant to change the forecast) ---
# Grounded on Bang Andri's SMC m15 read, 6 Dec 2026 ~19:43 WIB:
# ETH live 1,417.68; PDH 1,428.75; PDL 1,242.15; bullish BOS 16:45
# close 1,407.32 through LH 1,401.23; Long OB 1,392.23-1,406.55
# (mid 1,399.39), SL 1,385.97; BTC bullish BOS 19:15 through HH
# 45,379.9, BTC 45,762.5.
TEXT = (
    "ETH LONG to $1,430 tomorrow. Thesis: ETH printed a bullish BOS at "
    "16:45 (close 1,407.32 through LH 1,401.23) and now trades 1,417.68 "
    "inside a fresh Long order block (1,392.23-1,406.55, mid 1,399.39) "
    "that has not been retested. The trigger is BTC: its 19:15 bullish "
    "BOS broke HH 45,379.9 and BTC now trades 45,762.5, so ETH's next "
    "liquidity is its own prior-day high at 1,428.75 - a retest and break "
    "of PDH is the path of least resistance. Invalidation: a 15-minute "
    "close below $1,386 (under the OB's SL 1,385.97) kills the structure."
)


# The bounty gates one short text: 1-600 UTF-8 characters, not only
# white space. Fail loudly instead of submitting an entry the gate
# would refuse.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 600


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not text.strip():
        raise ValueError("entry text must not be only white space")
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(f"chars={len(TEXT)}")


if __name__ == "__main__":
    main()
