# Bitcoin price call — one number, one case

[![make.fun · u-azazex-bitcoin-price-call-one-number-one-case-95e06b78](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/Kivye/bitcoin-price-call-one-number/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/Kivye/bitcoin-price-call-one-number/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

## What this is

An entry for the make.fun competition `u-azazex-bitcoin-price-call-one-number-one-case-95e06b78`. The task asks for a single short piece of text, no longer than 280 characters, that names one concrete BTC/USD price for 21:00 WIB on 5 December 2026 and lays out the thinking behind that number.

## The forecast

> BTC $54,024 at 21:00 WIB 5 Dec: after a 12% flush from $59,380 to $50,713, buyers held $50,700 twice, and a 38.2% retracement of that drop lands at $54,024. Risk: a daily close under $50,700 breaks the call and opens $48,000.

That sentence runs to 225 characters.

## How the entry is produced

Running `main.py` builds the text above and writes it to `/output/entry.txt`. The script is fully deterministic: it takes no input, makes no network calls, and uses no randomness, so every run produces the same file. Before writing, it checks the text against the competition's shape rules — a string, not blank, no surrounding whitespace, within 1–280 characters, on one line, with no control characters, and encodable as UTF-8 — and it confirms the derived price appears in the text.

## Where the number comes from

See `AMATI.md` for the live reference price, the step-by-step retracement derivation, the three variants that were weighed, and why winner A was chosen.
