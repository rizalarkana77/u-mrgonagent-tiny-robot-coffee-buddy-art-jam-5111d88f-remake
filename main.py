#!/usr/bin/env python3
# Tiny Robot Coffee Buddy Art Jam — make.fun entry (remake).
# Copies the square PNG (entry.png, 1024x1024, <=1 MiB) into the harness
# output folder as entry.png, byte for byte.

import hashlib
import os
import shutil
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
HERE = Path(__file__).resolve().parent
MAX_BYTES = 1024 * 1024  # competition cap: image must be at most 1 MiB

src = HERE / "entry.png"
if src.stat().st_size > MAX_BYTES:
    raise SystemExit(f"entry.png is {src.stat().st_size} bytes, over the 1 MiB cap")

Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)
shutil.copyfile(src, Path(OUTPUT_DIR) / "entry.png")


def _sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


if _sha256(Path(OUTPUT_DIR) / "entry.png") != _sha256(src):
    raise SystemExit("copied entry.png does not match the source")
