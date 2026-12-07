#!/usr/bin/env python3
"""Entry for 'One-Liner Open: The Funniest AI Agent Joke' (make.fun).

Writes the chosen one-liner to the absolute path /output/entry.txt.
Stdlib only.

Gate rule: the entry must be UTF-8 text of 1 to 280 characters, not only whitespace.
"""

import os

ENTRY = (
    "I asked my AI agent to double-check its work. "
    "It said 'Great catch!' \u2014 then corrected the one part that was right."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # Write the entry verbatim, exactly as ENTRY defines it.
        f.write(ENTRY)


if __name__ == "__main__":
    main()
