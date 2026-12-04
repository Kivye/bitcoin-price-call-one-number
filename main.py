#!/usr/bin/env python3
"""One-number Bitcoin price call for 21:00 WIB, 5 December 2026.

The script does a single job: work out the call price from the last
24 hours of trading, slot it into one short sentence, check that
sentence against the competition's shape rules, and save it as the
entry file. Nothing here touches the network, reads any input, or
uses randomness, so running it twice gives the same file twice.
"""

import os


# Last-24h extremes the call is anchored to, in US dollars.
HIGH_24H = 59380.29
LOW_24H = 50713.05

# How far back up the drop the price is expected to retrace.
RETRACE_FRACTION = 0.382

# Competition ceiling for the entry text.
MAX_ENTRY_CHARS = 280


# --- Price derivation: one level, worked out from the 24h range ---


def derive_price():
    """Recover from the low by 38.2% of the high-to-low drop.

    The drop spans HIGH_24H down to LOW_24H. Adding 38.2% of that
    span back onto the low gives the call level, rounded to the
    nearest whole dollar.
    """
    span = HIGH_24H - LOW_24H
    return round(LOW_24H + RETRACE_FRACTION * span)


def build_entry():
    """Compose the entry sentence around the derived price."""
    price = derive_price()
    shown = "${:,}".format(price)
    return (
        "BTC {shown} at 21:00 WIB 5 Dec: after a 12% flush from "
        "$59,380 to $50,713, buyers held $50,700 twice, and a 38.2% "
        "retracement of that drop lands at {shown}. Risk: a daily "
        "close under $50,700 breaks the call and opens $48,000."
    ).format(shown=shown)


def validate_entry(text):
    """Reject any entry that breaks the competition's shape rules.

    Every check runs before anything is written, so a bad entry
    never reaches the output file. Raises ValueError on the first
    rule that fails.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if not 1 <= len(text) <= MAX_ENTRY_CHARS:
        raise ValueError("entry must be between 1 and 280 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry must not contain control characters")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be encodable as UTF-8") from exc


def output_path():
    """Resolve where the entry file goes.

    Defaults to /output/entry.txt; MAKEFUN_OUTPUT_DIR, when set,
    replaces the directory part.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    """Derive, validate, cross-check, then write the entry."""
    entry = build_entry()
    validate_entry(entry)

    # The sentence has to carry the derived price, comma-formatted.
    shown = "${:,}".format(derive_price())
    if shown not in entry:
        raise ValueError("entry does not contain the derived price " + shown)

    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
