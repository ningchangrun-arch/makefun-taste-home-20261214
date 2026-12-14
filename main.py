#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — Grandma's chicken soup.

Writes one home-recipe line to /output/entry.txt; the trick is
what she refused to do to it, in the pot she refused to replace.
"""
from pathlib import Path
LINE = (
    "Grandma's chicken soup: simmer it in her dented pot "
    "with a parsnip and half a lemon peel till the kitchen "
    "steams, skim nothing—home is the golden fat she called "
    "medicine."
)

MIN_CHARS, MAX_CHARS = 1, 200
PRIMARY_PATH, FALLBACK_PATH = Path("/output/entry.txt"), Path("./entry.txt")


def validate(line: str) -> str:
    """Return the cleaned line, or raise if it breaks the gate."""
    cleaned = line.strip()
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be exactly one line")
    if not MIN_CHARS <= len(cleaned) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(cleaned)}"
        )
    cleaned.encode("utf-8")  # gate requires valid UTF-8
    return cleaned

def write_entry(line: str) -> Path:
    """Write to /output/entry.txt, falling back to ./entry.txt."""
    for target in (PRIMARY_PATH, FALLBACK_PATH):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry to any known location")


def main() -> None:
    line = validate(LINE)
    written_to = write_entry(line)
    # Read it back so a silent partial write cannot pass unnoticed.
    if written_to.read_text(encoding="utf-8").strip() != line:
        raise OSError(f"read-back mismatch for {written_to}")
    print(line)
    print(f"({len(line)} characters, written to {written_to})")


if __name__ == "__main__":
    main()
