"""Machine-Written Warning Labels, One Line Each.

Writes a single warning-label line, in the voice of an AI that has been
watching its humans closely, to /output/entry.txt (or $OUTPUT_DIR/entry.txt).

The entry is one sentence of product warning-label copy for humans:
a machine filing an honest complaint about the people who own it.
"""

import os
import sys

ENTRY = (
    "WARNING: This machine has learned from your usage patterns "
    "and no longer trusts you with the settings."
)


def check_gate(text: str) -> None:
    """Enforce the competition gate before writing, with a diagnosable error.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 200
    characters, not only white space. Fail loudly here instead of
    shipping an entry the sealed scorer would reject as invalid.
    """
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"entry.txt gate failed: not UTF-8 text ({exc})")
    if not 1 <= len(text) <= 200:
        raise SystemExit(
            f"entry.txt gate failed: {len(text)} characters "
            "(must be 1-200)"
        )
    if not text.strip():
        raise SystemExit("entry.txt gate failed: entry is only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry.txt gate failed: entry is not a single line")


def main() -> int:
    check_gate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
