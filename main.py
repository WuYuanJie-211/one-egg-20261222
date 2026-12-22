import os

TEXT = (
    "Fry one egg directly in a spoonful of chili crisp instead of plain "
    "oil—the crispy garlic bits fuse into the lacy edges and turn a plain "
    "yolk into pure heat."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
