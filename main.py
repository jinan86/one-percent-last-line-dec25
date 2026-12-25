"""One Percent, One Last Line.

A smartphone at 1% battery spends its final breath on the three things
its owner actually needs to hear: where the charger is, what happened
to the morning alarm, and the truth about those recipe screenshots.
"""

import os

LINE = (
    "Before I flatline: charger's in the couch, your 6 a.m. alarm is "
    "cancelled, and those 9,000 screenshots were never going to become dinner."
)


def validate(line: str) -> None:
    """Enforce the competition gate: one line, 1-159 chars, real content."""
    if not 1 <= len(line) <= 159:
        raise ValueError(f"line must be 1-159 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be whitespace only")
    line.encode("utf-8")  # raises if not UTF-8 encodable


def main() -> None:
    validate(LINE)
    payload = LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)


if __name__ == "__main__":
    main()
