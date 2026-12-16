#!/usr/bin/env python3
"""Write one excuse, in the bed's own voice, to entry.txt.

Revised: the bed negotiates in escalating stakes — cold floor,
colder inbox — then reveals it has already cut a deal with the
alarm clock behind your back. Deterministic, standard library
only, no network.
"""

import os
from pathlib import Path

LINE = (
    "'Stay,' my bed whispered. 'The floor is cold, your inbox is "
    "colder, and I already told the alarm clock we're not speaking.'"
)

assert 1 <= len(LINE) <= 140


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} characters")


if __name__ == "__main__":
    main()
