"""Entry for make.fun bounty "The 5 A.M. Alarm Clock Text-Off".

Mechanism: the alarm clock is the only witness to the owner's night. It saw
the exact minutes (1:10, 2:45, 4:12) the owner squinted at its face doing
sleep math, reads those peeks as eager courtship, and counts the 5 A.M. ring
it was booked for as the fourth meeting. The reveal sits in the last two
words, "fourth date."
"""

import os
import sys
import unicodedata

LINE = (
    "5 A.M., your alarm clock here: you peeked at 1:10, 2:45 and 4:12, "
    "so this is our fourth date."
)

MIN_CHARS = 1
MAX_CHARS = 140
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line):
    """Raise ValueError unless line passes the bounty gate."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if any(unicodedata.category(ch).startswith("C") for ch in line):
        raise ValueError("entry must be a single line with no control characters")
    if unicodedata.normalize("NFC", line) != line:
        raise ValueError("entry must be NFC-normalized so its bytes are stable")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(line)}")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not line.endswith("."):
        raise ValueError("entry must end with a period")
    return line


def write_entry(path, line=LINE):
    """Write the validated line as exact UTF-8 bytes, no trailing newline."""
    validate(line)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(line.encode("utf-8"))
    return path


def main():
    path = os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT
    write_entry(path)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
