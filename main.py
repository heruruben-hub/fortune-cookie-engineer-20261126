#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers -- make.fun entry.

Writes one original fortune cookie message for a software engineer
(at most 120 characters) to /output/entry.txt.

Gate: the text must be UTF-8, 1-120 characters, not only white space,
and a single line.
"""

FORTUNE = (
    "You will fix the bug by deleting the code that caused it. "
    "The code will be yours."
)

MAX_CHARS = 120


def _validate(line: str) -> str:
    """Check one fortune line against the competition gate and return it."""
    text = line.strip()
    if not text:
        raise SystemExit("fortune line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("fortune line must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"fortune line is {len(text)} chars, over the {MAX_CHARS} limit"
        )
    return text


def main() -> None:
    line = _validate(FORTUNE)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
