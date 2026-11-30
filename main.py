#!/usr/bin/env python3
"""The Solana One-Liner Open entry.

Writes a single one-line pitch for the Solana network to
/output/entry.txt. The line is a fixed, deterministic string: it
pitches what the network itself does well (near-instant, near-free
money movement across borders) to someone who has never used it,
with no mention of any coin, price, or return.
"""

import os

LINE = "Send money home on Solana and it lands before your mom finishes saying hello."


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
