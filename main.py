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
    assert isinstance(text, str), "entry must be text"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
