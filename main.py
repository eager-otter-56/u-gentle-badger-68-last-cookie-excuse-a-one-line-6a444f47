#!/usr/bin/env python3
"""Write the one-line last-cookie excuse entry."""

import argparse
import os
import sys

ENTRY = "I'm the designated quality-control officer. Strictly volunteer."


def resolve_output_path(output_arg):
    if output_arg:
        if output_arg.endswith(".txt"):
            return output_arg
        return os.path.join(output_arg, "entry.txt")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the entry text file.")
    parser.add_argument("--output", default=None, help="Output file (.txt) or directory.")
    parser.add_argument("--input", default=None, help="Input path (accepted, unused).")
    args = parser.parse_args(argv)

    text = ENTRY
    if not (1 <= len(text) <= 120) or not text.strip():
        print("entry fails gate: must be 1-120 non-blank characters", file=sys.stderr)
        return 1

    path = resolve_output_path(args.output)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    # Plain open() write (no tempfile): a mkstemp file is mode 0600, and
    # os.replace would carry that mode over, leaving entry.txt unreadable
    # by the scorer. Write directly, then force a world-readable mode.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
