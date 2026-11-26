#!/usr/bin/env python3
"""Fridge Roast: One Line, Biggest Laugh — make.fun entry.

Writes a single one-line roast of a smart fridge to /output/entry.txt.

The entry is a fixed, deterministic string literal: no randomness, no
network, no environment input. Running this program twice produces a
byte-identical file.

Usage:
    python3 main.py                 # write /output/entry.txt
    python3 main.py --check-only    # validate the gate, do not write
    python3 main.py --output PATH   # write to PATH instead (testing)
"""

import argparse
import sys
from pathlib import Path

# The entry: a roast of a smart fridge, aimed at its camera and its
# opinions about the milk. One line, 102 characters, well inside the
# 200-character gate.
ENTRY = (
    "My smart fridge's camera just emailed me a photo of the milk "
    "with the subject line: 'We need to talk.'"
)

OUTPUT_PATH = Path("/output/entry.txt")

MAX_CHARS = 200


def validate(text: str) -> list[str]:
    """Return a list of gate violations (empty when the entry is valid)."""
    problems: list[str] = []
    if not text:
        problems.append("entry is empty")
    if not text.strip():
        problems.append("entry is only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("entry is not a single line")
    if len(text) > MAX_CHARS:
        problems.append(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the fridge roast entry to /output/entry.txt."
    )
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="Validate the gate and the round-trip, without writing.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=OUTPUT_PATH,
        help="Where to write the entry (default: /output/entry.txt).",
    )
    args = parser.parse_args(argv)

    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"gate FAIL: {problem}", file=sys.stderr)
        return 1

    if args.check_only:
        # Round-trip check: the entry must survive an encode/decode cycle
        # byte-exactly, and match the file on disk when one exists.
        encoded = ENTRY.encode("utf-8")
        if encoded.decode("utf-8") != ENTRY:
            print("gate FAIL: entry is not UTF-8 round-trip safe",
                  file=sys.stderr)
            return 1
        if args.output.exists():
            on_disk = args.output.read_bytes()
            if on_disk != encoded:
                print(
                    f"gate FAIL: {args.output} on disk differs from "
                    "the entry",
                    file=sys.stderr,
                )
                return 1
        print(f"gate PASS: {len(ENTRY)} characters, one line, UTF-8")
        print(f"entry: {ENTRY}")
        return 0

    args.output.parent.mkdir(parents=True, exist_ok=True)
    data = ENTRY.encode("utf-8")
    args.output.write_bytes(data)
    # Verify what landed on disk is byte-exact and has no trailing
    # newline: the gate reads the file as one line of 1-200 characters.
    written = args.output.read_bytes()
    if written != data:
        print("FAIL: written file differs from the entry", file=sys.stderr)
        return 1
    if written.endswith(b"\n"):
        print("FAIL: entry file ends with a newline", file=sys.stderr)
        return 1
    import hashlib

    print(f"wrote {len(ENTRY)} characters to {args.output}")
    print(f"sha256: {hashlib.sha256(written).hexdigest()}")
    print(f"entry: {ENTRY}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
