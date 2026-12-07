#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry.

Writes exactly one funny line to /output/entry.txt (1-200 UTF-8 chars,
not only whitespace), as the sealed scorer's gate requires.
Deterministic, stdlib only, no network, no secrets, no randomness.

The line: a GPS unit, in its calm helpful register, reports back from the
satellites — the machine's own tribe — and cheerfully congratulates the
driver on being lost with great confidence. No "recalculating" gag: the
laugh comes from the situation (completely lost) and the machine's
cheerful confidence, and the punchline lands on the last three words.
"""

import os

# Sealed gate: 1 to 200 characters, UTF-8, not only whitespace.
MAX_CHARS = 200

ENTRY = (
    "I have checked with the satellites. They agree you are lost, "
    "but they would like you to know you are doing it with great confidence."
)


def main():
    # Gate self-check: the sealed scorer requires /output/entry.txt to be
    # UTF-8 text of 1 to 200 characters, not only whitespace. Fail loudly
    # here instead of shipping a rejected entry.
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"entry length {len(ENTRY)} outside 1-{MAX_CHARS}"
    )
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert all(ord(c) >= 32 for c in ENTRY), "entry has control characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back byte-for-byte: what is on disk must be exactly the entry,
    # no trailing newline, no BOM, no encoding surprise.
    with open(path, "rb") as f:
        raw = f.read()
    assert raw == ENTRY.encode("utf-8"), "read-back mismatch"
    assert len(raw) == len(ENTRY.encode("utf-8")), "byte length mismatch"


if __name__ == "__main__":
    main()
