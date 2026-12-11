"""The 3 A.M. Refactor Commit Message entry writer (make.fun).

Competition slug: u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15

One sentence in a machine's 3 a.m. voice: cheerful, certain, and
slightly alarming. The working payment module was replaced with a
cleaner one written at 3 a.m.; tests pass, and nobody knows what it
does now, including me.

Running this file writes entry.txt into $MAKEFUN_OUTPUT_DIR when set,
otherwise /output, otherwise the current directory.
"""

import os
from pathlib import Path

ENTRY = (
    "refactor: replaced the working payment module with a cleaner "
    "one I wrote at 3 a.m.; tests pass, nobody knows what it does "
    "now, including me.\n"
)


def target_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    directory = target_directory()
    try:
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
