#!/usr/bin/env python3
"""The Headline From Crypto's Last Day — make.fun entry.

Writes exactly one newspaper headline to /output/entry.txt: the obituary
headline for crypto's last day, in the voice of a veteran newspaper
editor with a dark sense of humor.

Deterministic, no network calls, no input files. The headline is a
constant in this file, so every run produces byte-identical output.
"""

import os

HEADLINE = "Crypto Dies; In Lieu of Flowers, Family Requests a Bailout"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(HEADLINE + "\n")
    # The file itself (not /output) is made world-readable for the grader.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
