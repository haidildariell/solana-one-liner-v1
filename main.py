#!/usr/bin/env python3
"""The Solana One-Liner Open - entry.

Writes the one-liner to /output/entry.txt with no trailing newline.
Deterministic: same line, same bytes, every run.
"""

import os

LINE = "Send money home on Solana and it lands before your mom finishes saying hello."


def validate_line(line):
    """Gate 1-200 chars: the line must be a real one-liner, not empty."""
    assert isinstance(line, str), "line must be a string"
    assert 1 <= len(line) <= 200, "line must be 1-200 characters"
    assert line.strip(), "line must not be whitespace only"
    return line


def build_output():
    """Return the validated entry bytes payload (no trailing newline)."""
    return validate_line(LINE)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_output())


if __name__ == "__main__":
    main()
