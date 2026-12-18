#!/usr/bin/env python3
"""Last Cookie Excuse: A One-Line Comedy Bout entry."""

import argparse
import os
import tempfile
from pathlib import Path

ENTRY = "I'm the designated quality-control officer. Strictly volunteer."


def output_path(cli_output):
    if cli_output:
        return Path(cli_output)
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default=None)
    parser.add_argument("--input", default=None)
    args = parser.parse_args()
    # Gate guard: the sealed scorer requires UTF-8 text of 1-120
    # characters, not only white space.
    if not (1 <= len(ENTRY) <= 120) or not ENTRY.strip():
        raise SystemExit("entry fails gate: must be 1-120 non-blank characters")
    data = ENTRY.encode("utf-8")
    data.decode("utf-8")  # round-trip check before writing
    path = output_path(args.output)
    path.parent.mkdir(parents=True, exist_ok=True)
    # Atomic write: temp file in the same directory, then replace,
    # so a reader never sees a partial entry.
    fd, tmp_name = tempfile.mkstemp(dir=str(path.parent), prefix=".entry-")
    try:
        with os.fdopen(fd, "wb") as tmp:
            tmp.write(data)
        os.replace(tmp_name, path)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
