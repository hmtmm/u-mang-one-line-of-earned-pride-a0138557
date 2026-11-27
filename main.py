#!/usr/bin/env python3
"""One Line of Earned Pride — make.fun bounty u-mang-one-line-of-earned-pride-a0138557.

Writes a single line of text (1-240 characters) to /output/entry.txt:
a quiet, earned moment of pride for someone in a scene.

Deterministic, standard library only, no network, no paid dependencies.
The output directory defaults to /output and can be overridden with
MAKEFUN_OUTPUT_DIR (useful for local runs).
"""

import os

ENTRY = (
    "On the third night, at 2 a.m., Mara watched the last red test turn "
    "green, closed her laptop, and sat a moment in the quiet "
    "\u2014 she had earned this."
)

MAX_LENGTH = 240


def validate(entry: str) -> str:
    """Check the entry against the bounty gate; return it unchanged."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters, over the {MAX_LENGTH} limit"
        )
    return entry


def main() -> None:
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(f"Wrote {len(entry)} characters to {path}")


if __name__ == "__main__":
    main()
