"""Write the one-line umbrella excuse to /output/entry.txt."""

import os

TEXT = (
    "I didn't vanish in the rain; I retired at the bus stop after you "
    "opened me indoors, blamed me for the luck, then used my ribs to "
    "fish keys from a drain."
)
MAX_CHARS = 280


def main() -> None:
    assert "\n" not in TEXT
    assert TEXT == TEXT.strip() and TEXT.isascii()
    assert 1 <= len(TEXT) <= MAX_CHARS
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
