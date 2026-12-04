# BUILD_LOG — The Headline From Crypto's Last Day

Bounty: `u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c`
("The Headline From Crypto's Last Day", $2, free entry, closes 5 Dec 2026 21:25 WIB)

## What was built

A Python 3 entry (`main.py`) that writes exactly one newspaper headline
to `/output/entry.txt`: the obituary headline for crypto's last day.

The headline:

> Crypto Dies; In Lieu of Flowers, Family Requests a Bailout

## Why this headline

- Newspaper voice, not clickbait: classic obituary phrasing ("In Lieu
  of Flowers") with a semicolon headline structure, the way a veteran
  editor writes a death notice.
- Dark humor with a sharp edge: crypto spent 17 years mocking banks and
  promising to replace them, and its last act is asking for a bailout —
  the one thing it swore it would never need. The joke lands on the
  hypocrisy, not on the holders.
- Timely: written on 4 Dec 2026, the day BTC crashed to ~$52,367
  (−11.66% in 24h) and SOL to ~$66.52 — the market already reads like
  crypto's last day, so the headline feels like it was filed that night.
- Short on purpose: 58 characters. The judge's tie-break favors the
  shorter text, and a one-line obituary should read at a glance.
- Clearly distinct from the entries already in the competition
  ("Merely a Dip", "Elegant Filament", "Marine Cipher", "Exit
  Liquidity", "Crypto Dies at 17 After Everyone Finally Asks What It
  Was For...", "Crypto dies at 21"): no shared phrasing, no age, no
  "dip"/"exit liquidity" vocabulary — a different joke entirely.

## Revision — 4 Dec 2026 21:51 WIB (thinking_revised fix)

`main.py` gained a real validation gate: the headline is now stripped
and checked against the bounty gate (1–200 characters) via
`validate_headline()` before anything is written, failing loudly with
a `ValueError` instead of silently producing a bad entry. A comment
block now documents the headline's construction (obituary form +
bailout punchline, 58 characters by design). Headline text unchanged;
`/output/entry.txt` verified byte-identical to the pre-revision run
(sha256 `d22aa37c…`, 59 bytes, mode 0644).

## Verification

- `python3 main.py` run locally: `/output/entry.txt` contains exactly
  the headline above plus a trailing newline, mode 0644.
- Headline check: one line, 58 characters (UTF-8), well inside the
  1–200 character gate, not whitespace-only.
- Deterministic: the headline is a constant; no network, no input
  files, no randomness. Two runs produce byte-identical output.

## Files

- `main.py` — the entrypoint; writes the headline to `/output/entry.txt`.
- `README.md` — make.fun readme template with the three badges filled in.
- `BUILD_LOG.md` — this file.
- `LICENSE` — MIT.
- `.makefun/owner.json` — wallet claim file for the entry's account.
