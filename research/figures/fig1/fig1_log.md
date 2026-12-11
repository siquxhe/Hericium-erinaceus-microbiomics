# fig1_log.md — 研究逻辑与数据景观流程图

日期：2026-12-10 ｜ 状态：**已生成，待用户审核** ｜ 对应大纲：`../PHASE1_图集逐图大纲.md` Fig 1 节

## 科学论断

本研究把"科普叙事中的模糊菌群效应"转化为"组织间防御分工"的可证伪命题，并以双线并行（公共组学计算主线 + 湿实验 MPU）沿固定因果链推进。

## 复现

```
cd research/figures/fig1
python code/draw_fig1.py
```

- 输入：`raw_data/fig1_nodes.tsv`（17 条已核实数据源；脚本强制校验 verified=yes）
- 输出：
  - 投稿版（图内全英文）：`output/fig_g1_logic.pdf`（矢量）+ `fig_g1_logic.png`（4245×3378, 300 dpi）
  - **中文解读版**（用户要求，非投稿用）：`output/fig_g1_logic_zh.pdf` + `fig_g1_logic_zh.png`，由 `code/draw_fig1_zh.py` 从同一份 `raw_data/` 生成；仅文字层改为中文，配色/布局/数据完全一致；accession 与方法名保留英文原文。
- 依赖：Python + numpy/pandas/matplotlib；无 R
- 随机性：无，逐位可复现

## 面板内容

- **A 问题转化链**：6 节点（科普叙事→证据核查→归因拆解→变量重构→生活史问题→H1/H2/H3），蛇形编号 1–6，每节点标注英文 Datasets 与 Methods
- **B 双线设计**：上轨 5 节点（基因组/转录组/代谢组/扰动组学→计算主线），下轨 MPU + 3 接口，紫色虚线箭头为组学前置接口
- **C 因果链路线**：表型(Fig 2)→梯度(Fig 3)→网络(Fig 4)→机制(Fig 5, TBD)，底部标注 `candidate_genes.tsv` 与 `mechanism_ranking.tsv` 数据链

## 规格核对

| 项 | 状态 |
|---|---|
| 图内文字全英文 | ✅ |
| Okabe-Ito 色盲安全配色（FB 橙 / 菌丝蓝 / 接口紫） | ✅ |
| 节点标注真实 accession + Methods | ✅（17 条 TSV 校验） |
| PDF 矢量 + PNG 300 dpi 双格式 | ✅（PNG 4245×3378 @ 299.9994 dpi；PDF %PDF-1.4） |
| 每图独立目录可复现 | ✅ |
| 零编造 | ✅（只用基线清单中已核实数据） |
| Fig 5 标 TBD 不预设机制 | ✅ |

## 审核要点（请用户确认）

1. Panel A 六节点的措辞是否准确反映"从科普文到可证伪命题"的转化链？
2. Panel B 三条接口箭头（化学地图/共培养 RNA-seq/基因分型）的指向是否符合双线设计？
3. Panel C 的数据链输出文件名（`candidate_genes.tsv`, `mechanism_ranking.tsv`）是否保留？

审核通过后进入 Fig 2；如有修改意见，我改代码重出图。
