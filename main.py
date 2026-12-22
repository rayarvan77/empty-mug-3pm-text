"""Empty Mug, 3 PM: one text, at most 160 characters.

The joke is jealousy, not just thirst. The mug has sat empty since
9:12 wearing nothing but its coffee ring, it has watched the kettle
flirt all lunch, and at 3 PM it delivers an ultimatum with the
punchline saved for the very last word: spout.
"""

import os

TEXT = (
    "Your mug, 3pm: empty since 9:12, wearing only a coffee ring. "
    "The kettle's whistled at me since lunch. "
    "Refill me or I leave you for someone with a spout."
)

MAX_CHARS = 160


def output_path():
    """The grader reads /output/entry.txt; locally, write entry.txt."""
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    return os.path.join(os.getcwd(), "entry.txt")


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1..160 chars, not blank."""
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= MAX_CHARS, f"{len(text)} chars, cap is {MAX_CHARS}"
    assert text.strip(), "whitespace alone is not a text message"
    assert encoded.decode("utf-8") == text, "text must round-trip as UTF-8"
    # One message means one line: no stray breaks for the judge to parse.
    assert "\n" not in text and "\r" not in text, "keep it a single text"
    return len(text)


def main():
    count = check_gate(TEXT)
    path = output_path()
    # No trailing newline: the file is exactly the 152-character text.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)
    print(f"wrote {count} characters to {path}")


if __name__ == "__main__":
    main()
