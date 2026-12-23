#!/usr/bin/env python3
"""Write one funny confession about a New Year's resolution already broken."""

from pathlib import Path


LINE = (
    "I resolved to stop overthinking in 2027; I broke it by making a "
    "spreadsheet to decide if I was overthinking, with a tab for doubts."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert LINE.strip()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
