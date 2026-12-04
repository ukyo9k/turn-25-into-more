#!/usr/bin/env python3
"""Turn $25 into more in 7 days: one line.

Writes a single concrete, checkable one-line plan to /output/entry.txt.
Python 3.13, standard library only, no network, deterministic.
"""

import os

ENTRY = (
    "Buy 5 thrift-store jackets at $3 each ($15), list them today at $12 each "
    "on Facebook Marketplace, sell 4 by day 7 for $48, keep $10 for fees; "
    "target $45 in hand; if none sell in 2 days, cut to $8 and relist on eBay."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 240):
        raise ValueError(f"entry must be 1-240 characters, got {len(text)}")
    if not text or text.isspace():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    payload = text.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as f:
        f.write(payload)
    # Byte-level round-trip check: what landed on disk must be exactly
    # the text we meant to write, with no added newline or re-encoding.
    with open(OUTPUT_PATH, "rb") as f:
        on_disk = f.read()
    if on_disk != payload:
        raise ValueError("round-trip mismatch: bytes on disk differ from entry")
    round_tripped = on_disk.decode("utf-8")
    if round_tripped != text:
        raise ValueError("round-trip mismatch: decoded text differs from entry")
    if len(round_tripped) != len(text) or "\n" in round_tripped:
        raise ValueError("round-trip mismatch: length or line count changed")


if __name__ == "__main__":
    main()
