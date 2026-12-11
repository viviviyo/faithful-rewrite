#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""compare.py — Skill 稿 vs 基础稿的保真对照。

    python scripts/compare.py <原文> <skill改写稿> <baseline改写稿> <输出目录>

只比机器可核对项：数字/引文是否丢失、必要否定是否减少、verdict。
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fidelity  # noqa: E402


def main() -> int:
    if len(sys.argv) != 5:
        print("用法: python scripts/compare.py <原文> <skill改写稿> <baseline改写稿> <输出目录>", file=sys.stderr)
        return 2
    original = Path(sys.argv[1]).read_text(encoding="utf-8", errors="ignore")
    skill = Path(sys.argv[2]).read_text(encoding="utf-8", errors="ignore")
    baseline = Path(sys.argv[3]).read_text(encoding="utf-8", errors="ignore")
    outdir = Path(sys.argv[4])
    outdir.mkdir(parents=True, exist_ok=True)
    a = fidelity.compare(original, skill)
    b = fidelity.compare(original, baseline)

    def summarize(result):
        return {
            "numbers_missing": len(result["numbers"]["missing"]),
            "citations_missing": len(result["citations"]["missing"]),
            "necessary_negation_lost": any("必要否定减少" in issue for issue in result["hard_issues"]),
            "verdict": result["verdict"],
        }

    rows = [("数字丢失", summarize(a)["numbers_missing"], summarize(b)["numbers_missing"]),
            ("引文丢失", summarize(a)["citations_missing"], summarize(b)["citations_missing"]),
            ("必要否定丢失", summarize(a)["necessary_negation_lost"], summarize(b)["necessary_negation_lost"]),
            ("verdict", a["verdict"], b["verdict"])]
    lines = ["# Skill 稿 vs 基础稿（保真对照）", "",
             "| 指标 | Skill 稿 | 基础稿 |", "| --- | --- | --- |"]
    for name, av, bv in rows:
        lines.append(f"| {name} | {av} | {bv} |")
    lines += ["", "基础稿规则：整行删除含套话/退让的句子，不检查行内数值与引文。",
              "Skill 稿：只删空泛表态，保留行内数值、引文与必要限制。"]
    (outdir / "comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (outdir / "comparison.json").write_text(json.dumps({"skill": summarize(a), "baseline": summarize(b)},
                                                       ensure_ascii=False, indent=2), encoding="utf-8")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
