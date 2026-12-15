#!/usr/bin/env python3
"""Write a one-line excuse for missing a 9 AM call to entry.txt."""

import os
from pathlib import Path

# Tightened after a first run: drops the redundant "9 AM call" (the
# recipient knows which call), sharpens the punch to "we'd never met",
# and ends by inviting a recap, as a sendable message would.
ENTRY = (
    "Sorry I missed it — my authenticator updated at 8:59 and decided "
    "we'd never met; I'm in now, what did I miss?"
)

assert 1 <= len(ENTRY) <= 120
assert "\n" not in ENTRY


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
