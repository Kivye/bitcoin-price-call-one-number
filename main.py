#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case — entry program (v1, rebuild).

Rebuilt in a post-open session (competition opened 2026-12-04T03:03:00Z;
this session started after that). Emits the v1 forecast as
/output/entry.txt: exactly one text, 1-280 characters, UTF-8, no trailing
newline. Fully deterministic: fixed text, no network access, no
randomness, no environment reads except the output-directory override
below.
"""

import os

# Live reference levels (Bitstamp 24h data, fetched 4 Dec ~09:55 WIB):
#   24h high $59,380.29, 24h low $50,713.05, last $51,903.12 (-12.37% on day).
HIGH_24H = 59380.29
LOW_24H = 50713.05
RETRACE = 0.382  # 38.2% Fibonacci retracement of the $59,380 -> $50,713 flush
PRICE = round(LOW_24H + RETRACE * (HIGH_24H - LOW_24H))  # = 54,024

ENTRY_TEXT = "BTC $54,024 at 21:00 WIB 5 Dec: after a 12% flush from $59,380 to $50,713, buyers held $50,700 twice, and a 38.2% retracement of that drop lands at $54,024. Risk: a daily close under $50,700 breaks the call and opens $48,000."
# Verified: 225 characters / 225 bytes, one line, no trailing newline.
# Rebuild check (post-open session): output must stay byte-identical —
# /output/entry.txt sha256 ea6bfabd239e03fb633bfdee136440903a8164852b8fab870f597a0e0c06fdd2.
# The stated price is derived from the constants above, not typed freehand:
#   $50,713.05 + 0.382 * ($59,380.29 - $50,713.05) = $54,023.94 -> $54,024.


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
    # The number in the text must be the derived price, not a stray figure.
    if "$%s" % format(PRICE, ",") not in text:
        raise ValueError("entry text does not state the derived price $%s"
                         % format(PRICE, ","))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
