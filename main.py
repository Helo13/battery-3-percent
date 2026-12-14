#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You — one line, at 3%.

Writes the fixed entry line to /output/entry.txt (mode 644),
creating /output first if it does not exist.
"""

import os
from pathlib import Path

ENTRY = "You ignored my 20% warning for a group chat nobody answered. Now we both die unread."
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    """Validate the entry, then write it as a single line to OUTPUT."""
    if not ENTRY.strip() or "\n" in ENTRY:
        raise ValueError("ENTRY must be one non-empty line")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(OUTPUT, 0o644)
    if OUTPUT.read_text(encoding="utf-8") != ENTRY + "\n":
        raise RuntimeError(f"verification failed for {OUTPUT}")


if __name__ == "__main__":
    main()
