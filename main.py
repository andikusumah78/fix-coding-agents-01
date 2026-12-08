"""One sentence that fixes coding agents.

Writes a single system-prompt line to /output/entry.txt.
Pure Python 3.13 standard library; no network, no third-party code.
"""

import os

LINE = "Before calling any function, verify it exists in the codebase or the official docs; never invent an API or guess what you cannot confirm."


def output_path():
    """Where the entry text goes; the grader may redirect it."""
    return os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def check(line):
    """Enforce the bounty gate: 1-200 chars, one sentence, not blank."""
    if not isinstance(line, str) or not line.strip():
        raise ValueError("entry line must be non-blank text")
    if len(line) > 200:
        raise ValueError("entry line must be at most 200 characters")
    if any(mark in line.rstrip()[:-1] for mark in ".!?"):
        raise ValueError("entry line must be a single sentence")
    return line


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as out:
        out.write(check(LINE) + "\n")


if __name__ == "__main__":
    main()
