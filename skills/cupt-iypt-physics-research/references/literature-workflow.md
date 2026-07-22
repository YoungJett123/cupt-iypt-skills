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
