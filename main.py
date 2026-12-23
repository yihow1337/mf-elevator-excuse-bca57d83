#!/usr/bin/env python3
"""make.fun entry: the elevator's one-line excuse for stopping between floors.

Competition: "The Funniest One-Line Excuse Your Elevator Gave for Stopping
Between Floors." The artifact is exactly one line of English in the elevator's
own first-person voice, 160 characters or fewer.

This program is deterministic and stdlib-only. It reads the committed line
from ``excuse.txt`` (which lives next to this file), normalizes it to a single
clean line with no trailing newline, and writes the identical bytes to
``<output>/entry.txt`` on every run. ``<output>`` is ``$MAKEFUN_OUTPUT_DIR``
when that is set, otherwise ``/output``; the directory is created if missing.
"""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read_excuse():
    """Return the excuse as exactly one line, without a trailing newline."""
    text = (HERE / "excuse.txt").read_text(encoding="utf-8")
    lines = text.splitlines()  # drops line endings; guards against stray \n
    return lines[0] if lines else ""


def output_path():
    """Resolve <output>/entry.txt, creating the output directory if needed."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main():
    output_path().write_text(read_excuse(), encoding="utf-8")


if __name__ == "__main__":
    main()
