---
name: cupt-iypt-physics-research
description: End-to-end CUPT/IYPT experimental-physics competition research workflow covering problem parsing, automatic scholarly literature search and lawful PDF archiving, competing-mechanism construction, dimensional analysis, analytical modeling, lightweight simulation, discriminating experiment design, data analysis, Chinese figures, and a polished Chinese XeLaTeX PDF report. Use when solving, researching, presenting, or preparing a defense for a CUPT, IYPT, physics tournament, or open-ended undergraduate physics problem.
---

# CUPT/IYPT 物理竞赛研究

把题目当作开放实验物理问题处理。最终目标不是只给公式，而是形成“现象—竞争机制—可证伪预测—实验区分—结论边界”的完整证据链。

## 默认交付物

除非用户缩小范围，必须交付：

1. 中文 XeLaTeX 正式报告及编译后的 PDF；
2. 全中文图题、坐标轴、图例和注释的原创图表；
3. 可运行的建模、仿真和数据分析程序；
4. `literature/` 文献库：至少 20 篇去重后、与题目相关且成功下载的论文 PDF，另附未能下载条目的链接与原因、统一文献清单；
5. 最小机制区分实验和后续参数扫描方案；
6. 明确区分实测结果、文献事实、理论推导、示例模拟和待验证假设。

不得把示例模拟曲线写成实验结果。实验尚未进行时，Results 应写作“理论预期与预验证”，并列出待实验决定的问题。

## 工作流程

### 1. 定义观测量和边界

- 明确因变量的操作定义、参考零点、时空范围和极端事件规则。
- 对“最高、首次、稳定、断裂”等词给出视频可执行的判据。
- 建立参数表，先扫描最少的几何和控制参数，再逐层增加质量、密度、材料、释放高度、姿态、边界和流体参数。
- 记录几何约束导致的参数耦合；不要把质量、密度和厚度默认当成独立量。

### 2. 自动检索并归档文献

读取 [literature-workflow.md](references/literature-workflow.md)，自动执行宽检索、机制检索和公式检索。优先原始论文、综述与权威教材。

- 下载出版社或开放仓储中合法开放的 PDF；不要绕过登录、付费墙或访问控制。
- 默认最低下载量为 20 篇论文全文（去重后的有效 PDF），检索到的题录、摘要或网页不能计入这 20 篇。
- 若直接同题论文不足，依次扩展到各候选机制、关键尺度律、实验测量方法和相邻经典现象，直到成功下载至少 20 篇仍具明确用途的相关论文。
- 使用 `scripts/download_open_access_papers.py` 批量下载已确认的 PDF URL。
- 保存检索式、题名、作者、年份、DOI、落地页、PDF URL、获取日期、下载状态和用途。
- PDF 不可公开下载时，保存元数据和落地页，并在清单中标为 `metadata-only`，不得宣称已下载全文。
- 阅读时提取“支持什么、不能支持什么、适用尺度、关键公式、可复现实验条件”。

### 3. 构建竞争机制

- 至少提出两个可竞争解释；复杂现象优先提出三个。
- 为每个机制写出：空间来源、时间顺序、能量/动量来源、主尺度、直接证据、否证条件。
- 先设计能够区分机制的最小实验，再做大规模参数扫描。
- 机制标签保持中性，例如 M1、M2、M3，避免过早把解释写成事实。

### 4. 建模和量纲分析

- 画出系统边界、能量链和事件时间线。
- 给出无量纲控制关系，随后引入能量效率、损失、压力、表面张力、黏性、阻力和极值统计等必要修正。
- 检查所有公式的量纲、极限行为、适用区间和参数独立性。
- 对小孔、零黏度、无限释放高度等奇异极限必须指出模型失效，不能外推为普遍规律。

### 5. 轻量仿真预验证

- 编写最小 Python 程序验证量纲、趋势、上界、灵敏度和候选机制的可区分性。
- 用参数包络和无量纲图代替虚假的高精度预测。
- 图中明确标注“示例参数/待实验标定”；不要制造带实验意味的随机散点。
- 保存运行入口、参数和输出路径，保证一条命令可复现全部图表。

### 6. 设计实验

- 第一阶段只做区分候选机制所需的最小实验：同步侧视/俯视视频、空间来源、关键事件时间与最高点。
- 第二阶段扫描主要无量纲参数；第三阶段才扩展材料、密度、边界和扰动因素。
- 对每个变量给出范围、级数、重复次数、控制量、测量方法、不确定度和失效判据。
- 采用与普通高校实验相称的简洁安全说明；只有实际存在特殊风险时才增加专项流程。
- 固定“每次释放最大值”和“整组最高记录”两种统计口径，避免极值选择偏差。

