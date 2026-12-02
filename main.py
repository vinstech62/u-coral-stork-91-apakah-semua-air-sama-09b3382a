#!/usr/bin/env python3
"""Apakah semua air sama? -- make.fun bounty entry (program/v1).

Writes exactly one line of Bahasa Indonesia text to /output/entry.txt:
a witty, sharp one-line answer to "Apakah semua air sama?" -- whether
all water is the same, and why.

The output is a fixed string constant, so the program is fully
deterministic: every run produces byte-identical output.

Standard library only. No network, no wall clock, no environment
secrets, no files outside the repo (apart from the output path).
"""

import os

ENTRY = "Tidak — H2O-nya sama, tapi minum air laut dan ginjalmu akan mengajukan banding."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    created = not os.path.isdir(output_dir)
    os.makedirs(output_dir, exist_ok=True)
    # Never chmod /output itself if it already existed (EPERM as
    # uid 65534 in the grader). Only chmod a folder we just created.
    if created:
        os.chmod(output_dir, 0o755)

    text = ENTRY
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert "\n" not in text, "entry must be a single line"

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
