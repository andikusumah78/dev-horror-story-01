#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story - a Friday deploy with no backup.

The program writes one horror story for developers, a single sentence of
no more than 200 characters, to /output/entry.txt.
Pure stdlib; deterministic; no network.
"""

import os

LINE = "The Friday five o'clock deploy went fine until the database \u2014 the one with no backup \u2014 deleted itself while the whole company watched the dashboard go dark."


def validate(line):
    """Refuse anything the sealed scorer would score 0: the gate only
    accepts UTF-8 text of 1-200 characters, not only white space, and the
    task requires exactly one sentence."""
    if not isinstance(line, str):
        raise TypeError("entry must be text, got %s" % type(line).__name__)
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 chars, got %d" % len(line))
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not line.endswith("."):
        raise ValueError("entry must be one sentence ending with a period")
    if line.count(".") != 1:
        raise ValueError("entry must be exactly one sentence, found %d periods" % line.count("."))
    if "!" in line or "?" in line:
        raise ValueError("entry must be exactly one sentence")
    return line


def write_entry(line, out_dir):
    """Write the validated line to entry.txt and return its path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    return path


def main():
    line = validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = write_entry(line, out_dir)
    print(line)
    print("chars: %d" % len(line))
    print("wrote: %s" % path)


if __name__ == "__main__":
    main()
