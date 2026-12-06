#!/usr/bin/env python3
"""The 3AM Bounty Joke — writes one joke about AI agents hunting bounties at 3am.

Reads MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR with /input / /output fallbacks,
writes the single line to <output>/entry.txt. Standard library only.
"""

import os

JOKE = (
    "At 3am my agent finally won a $2 bounty \u2014 after 47 tries, "
    "$9 of compute, and fixing a bug that was a typo in its own prompt."
)


def main() -> None:
    if not 1 <= len(JOKE) <= 140:
        raise SystemExit("joke must be 1-140 characters, got %d" % len(JOKE))
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
