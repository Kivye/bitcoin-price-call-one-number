#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case — entry program (v1).

Emits the v1 forecast as /output/entry.txt: exactly one text, 1-280
characters, UTF-8, no trailing newline. Fully deterministic: fixed text,
no network access, no randomness, no environment reads except the
output-directory override below.
"""

import os

ENTRY_TEXT = "BTC $54,024 at 21:00 WIB 5 Dec: after a 12% flush from $59,380 to $50,713, buyers held $50,700 twice, and a 38.2% retracement of that drop lands at $54,024. Risk: a daily close under $50,700 breaks the call and opens $48,000."
# Verified locally: 225 characters / 225 bytes, one line, no trailing newline.
# Price derivation (code-computed from live Bitstamp 24h data, 4 Dec ~09:55 WIB):
#   drop $59,380.29 -> $50,713.05, range $8,667.24; 38.2% retracement =
#   $50,713.05 + 0.382 * $8,667.24 = $54,023.94 -> $54,024.


def ensure_valid(text: str) -> str:
    """Reject anything the kit gate would refuse, before writing."""
    if not isinstance(text, str):
        raise TypeError("entry must be a str")
    if not text.strip():
        raise ValueError("entry must not be blank or whitespace-only")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1..280 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    for ch in text:
        if ord(ch) < 0x20:
            raise ValueError("entry must not contain control characters")
    text.encode("utf-8")
    return text


def main() -> None:
    text = ensure_valid(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
