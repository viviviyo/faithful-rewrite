"""faithful-rewrite 回归：保真核对与 A/B 对照。"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEMO = os.path.join(ROOT, "examples", "demo")
PY = sys.executable


def check(condition, message):
    if not condition:
        raise AssertionError(message)
    print(f"  ok  {message}")


def run(*args):
    proc = subprocess.run([PY, *args], cwd=ROOT, capture_output=True, text=True)
    return proc


def test_fidelity_pass():
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "fidelity.json")
        proc = run(os.path.join(ROOT, "scripts", "fidelity.py"),
                   os.path.join(DEMO, "original.md"), os.path.join(DEMO, "rewrite.md"), "--out", out)
        result = json.load(open(out, encoding="utf-8"))
        check(proc.returncode == 0, "Skill 稿 fidelity 退出码 0")
        check(result["verdict"] == "pass", "Skill 稿 verdict=pass")
        check(not result["numbers"]["missing"] and not result["citations"]["missing"],
              "数字与引文无丢失")


def test_baseline_fails():
    with tempfile.TemporaryDirectory() as tmp:
        run(os.path.join(ROOT, "scripts", "baseline.py"), os.path.join(DEMO, "original.md"), tmp)
        proc = run(os.path.join(ROOT, "scripts", "compare.py"),
                   os.path.join(DEMO, "original.md"), os.path.join(DEMO, "rewrite.md"),
                   os.path.join(tmp, "baseline.md"), tmp)
        data = json.load(open(os.path.join(tmp, "comparison.json"), encoding="utf-8"))
        check(proc.returncode == 0, "compare 正常退出")
        check(data["skill"]["numbers_missing"] == 0, "Skill 数字丢失 0")
        check(data["baseline"]["numbers_missing"] > 0, "基础稿数字有丢失")


def main():
    tests = [test_fidelity_pass, test_baseline_fails]
    for test in tests:
        print(f"[{test.__name__}]")
        test()
    print(f"\n{len(tests)}/{len(tests)} passed")


if __name__ == "__main__":
    main()
