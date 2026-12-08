#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start."""

from pathlib import Path


LINE = "You don't start from nothing: keep one beloved mug, make tea, and let today begin there."


def main() -> None:
    # A fresh start deserves one clear breath, not a paragraph crowding the doorway.
    if not 1 <= len(LINE) <= 120 or "\n" in LINE:
        raise ValueError("That first morning needs exactly one short, steady line.")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
