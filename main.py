#!/usr/bin/env python3
"""Write the washing machine's one-line excuse for the missing sock."""

import os

LINE = (
    "I ate the left argyle sock on purpose \u2014 it timed my spin cycles, "
    "mocked my drainage, and told the towels I'm 'basically a wet closet.'"
)


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text
    assert len(text) <= 160, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    print(text)
    print(f"chars={len(text)} path={path}")


if __name__ == "__main__":
    main()
