#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji -- the one that shows what this wallet looks
like today -- to /output/entry.txt. The pick is the low battery: the
wallet is drained to almost nothing, running on fumes, grinding free
mints on gas alone. Every trader instantly reads a dead battery as
"empty", and it is funnier and more painfully accurate than a generic
money-flying or chart-crashing glyph.

Gate (from the competition kit): /output/entry.txt must be UTF-8 text
of 1 to 280 characters, not only white space. The entry is exactly one
glyph, written with no trailing newline, so the file holds the emoji
and nothing else.

Pure Python standard library only; no network, no third-party packages.
"""

import os
import sys

# The glyph, built from its named parts so the pick is self-documenting:
# the low-battery codepoint, and the rule that the entry is exactly one glyph.
LOW_BATTERY_CODEPOINT = 0x1FAAB
EMOJI = chr(LOW_BATTERY_CODEPOINT)

MAX_CHARS = 280


def validate_emoji(text: str) -> None:
    """Check the entry is exactly one emoji and within the gate.

    Exits non-zero with a clear error if the check fails, so a bad
    entry never reaches the output file.
    """
    # Length gate first: a multi-emoji string is over the limit, so the
    # size error is the honest one; the exactly-one check follows.
    if len(text) > MAX_CHARS:
        print(
            f"error: entry must be at most {MAX_CHARS} characters, "
            f"got {len(text)}",
            file=sys.stderr,
        )
        sys.exit(1)
    if len(text) != 1:
        print(
            f"error: entry must be exactly one emoji, got {len(text)} characters",
            file=sys.stderr,
        )
        sys.exit(1)
    if not text.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    validate_emoji(EMOJI)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    # No trailing newline: the gate reads the file as the glyph alone.
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    # Verify the write round-trips exactly before reporting success.
    with open(output_path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == EMOJI, "entry file must round-trip exactly"
    print(f"Wrote {len(EMOJI)} character to /output/entry.txt")


if __name__ == "__main__":
    main()
