#!/usr/bin/env python3
"""Entry generator: Screenshots Were Never Dinner."""

import os

ENTRY = "Before I flatline: charger's in the couch, your 6 a.m. alarm is cancelled, and those 9,000 screenshots were never going to become dinner."


def validate(text):
    """Competition gate: single line, 1-159 chars, non-blank, UTF-8 safe."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(text) <= 159):
        raise ValueError(f"entry must be 1-159 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be UTF-8 encodable") from exc
    return text


def main():
    line = validate(ENTRY)
    payload = line + "\n"
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)


if __name__ == "__main__":
    main()
