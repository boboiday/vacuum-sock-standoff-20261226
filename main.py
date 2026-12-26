#!/usr/bin/env python3
"""Deliver the wordless standoff artwork to the output folder.

The picture itself ships beside this script as entry.png; running the
script simply places a byte-for-byte copy where the bounty expects it.
"""

import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    artwork = here / "entry.png"
    if not artwork.is_file():
        print(
            "the duel cannot start: entry.png is not sitting next to main.py, "
            "so there is nothing to hand over",
            file=sys.stderr,
        )
        return 1
    if artwork.stat().st_size == 0:
        print(
            "entry.png arrived empty, like a holster with no revolver in it; "
            "refusing to deliver a blank standoff",
            file=sys.stderr,
        )
        return 1

    destination_dir = Path("/output")
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.png"
    shutil.copyfile(artwork, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
