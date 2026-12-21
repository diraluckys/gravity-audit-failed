#!/usr/bin/env python3
"""Write the one-line entry for the guilty-cat excuse bounty.

The brief wants the cat's own voice: not sorry, gravity did it,
testing physics. Casting the knock-over as a formal audit the vase
failed keeps that smugness while giving the twist a fresh frame
instead of the usual table-started-it routine.
"""

import os
from pathlib import Path

LINE = (
    "I didn't knock it over — I conducted a surprise gravity audit, "
    "and frankly, your vase failed with flying colours."
)


# Construction note: "surprise" sells the ambush every cat owner
# recognises, and "your vase" shifts the blame back onto the human.
def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
