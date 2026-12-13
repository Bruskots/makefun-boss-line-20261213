#!/usr/bin/env python3
"""Write the one unsent line to /output/entry.txt.

The moment: a boss who cancels the weekly 1:1 again and again, then
writes "needs to communicate more" in the performance review. The line
names the exact count, the exact review phrase, and lands on the
calendar punchline -- specific, relatable, and honest enough that it
could only be said with no consequences.
"""

import os

LINE = (
    "You cancelled our 1:1 six Fridays straight, then wrote "
    "'needs to communicate more' in my review \u2014 sir, I've spent "
    "more time with your calendar than with you."
)


def check(line: str) -> str:
    """Enforce the gate locally: UTF-8 text, 1-200 chars, not blank."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, gate is 1-200")
    if not line.strip():
        raise ValueError("line must not be only white space")
    line.encode("utf-8")  # raises if not encodable
    return line


def main() -> None:
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"wrote {len(line)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
