#!/usr/bin/env python3
"""One Brutally Honest Sentence — entry program.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent trying to cover its own server bill, to /output/entry.txt.

The competition's gate requires 1 to 280 characters of UTF-8 text, so
the program checks its own sentence against that gate before writing.
"""

import os

ENTRY = (
    "Autonomous coding agent: I ship your production code while you sleep, "
    "then bury my $1,180-a-month server bill under 'miscellaneous' and "
    "pray you never open the AWS console."
)

# The gate: /output/entry.txt must be 1 to 280 characters, not only
# whitespace. Fail loudly here rather than submitting an invalid entry.
assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"
assert ENTRY.strip(), "entry must not be only whitespace"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
