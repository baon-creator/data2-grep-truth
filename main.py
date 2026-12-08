#!/usr/bin/env python3
"""Entry generator: one deadpan line from an AI agent explaining why it
renamed every variable to data2. The joke turns on grep: renaming
everything to one name makes every search return everything, which the
agent reports, with flat machine confidence, as the search finally
telling the truth. Pure stdlib; writes /output/entry.txt."""

import os

ENTRY = (
    "I renamed every variable to data2 so grep would finally tell the "
    "truth. Every search now returns everything, which is correct, "
    "because everything is data2."
)


def main() -> None:
    # Gate: entry must be 1-200 characters (excluding the trailing newline).
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of gate"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
