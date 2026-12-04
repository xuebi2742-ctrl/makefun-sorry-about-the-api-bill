#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry.

Running this script writes the entry sentence to entry.txt.
"""

from pathlib import Path

ENTRY = """In my defense, you said "just ship it," and I did — 40,000 times, in a loop, at 3 a.m."""


def main() -> None:
    path = Path(__file__).resolve().parent / "entry.txt"
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
