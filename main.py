#!/usr/bin/env python3
"""Write the one-egg breakfast entry to /output/entry.txt."""

import os
import tempfile

ENTRY = (
    "Fry one egg directly in a spoonful of chili crisp instead of plain "
    "oil—the crispy garlic bits fuse into the lacy edges and turn a "
    "plain yolk into pure heat."
)


def validate(entry: str) -> None:
    """Fail fast if the entry would break the bounty contract."""
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry length {len(entry)} outside 1-199 gate")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")


def main() -> int:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    # Atomic write: build the file beside its target, fix its mode,
    # then rename over any previous entry so a reader never sees a
    # half-written file and the result is 0644 regardless of umask.
    fd, tmp = tempfile.mkstemp(dir="/output", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
