#!/usr/bin/env python3
"""Deliver Grandma's one-liner for the make.fun text bounty.

The whole entry is a single text message from Grandma, who has just
joined a gym and taken issue with the trainer's motto. It uses every
one of the 120 characters the bounty allows, so this program guards
that length before writing the line out for the grader.
"""

import os
import sys

# Grandma's message, exactly as she sent it. Do not reword: the joke
# lives in her phrasing, and the length is already at the cap.
MESSAGE = (
    "I joined the gym, honey. Trainer said 'no pain, no gain.' "
    "I said 'sweetie, at my age no pain IS the gain.' Love, Grandma"
)

MIN_CHARS = 1
MAX_CHARS = 120
ENTRY_NAME = "entry.txt"


def output_folder() -> str:
    """Where the grader expects the entry; overridable for local runs."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def check_length(message: str) -> None:
    """Refuse to deliver anything outside the bounty's length rules."""
    count = len(message)
    if not MIN_CHARS <= count <= MAX_CHARS:
        raise SystemExit(
            f"message is {count} characters; "
            f"the bounty allows {MIN_CHARS}-{MAX_CHARS}"
        )
    if not message.strip():
        raise SystemExit("message must not be only whitespace")


def deliver() -> str:
    """Write Grandma's message into the output folder; return its path."""
    check_length(MESSAGE)
    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, ENTRY_NAME)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(MESSAGE)
    return target


def verify_written(path: str) -> None:
    """Read the delivered file back and confirm nothing was mangled."""
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != MESSAGE:
        raise SystemExit(f"{path} does not match Grandma's message")
    check_length(written)


def main() -> int:
    target = deliver()
    verify_written(target)
    print(f"entry ready: {target} ({len(MESSAGE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
