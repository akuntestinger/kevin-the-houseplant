#!/usr/bin/env python3
"""Write exactly one late-reply excuse line to entry.txt."""

import os
from pathlib import Path

LINE = "Sorry for the late reply — my neighbor knocked to borrow sugar and I somehow left with her whole divorce timeline and a houseplant named Kevin."


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the one-line rules."""
    if not line.strip():
        raise ValueError("line must not be empty")
    if len(line) > 160:
        raise ValueError(f"line too long: {len(line)} chars (max 160)")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")
    return line


def resolve_output_dir() -> Path:
    """Output dir from MAKEFUN_OUTPUT_DIR, falling back to /output.

    An unset, empty, or whitespace-only value counts as unset, so a
    misconfigured harness env cannot redirect the entry to the cwd.
    """
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    return Path(raw.strip()) if raw.strip() else Path("/output")


def main() -> None:
    line = validate(LINE)
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(line + "\n", encoding="utf-8")
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
