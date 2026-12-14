"""Name a Tiny Holiday for Today — make.fun entry.

Writes one tiny invented holiday (a name plus a one-line way to
celebrate it, at most 140 characters) to /output/entry.txt.
Deterministic, no network.
"""

import os

ENTRY = (
    "Left Pocket Day: hide a sweet or a kind note in your left pocket "
    "for future-you to find later today. Past-you sends love."
)


def validate(text: str) -> str:
    """Return ``text`` unchanged if it is a valid single-line entry.

    A valid entry is a non-empty string of 1-140 characters on one
    line, with no leading/trailing whitespace, naming the holiday
    before a colon and describing how to celebrate it after it.
    """
    assert isinstance(text, str), "entry must be text"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip(), "entry must not have surrounding whitespace"
    name, sep, celebration = text.partition(":")
    assert sep and name.strip() and celebration.strip(), (
        "entry must be '<holiday name>: <how to celebrate it>'"
    )
    return text


def main() -> None:
    """Validate the entry, then write it verbatim to /output/entry.txt.

    Validation runs before any file is touched, so an invalid entry
    fails loudly instead of leaving a bad file behind. The text is
    written exactly as validated: one line, no trailing newline added.
    """
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
