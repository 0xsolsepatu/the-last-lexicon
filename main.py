#!/usr/bin/env python3
"""Entry for make.fun: The Hundred-Play Pitch Jam.

Writes one original game pitch (exactly four lines, <= 120 words) to
/output/entry.txt. Pure stdlib, fully deterministic: the same bytes on
every run. The pitch itself lives in pitch.txt, the single source of
truth; this program only copies it to the output directory.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    pitch = (HERE / "pitch.txt").read_text(encoding="utf-8")
    lines = pitch.strip("\n").split("\n")
    assert len(lines) == 4, f"pitch must be exactly 4 lines, got {len(lines)}"
    assert len(pitch.split()) <= 120, "pitch must stay within 120 words"
    assert len(pitch) <= 800, "pitch must stay within 800 characters"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(pitch)
    print(f"wrote {len(pitch)} chars to {path}")


if __name__ == "__main__":
    main()
