#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line performance review of its caretaker
to /output/entry.txt. One line, at most 199 characters, in the plant's
own voice: honest about the watering, the light, and the neglect.
"""

import os

REVIEW = (
    "Two stars. They water me like a rumor, move me away from the window "
    "for the aesthetic, and apologize to my brown leaves every Sunday, "
    "as if sorry were rain."
)


def main() -> None:
    text = REVIEW.strip()
    # Gate: UTF-8 text of 1-199 characters, not only whitespace, one line.
    assert 1 <= len(text) <= 199, f"entry must be 1-199 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