### 7. 数据到达后的分析

- 保留原始视频和只追加的元数据；校准后提取事件时间、轨迹、速度、高度和不确定度。
- 先按空间来源与时间顺序分类机制，再在机制内部拟合参数关系。
- 报告重复性、误差棒、残差、交叉验证或留出检验；用未参与拟合的参数组检验预测。
- 将不符合任何机制的试次标为 `Uncertain`，不可强制归类。

### 8. 生成中文正式报告

读取 [report-contract.md](references/report-contract.md)。使用 `ctexart` 和 XeLaTeX，数学内容采用原生 LaTeX 公式。

- 正文和图表使用中文；国际通用物理符号和量纲数名称可保留。
- 报告至少包含摘要、题目定义、文献基础、量纲结构、竞争机制、模型、仿真、实验、数据方案、结论边界、参考文献和复现路径。
- 正式报告只呈现题目研究内容；不得加入 Skill 设计、工作流改造建议、代理执行过程或其他面向工具开发者的元内容。
- 所有引用必须与文献清单核对，正文不引用未核验来源。
- 编译 PDF 后渲染页面，逐项检查中文字体、公式、图表、分页、交叉引用和参考文献。
- 若实验尚未开始，标题或页眉应标注“理论与实验设计阶段”，避免暗示研究已经完成。

## 与用户协作

在机制选择、观测量定义和实验资源发生实质变化时吸收用户指导；其余步骤主动推进。每一阶段用简短语言说明当前判断、证据强度和下一项判别任务。用户要求完整流程时，不因缺少实验数据而停止：先完成理论、文献、仿真、实验设计和报告框架，待数据到达后更新实证章节。

## 完成判据

只有在以下条件满足时才称为完成：PDF 可正常打开且视觉检查通过；图表为中文；公式正确渲染；引用与文献清单一致；至少 20 篇去重后的相关论文全文已成功下载并归档；其他不可下载文献已记录原因；代码可复现图表；结论明确标注证据等级和待实验事项。只有用户明确降低数量要求时，才允许少于 20 篇完成交付。
*** Add File: /Users/mac/.codex/.chatgpt-projects/g-p-6a60699d50848191a3e11d1774b9736a/cupt-iypt-skills/skills/cupt-iypt-physics-research/agents/openai.yaml
interface:
  display_name: "CUPT/IYPT 物理竞赛研究"
  short_description: "完成机制建模、文献归档、仿真、实验设计与中文 PDF 报告"
  default_prompt: "使用 $cupt-iypt-physics-research 完整研究这道物理竞赛题，并生成中文 PDF 报告。"
*** Add File: /Users/mac/.codex/.chatgpt-projects/g-p-6a60699d50848191a3e11d1774b9736a/cupt-iypt-skills/skills/cupt-iypt-physics-research/references/literature-workflow.md
# 文献检索与下载规范

## 三轮检索

1. 现象轮：题目关键词、常用别名、经典现象。
2. 机制轮：候选机制分别组合 fluid dynamics、impact、cavity、jet、instability、drag 等主题词。
3. 定量轮：加入 scaling、dimensionless、Froude、Weber、Reynolds、model、experiment 等词。

中英文题目均以英文数据库关键词为主，并补充中文检索。优先检索 Crossref、Google Scholar 落地页、Semantic Scholar、OpenAlex、arXiv、机构仓储和出版社官网；技术事实优先采用原始论文或权威教材。

## 数量标准

- 每道题默认至少成功下载 20 篇去重后的相关论文全文。
- 20 篇是下载成功数，不是搜索结果数、元数据数或最终引用数。
- 建议先收集 30--50 条候选记录，以抵消重复、失效链接、非论文页面和付费墙。
- 文献组合优先覆盖：直接同题现象、每个候选机制、关键理论或尺度律、实验与测量方法。
- 不为凑数收录无法说明具体用途的论文；每篇下载论文都要填写 `relevance` 与 `evidence_note`。
- 若一次下载后不足 20 篇，继续寻找作者存档、机构仓储、预印本或相关机制论文，直至达到最低数。

## 下载规则

- 只下载明确开放获取、作者公开存档或用户有权访问的 PDF。
- 不绕过付费墙、验证码、登录或 robots 限制。
- 先确认响应为 PDF，再保存；避免把 HTML 错存为 PDF。
- 文件名采用 `第一作者_年份_短题名.pdf`，并清理非法字符。
- 去重键优先 DOI，其次规范化题名。
- 下载结束后校验 PDF 文件头、文件可打开性和去重结果；校验失败的文件不计入 20 篇。

