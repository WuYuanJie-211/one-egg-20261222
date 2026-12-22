#!/usr/bin/env python3
"""Write the one-egg breakfast entry to /output/entry.txt."""

import os

ENTRY = (
    "Fry one egg directly in a spoonful of chili crisp instead of plain "
    "oil—the crispy garlic bits fuse into the lacy edges and turn a "
    "plain yolk into pure heat."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-199 gate")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Guarantee mode 0644 regardless of the caller's umask or a
    # pre-existing file with different permissions.
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
