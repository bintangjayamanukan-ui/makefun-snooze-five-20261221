#!/usr/bin/env python3
"""Write one sleepy one-line excuse for hitting snooze.

The entry is a single English sentence, written as UTF-8 text to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt for local tests).
"""

import os
from pathlib import Path

LINE = (
    "Please, five more minutes, alarm \u2014 my blanket has taken me "
    "hostage, and honestly the negotiations are going beautifully."
)


def validate(line: str) -> str:
    """Return the line unchanged, or raise ValueError if it breaks a rule."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in line):
        raise ValueError("entry must be one line with no control characters")
    if "  " in line:
        raise ValueError("entry must not contain doubled spaces")
    if line[-1] not in ".!?":
        raise ValueError("entry must end as a complete sentence")
    # The gate counts characters, so measure the str, not its UTF-8 bytes.
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    line.encode("utf-8")  # raises UnicodeEncodeError on lone surrogates
    return line


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(override) if override else Path("/output")
    return directory / "entry.txt"


def main() -> None:
    line = validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")

    # Read it back exactly as a scorer would, and check nothing drifted.
    written = path.read_text(encoding="utf-8")
    if written != line:
        raise RuntimeError("entry.txt does not match the intended line")
    validate(written)
    print(f"wrote {len(written)} characters to {path}")


if __name__ == "__main__":
    main()