## 文献清单字段

使用 CSV 或 JSONL，至少包含：

`id,title,authors,year,doi,landing_url,pdf_url,accessed_at,status,local_file,relevance,evidence_note`

`status` 取 `downloaded`、`metadata-only`、`failed`。对失败条目记录 HTTP 状态或失败原因。

## 证据提取

每篇核心论文记录：

- 与题目的具体关系；
- 可直接引用的结论与页码/图号；
- 模型假设和适用尺度；
- 实验几何、参数范围和测量方法；
- 不能由该论文推出的内容；
- 对候选机制的支持、反驳或仅背景作用。
*** Add File: /Users/mac/.codex/.chatgpt-projects/g-p-6a60699d50848191a3e11d1774b9736a/cupt-iypt-skills/skills/cupt-iypt-physics-research/references/report-contract.md
# 中文 PDF 报告契约

## 排版

- 使用 XeLaTeX、`ctexart`、`amsmath`、`graphicx`、`booktabs`、`hyperref`。
- 中文字体须嵌入 PDF；公式必须是可缩放的原生数学对象。
- 图题、表题、坐标轴、图例、注释和机制流程图全部使用中文。
- 颜色应兼顾灰度打印和色觉差异，曲线同时用线型或标记区分。

## 内容顺序

1. 中文摘要与关键词
2. 题意解析和观测量定义
3. 文献基础与研究空白
4. 参数、量纲数和约束
5. 候选机制与否证条件
6. 理论推导和适用边界
7. 轻量仿真与可视化
8. 最小机制区分实验
9. 主参数扫描和数据分析计划
10. 当前结论、证据等级与待实验问题
11. 参考文献
12. 代码、数据、图表和文献复现路径

正式报告不得包含 Skill 改造建议、自动化流程评价、代理工作记录或面向开发者的提示。这些内容如确有需要，应另行交付，不得混入竞赛研究正文。

## 图表最低集合

- 机制时序或空间来源图；
- 统一量纲关系或参数包络图；
- 各候选机制至少一幅判别图；
- 实验装置与测量定义图；
- 实验数据到达后增加原始示例、拟合、残差和不确定度图。

## 最终检查

- 编译至少两遍，消除未解析引用。
- 将 PDF 页面渲染为图片，抽查封面、公式密集页、图表页、参考文献和附录。
- 检查无截断、乱码、重叠、过小图中文字和错误页码。
- 确认模拟图明确标注其性质，参考文献与本地文献库一一对应。
*** Add File: /Users/mac/.codex/.chatgpt-projects/g-p-6a60699d50848191a3e11d1774b9736a/cupt-iypt-skills/skills/cupt-iypt-physics-research/scripts/download_open_access_papers.py
#!/usr/bin/env python3
"""Download confirmed open-access PDF URLs from a JSON manifest."""

import argparse
import json
import pathlib
import re
import urllib.request


def safe_name(value: str) -> str:
    value = re.sub(r"[^A-Za-z0-9._-]+", "_", value.strip())
    return value.strip("._") or "paper"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest", help="JSON array with id, pdf_url, and optional filename")
    parser.add_argument("--output", default="literature/pdfs")
    parser.add_argument("--timeout", type=int, default=30)
    args = parser.parse_args()

    records = json.loads(pathlib.Path(args.manifest).read_text(encoding="utf-8"))
    output = pathlib.Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    results = []

    for item in records:
        url = item.get("pdf_url", "")
        result = {"id": item.get("id"), "pdf_url": url}
        if not url.lower().startswith(("http://", "https://")):
            result.update(status="failed", reason="missing or invalid PDF URL")
            results.append(result)
            continue
        filename = safe_name(item.get("filename") or item.get("id") or "paper") + ".pdf"
        target = output / filename
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "CUPT-IYPT-research/1.0"})
            with urllib.request.urlopen(request, timeout=args.timeout) as response:
                data = response.read()
                content_type = response.headers.get("Content-Type", "").lower()
            if not data.startswith(b"%PDF") and "application/pdf" not in content_type:
                raise ValueError("response is not a PDF")
            target.write_bytes(data)
            result.update(status="downloaded", local_file=str(target), bytes=len(data))
        except Exception as exc:  # Preserve each failure in the machine-readable log.
            result.update(status="failed", reason=str(exc))
        results.append(result)

    log_path = output.parent / "download_results.json"
    log_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(log_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
*** Add File: /Users/mac/.codex/.chatgpt-projects/g-p-6a60699d50848191a3e11d1774b9736a/cupt-iypt-skills/README.md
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
