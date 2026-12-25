#!/usr/bin/env python3
"""Write the 2026 one-line life review entry to /output/entry.txt.

Competition: Funniest One-Line Review of Your Own Life in 2026
(slug u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd).

The entry is one critic-style sentence using a single conceit (a star
rating). The concrete 2026 detail comes first; the turn lands in the back
half. The program uses only the standard library and is deterministic.
"""

import os

# The entry text: one funny sentence, English, no title, quotes, or links.
ENTRY_TEXT = (
    "My 2026, reviewed: five stars to the $14.99 gym membership for never "
    "missing a month, one star to me for opening the cancel page and closing "
    "the tab."
)

OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, OUTPUT_FILENAME)

MIN_CHARS = 1
MAX_CHARS = 200


def has_one_sentence(text: str) -> bool:
    """Return True when text is one sentence ending in a period.

    A plain count of periods would miscount prices such as "$14.99", so
    this checks for sentence-ending punctuation followed by a space and for
    internal question or exclamation marks instead.
    """
    if not text.endswith("."):
        return False
    body = text[:-1]
    if not body.strip():
        return False
    if any(mark in body for mark in ("?", "!")):
        return False
    return ". " not in body


def check_contract(text: str) -> None:
    """Assert the gate's caps and the one-line, one-sentence format."""
    assert isinstance(text, str), "entry must be text"
    assert text == text.strip(), "entry must not have leading or trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
    )
    assert text.strip(), "entry must not be only whitespace"
    assert has_one_sentence(text), "entry must be one sentence ending in a period"
    assert not text.startswith(('"', "'")), "entry must not start with a quote"
    text.encode("utf-8")  # raises UnicodeEncodeError if not UTF-8 encodable


def write_entry(text: str) -> None:
    """Validate, create /output if needed, and write UTF-8 with no newline."""
    check_contract(text)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    assert written == text.encode("utf-8"), "written bytes must match the entry text"


def main() -> None:
    write_entry(ENTRY_TEXT)


if __name__ == "__main__":
    main()
