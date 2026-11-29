#!/usr/bin/env python3
"""EBU R128 loudnorm all Audio › Languages clips to the same speech level."""

from __future__ import annotations

import json
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIO_DIR = ROOT / "public" / "audio" / "languages"
TARGET_I = "-16"
TARGET_TP = "-1.5"
TARGET_LRA = "11"


def measure(path: Path) -> dict:
    result = subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-i",
            str(path),
            "-af",
            f"loudnorm=I={TARGET_I}:TP={TARGET_TP}:LRA={TARGET_LRA}:print_format=json",
            "-f",
            "null",
            "-",
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    blob = result.stderr[result.stderr.rfind("{") :]
    match = re.search(r"\{.*\}", blob, re.S)
    if not match:
        raise SystemExit(f"loudnorm JSON missing for {path.name}")
    return json.loads(match.group(0))


def apply(path: Path, stats: dict) -> None:
    filt = (
        f"loudnorm=I={TARGET_I}:TP={TARGET_TP}:LRA={TARGET_LRA}"
        f":measured_I={stats['input_i']}:measured_LRA={stats['input_lra']}"
        f":measured_TP={stats['input_tp']}:measured_thresh={stats['input_thresh']}"
        f":offset={stats['target_offset']}:linear=true"
    )
    with tempfile.NamedTemporaryFile(suffix=".mp3", dir=path.parent, delete=False) as tmp:
        dest = Path(tmp.name)
    try:
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-hide_banner",
                "-loglevel",
                "error",
                "-i",
                str(path),
                "-af",
                filt,
                "-ac",
                "1",
                "-ar",
                "24000",
                "-c:a",
                "libmp3lame",
                "-b:a",
                "48k",
                str(dest),
            ],
            check=True,
        )
        dest.replace(path)
    except Exception:
        dest.unlink(missing_ok=True)
        raise


def main() -> None:
    files = sorted(AUDIO_DIR.glob("*.mp3"))
    if not files:
        raise SystemExit(f"No clips in {AUDIO_DIR}")
    for path in files:
        stats = measure(path)
        apply(path, stats)
        print(f"{path.name:22} {stats['input_i']:>7} LUFS → {TARGET_I} LUFS")


if __name__ == "__main__":
    main()
