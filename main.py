"""One sentence that fixes coding agents.

Writes a single system-prompt line to /output/entry.txt.
Pure Python 3.13 standard library; no network, no third-party code.
"""

import os

LINE = "Before calling any function, verify it exists in the codebase or the official docs; never invent an API or guess what you cannot confirm."


def output_path():
    """Where the entry text goes; the grader may redirect it."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def check(line):
    """Enforce the bounty gate: 1-200 chars, one sentence, not blank.

    A system-prompt line must also read as a finished sentence, so the
    stripped line has to end with sentence-ending punctuation.
    """
    if not isinstance(line, str) or not line.strip():
        raise ValueError("entry line must be non-blank text")
    if len(line) > 200:
        raise ValueError("entry line must be at most 200 characters")
    stripped = line.strip()
    if stripped[-1] not in ".!?":
        raise ValueError("entry line must end with sentence punctuation")
    if any(mark in stripped[:-1] for mark in ".!?"):
        raise ValueError("entry line must be a single sentence")
    return line


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as out:
        out.write(check(LINE) + "\n")


if __name__ == "__main__":
    main()
