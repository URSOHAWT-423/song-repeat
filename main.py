#!/usr/bin/env python3
"""Song on repeat: one-line entry (make.fun)."""
import os
from pathlib import Path

LINE = "'Levitating' by Dua Lipa - I replay the bassline drop because for three seconds my kitchen commute feels like a runway."
LIMIT = 200

def main() -> None:
    assert LINE.strip() == LINE and "\n" not in LINE and "\t" not in LINE and "  " not in LINE
    assert 0 < len(LINE) <= LIMIT, f"{len(LINE)} chars over limit {LIMIT}"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
