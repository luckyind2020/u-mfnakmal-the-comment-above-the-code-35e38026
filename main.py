#!/usr/bin/env python3
"""Entry for make.fun "The Comment Above the Code" (program/v1).

Reads the single comment line from entry.txt next to this file,
validates it against the bounty gate (1-200 characters, not blank,
a single line), prints it to stdout, and also writes it to
/output/entry.txt when that directory exists (the grader's
artifact path).
"""

from pathlib import Path

MAX_CHARS = 200


def load_line() -> str:
    """Read the entry line from entry.txt beside this file."""
    path = Path(__file__).with_name("entry.txt")
    text = path.read_text(encoding="utf-8")
    return text.strip()


def validate(line: str) -> str:
    """Enforce the bounty gate: 1-200 chars, not blank, one line."""
    if not line.strip():
        raise SystemExit("entry.txt is empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} chars, over the 200 limit")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    bad = [ch for ch in line if ord(ch) < 0x20 and ch != "\t"]
    if bad:
        raise SystemExit(f"entry holds control characters: {bad!r}")
    return line


def write_artifact(line: str) -> None:
    """Best-effort write of the line to the grader's artifact path.

    The harness also captures stdout, so a missing or read-only
    /output directory is not fatal: stdout still carries the entry.
    """
    try:
        out = Path("/output/entry.txt")
        if out.parent.is_dir():
            out.write_text(line + "\n", encoding="utf-8")
    except OSError:
        pass


def main() -> None:
    line = validate(load_line())
    print(line)
    write_artifact(line)


if __name__ == "__main__":
    main()
