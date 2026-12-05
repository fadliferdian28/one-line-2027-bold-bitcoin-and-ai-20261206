"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in
2027 to entry.txt inside the output directory.
"""

import os

ENTRY = "By the end of 2027, an AI agent holds more Bitcoin than MicroStrategy — and it bought the December 2026 dip everyone else fled."


def resolve_output_dir():
    """Return the output directory, creating it only if missing.

    Never removes or clears the directory itself; the grader owns it.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return out_dir


def validate_entry(line):
    """The gate takes 1 to 180 characters of non-blank UTF-8 text."""
    text = line.strip()
    if not text or len(line) > 180:
        raise ValueError("entry must be 1-180 characters, got %d" % len(line))
    return text


def main():
    line = validate_entry(ENTRY)
    out_dir = resolve_output_dir()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
