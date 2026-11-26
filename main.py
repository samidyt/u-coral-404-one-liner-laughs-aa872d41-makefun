#!/usr/bin/env python3
"""One-Liner Laughs — make.fun bounty entry.

Writes a single funny line (at most 200 characters) to /output/entry.txt.
Deterministic, no network, no secrets, no input.
"""

import os

# Draft 2 (final): sharper reversal — asked the AI to write vows,
# the AI proposed instead. Setup leads one way, payoff flips the roles.
JOKE = "I asked ChatGPT to write my wedding vows and it proposed to me instead."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = JOKE.strip()
    if not line:
        raise ValueError("entry line is empty")
    if len(line) > 200:
        raise ValueError(f"entry line is {len(line)} characters, over the 200 limit")
    if "\n" in line:
        raise ValueError("entry line must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
