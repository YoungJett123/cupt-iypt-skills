# CUPT/IYPT Skills

面向 CUPT、IYPT 及开放式大学物理竞赛研究的 Codex Skills 集合。

## 已收录 Skill

- `cupt-iypt-physics-research`：从题目解析、至少 20 篇相关论文全文归档、竞争机制、理论建模、轻量仿真和实验设计，到中文 XeLaTeX PDF 报告的完整研究流程。

## 安装

```bash
python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo YoungJett123/cupt-iypt-skills \
  --path skills/cupt-iypt-physics-research
```

安装后，可在新任务中使用：

```text
使用 $cupt-iypt-physics-research 完整研究这道物理竞赛题，并生成中文 PDF 报告。
```

## 仓库结构

```text
skills/
└── cupt-iypt-physics-research/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── references/
    └── scripts/
```

后续 CUPT/IYPT 专项 Skill 将继续添加到 `skills/` 目录。
