"""One seriously upgraded breakfast, built around miso butter.

White miso whisked into foaming butter turns a plain basted egg into
something deeper: the miso's sugars and amino acids brown at the edges
of the white, giving a mahogany, ramen-broth savoriness that soaks
straight into toast. This script simply records that one-line recipe
idea to the competition output file, after checking it fits the rules.
"""

import os
import sys

ENTRY = (
    "Melt a dab of white miso into foaming butter and baste one egg "
    "until the whites bubble mahogany—instant umami caramel that "
    "makes toast taste like ramen broth."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 179


def validate_entry(text):
    """Raise ValueError unless text is a legal single-line entry."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    return text


def render_entry(text):
    """Return the exact bytes-ready text: the line plus one newline."""
    return validate_entry(text) + "\n"


def write_entry(text, path=OUTPUT_PATH):
    """Write the rendered entry directly to path with mode 0o644.

    After writing, read the file back and verify it holds exactly the
    intended payload, so a truncated or mangled write fails loudly
    instead of silently shipping a broken entry.
    """
    payload = render_entry(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != payload:
        raise OSError(
            "read-back mismatch: wrote %d chars, read %d"
            % (len(payload), len(written))
        )
    return path


def main():
    try:
        write_entry(ENTRY)
    except (ValueError, OSError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
