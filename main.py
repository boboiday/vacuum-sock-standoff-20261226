#!/usr/bin/env python3
"""Wordless Standoff entry runner.

Copies the bundled standoff artwork (entry.png, sitting beside this
script) into /output/entry.png so the harness can collect it.
Standard library only; no image processing happens here.
"""

import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    artwork = here / "entry.png"
    destination_dir = Path("/output")
    destination = destination_dir / "entry.png"

    if not artwork.is_file():
        print(
            "The rug is bare: no standoff artwork is parked beside "
            "this script, so there is nothing to hand over.",
            file=sys.stderr,
        )
        return 1
    if artwork.stat().st_size == 0:
        print(
            "The sock wins by default: the artwork file beside this "
            "script is hollow (zero bytes) and cannot be entered.",
            file=sys.stderr,
        )
        return 1

    destination_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(artwork, destination)

    copied = destination.stat().st_size
    if copied != artwork.stat().st_size:
        print(
            "Duel interrupted mid-copy: the delivered artwork is "
            f"{copied} bytes but the original is "
            f"{artwork.stat().st_size} bytes, so this run fails "
            "instead of entering a truncated image.",
            file=sys.stderr,
        )
        return 1

    print(f"Standoff delivered: {destination} ({copied} bytes, size verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
