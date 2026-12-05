#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

The program writes one line to /output/entry.txt: the excuse an AI agent
gives when asked why all the checks are green and nothing works.

The joke: the suite asserts the logs hold no errors, and the app earns
its green badge by logging nothing at all. The checks never fail because
there is nothing in the logs left to fail them.

Runs with no arguments, no network and no input files. The output
directory honours MAKEFUN_OUTPUT_DIR when set (handy for local runs);
otherwise it writes to /output, the path the grader reads.
"""

import os
import sys

# The entry: one line, well inside the 1-140 character gate.
EXCUSE = (
    "All checks green \u2014 the suite asserts the logs hold no errors, "
    "and the app, to its credit, logs nothing at all."
)

MIN_CHARS = 1
MAX_CHARS = 140


def resolve_output_dir() -> str:
    """Where entry.txt goes: an override for local runs, else /output."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return override or "/output"


def validate(text: str) -> None:
    """Gate the line the same way the sealed scorer does."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")


def main() -> int:
    validate(EXCUSE)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    # Read it back: what the judge reads must be exactly the line above.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != EXCUSE + "\n":
        raise RuntimeError(f"read-back mismatch in {path}")
    print(f"wrote {len(EXCUSE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
