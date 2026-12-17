"""Entry for make.fun bounty: Grandma's Funniest One-Liner.

One text message from Grandma, exactly 120 characters: she has joined the
gym, and she has opinions about the trainer's motto. This program writes the
line to the output directory as entry.txt, as the bounty gate expects.
"""

import os
import sys

ENTRY = (
    "I joined the gym, honey. Trainer said 'no pain, no gain.' "
    "I said 'sweetie, at my age no pain IS the gain.' Love, Grandma"
)


def main() -> int:
    assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 chars, got {len(ENTRY)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote {destination} ({len(ENTRY)} chars, limit 120)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
