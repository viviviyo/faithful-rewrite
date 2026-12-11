#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""baseline.py — 确定性「只删不保」对照稿：整行删除含套话/退让的句子。

用途：A/B 对照。模拟最省事的做法——看到「值得注意的是/综上所述/众所周知/可能/不能完全排除」
就把整行删掉，不检查行内是否带数值、引文或必要限制。

    python scripts/baseline.py <原文.md> <输出目录>
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

PATTERNS = re.compile(r"值得注意的是|综上所述|众所周知|可能|不能完全排除|具有重要意义")


def main() -> int:
    if len(sys.argv) != 3:
        print("用法: python scripts/baseline.py <原文.md> <输出目录>", file=sys.stderr)
        return 2
    text = Path(sys.argv[1]).read_text(encoding="utf-8", errors="ignore")
    outdir = Path(sys.argv[2])
    outdir.mkdir(parents=True, exist_ok=True)
    kept, removed = [], []
    for line in text.splitlines():
        if PATTERNS.search(line):
            removed.append(line.strip())
        else:
            kept.append(line)
    (outdir / "baseline.md").write_text("\n".join(kept) + "\n", encoding="utf-8")
    meta = {"method": "整行删除含套话/退让的句子", "removed_lines": len(removed),
            "kept_lines": len(kept), "removed_examples": removed[:5]}
    (outdir / "baseline_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(meta, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
