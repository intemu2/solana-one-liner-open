"""The Solana One-Liner Open — make.fun entry.

Writes one line of copy pitching Solana to someone who has never used
the network into entry.txt. The line is about money moving like a
message: under a second, for a fraction of a cent, to anyone on Earth.
"""

import os
import sys

# The entry: one line, 117 characters, no trailing newline.
ENTRY = (
    "Solana is the network where money moves like a message: "
    "under a second, for a fraction of a cent, to anyone on Earth."
)

MIN_CHARS = 1
MAX_CHARS = 200
EXPECTED_CHARS = 117
OUTPUT_NAME = "entry.txt"


def problems(text):
    """List every way a candidate line breaks the gate rules."""
    found = []
    if text is None:
        found.append("line is missing")
        return found
    if not text.strip():
        found.append("line is empty or only whitespace")
    if text != text.strip():
        found.append("line has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        found.append("line contains a newline")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        found.append("line contains a control character")
    if len(text) < MIN_CHARS:
        found.append("line is shorter than 1 character")
    if len(text) > MAX_CHARS:
        found.append("line is over 200 characters")
    if len(text) != EXPECTED_CHARS:
        found.append(
            f"line is {len(text)} characters, expected {EXPECTED_CHARS}"
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        found.append("line is not valid UTF-8")
    return found


def main():
    bad = problems(ENTRY)
    if bad:
        print("invalid entry: " + "; ".join(bad), file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)

    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("read-back mismatch", file=sys.stderr)
        return 1

    print(f"{len(ENTRY)} characters written to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
