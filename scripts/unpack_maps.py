#!/usr/bin/env python3
"""Unpack (or pack) the Maps SVG archive so the repo does not ship 780 loose files."""

from __future__ import annotations

import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = Path(__file__).resolve().parent / "maps.tar.gz"
OUT = ROOT / "public" / "maps"


def pack() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    svgs = sorted(OUT.glob("*.svg"))
    if not svgs:
        raise SystemExit(f"No SVG maps in {OUT}")
    with tarfile.open(ARCHIVE, "w:gz") as tar:
        for path in svgs:
            tar.add(path, arcname=path.name)
    print(f"Packed {len(svgs)} maps into {ARCHIVE}")


def unpack() -> None:
    if not ARCHIVE.exists():
        raise SystemExit(f"Missing {ARCHIVE}")
    OUT.mkdir(parents=True, exist_ok=True)
    with tarfile.open(ARCHIVE, "r:gz") as tar:
        tar.extractall(OUT, filter="data")
    count = len(list(OUT.glob("*.svg")))
    print(f"Unpacked {count} maps into {OUT}")


if __name__ == "__main__":
    import sys

    if sys.argv[1:] == ["pack"]:
        pack()
    else:
        unpack()
