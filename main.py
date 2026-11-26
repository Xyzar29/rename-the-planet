#!/usr/bin/env python3
"""Rename the Planet: write the one-line rename to the output file.

The entry is a single fixed line: a funny new name for Earth plus the
why, in the same breath. The program is deterministic: every run writes
the exact same bytes, with no trailing newline, so the file holds
exactly the one line the judge reads.
"""

import os
from pathlib import Path

ENTRY = (
    "Rename Earth 'Puddle with Tenants': 71% water, eight billion "
    "tenants, and we still fight over the dry bits."
)


def main() -> None:
    # The gate allows 1 to 200 characters; refuse to write anything
    # that would fail it instead of silently shipping an invalid entry.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise SystemExit("entry line must be 1-200 non-blank characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
