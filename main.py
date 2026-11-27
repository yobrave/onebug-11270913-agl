"""Post-loss excuse packager."""

import json
import os
import pathlib

BOUNDS = {"low": 1, "high": 200}  # sealed gate: 1..200, no blanks


def envelope() -> pathlib.Path:
    return pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")


def carry() -> dict:
    root = pathlib.Path(__file__).resolve().parent
    excuse = (root / "entry.txt").read_text(encoding="utf-8").strip()
    size = len(excuse)
    fits = BOUNDS["low"] <= size <= BOUNDS["high"] and bool(excuse)
    if fits:
        out = envelope()
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(excuse, encoding="utf-8")
    return {"fits": fits, "size": size}


print(json.dumps(carry()))
