# faithful-rewrite · 保真改写圈定句段

只改编号/高亮标记的段落，重组句内信息、压缩无效重复、把抽象表态落到具体命题，
同时保住事实、数值、条件、引文落点与论断力度；交付替换稿和逐项保真核对表。

> 参赛作品 · 玻尔 Playground 郑大分站赛 第二期 · 科研写作·保真改写

## 快速开始

```bash
# 保真核对
python scripts/fidelity.py examples/demo/original.md examples/demo/rewrite.md --out examples/demo/fidelity.json

# A/B 对照（基础稿：整行删除含套话/退让的句子）
python scripts/baseline.py examples/demo/original.md _ab/baseline
python scripts/compare.py examples/demo/original.md examples/demo/rewrite.md _ab/baseline/baseline.md _ab
```

## 目录

```
SKILL.md                 改写规则、保真门、交付与自查
scripts/
├── common.py            路径探测、容错读文件、result.json
├── fidelity.py          数字/引文/否定/限定的保真核对
├── baseline.py          确定性基础稿（整行删除）
└── compare.py           Skill 稿 vs 基础稿
assets/                  核对表与自查清单模板
examples/demo/           自编示例：原文、改写稿、核对表
tests/test_fidelity.py   回归
```

## 核心规则

1. 未编号段落逐字不动。
2. 数值、单位、条件、引文、证据关系、论断力度必须保住。
3. `fidelity.py` 报硬差异就回改，`verdict=pass` 才交。
4. 圈定范围内本来就准确，可以保持原样。

## 限制

- 不改圈定范围外内容；不判断该不该改；
- 保真核对是词项级，语义级反转仍需人工/模型复核。
