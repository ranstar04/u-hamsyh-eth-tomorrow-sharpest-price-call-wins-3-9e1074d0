"""ETH Tomorrow forecast entry.

Writes one short ETH forecast to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only: no network, no third-party imports.
"""

import os
from pathlib import Path

ENTRY = (
    "Call: ETH trades $1,440-$1,480 tomorrow, holding above $1,400. "
    "Thesis: the Dec 5 sweep to $1,243 flushed leveraged longs, then "
    "spot buyers reclaimed $1,400 on $32B volume — a failed breakdown, "
    "not a trend break. With the $1,243 low defended and shorts "
    "squeezed, dip buyers defend $1,350-$1,400 and push toward "
    "$1,460-$1,480, the next supply band. "
    "Invalidation: a daily close below $1,330, losing the Dec 6 open "
    "and the reclaim — that would mark the bounce as a dead-cat and "
    "reopen $1,243."
)


def main() -> None:
    # Gate: the entry must be 1-600 characters of UTF-8 text.
    if not 1 <= len(ENTRY) <= 600:
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-600")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
