#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes one honest line to the output path given as argv[1],
or to /output/entry.txt when no argument is supplied.
"""

import os
import sys

LINE = (
    "Yesterday I paid rent early, refilled a $14 prescription and renewed "
    "my bus pass like a rich man; today I'm a receipt with pockets, and "
    "my richest asset expires tomorrow."
)


def validate(line):
    """Guard the locked line against format drift."""
    if not line or not line.strip():
        raise ValueError("line must be non-empty and not whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("line must not contain newline characters")
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be between 1 and 200 characters")
    if not line.endswith("."):
        raise ValueError("line must end with '.'")
    return line


def main(argv):
    output_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    line = validate(LINE)
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    expected = line.encode("utf-8")
    with open(output_path, "wb") as handle:
        handle.write(expected)

    # Read-back verification: the bytes on disk must match exactly,
    # with no trailing newline added by the write path.
    with open(output_path, "rb") as handle:
        actual = handle.read()
    if actual != expected:
        raise IOError(
            "read-back verification failed: wrote %d bytes, read %d bytes"
            % (len(expected), len(actual))
        )
    if actual.endswith(b"\n") or actual.endswith(b"\r"):
        raise IOError("output must not end with a trailing newline")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
