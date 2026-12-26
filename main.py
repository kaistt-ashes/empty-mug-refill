#!/usr/bin/env python3
"""Write a 3 PM text from an empty coffee mug to its owner to /output/entry.txt."""

from pathlib import Path

LINE = (
    "hey. u up? it's 3pm and your 'WORLD'S BEST BOSS' mug is empty "
    "since standup, just a ring stain now. refill me or HR hears "
    "you ghost your staff."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
