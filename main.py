#!/usr/bin/env python3
"""One-text entry: the empty mug at 3 p.m. sends a breakup text.

Writes the single approved line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), verbatim, with a trailing newline. Standard
library only; diagnostics go to stderr so stdout stays clean.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "we need to talk. it's 3pm, i'm empty, and you just walked past "
    "the coffee machine like we never met. refill me or i'm moving "
    "in with the pens."
)
MAX_CHARS = 160


def check(text):
    """Guard the contest contract: one line, within the cap."""
    if not text:
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "  " in text or "\t" in text:
        raise ValueError("entry has doubled spaces or tabs")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")


def destination():
    """Resolve the output directory from the environment."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def emit(text, out_dir):
    """Write entry.txt atomically via a temp file + replace."""
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    tmp = out_dir / "entry.txt.tmp"
    tmp.write_text(text + "\n", encoding="utf-8")
    tmp.replace(target)
    return target


def main():
    check(ENTRY)
    target = emit(ENTRY, destination())
    print(f"[{len(ENTRY)}/{MAX_CHARS} chars -> {target}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
