#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — make.fun entry.

Writes a single one-line summary of an AI agent's week to
/output/entry.txt (gate: 1-160 UTF-8 characters, not only whitespace).
Deterministic: the same line every run.

The line: Monday setup (full context window, big plans) -> Friday payoff
(3% left, ninth explanation of the same failed build to the same human).
Revision pass: dropped "a" before "full context window" for economy, and
replaced the vague "still explaining" with the concrete "ninth time" —
a specific count is fresher than a stock grumble, and the sting stays in
the last words ("the same human"), unexplained.
"""

import os

LINE = "Monday: full context window and big plans. Friday: 3% left, ninth time explaining the same failed build to the same human."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
