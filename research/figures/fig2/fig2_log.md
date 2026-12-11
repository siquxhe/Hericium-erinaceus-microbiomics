# fig2_log.md — 组织化学表型图谱

日期：2026-12-10 ｜ 状态：**已生成，待用户审核** ｜ 对应大纲：`../PHASE1_图集逐图大纲.md` Fig 2 节

## 科学论断

两组织在结构/储存多糖与次生代谢物上存在系统性分工，且调控方式（组成型 vs 诱导型）沿组织价值 × 攻击风险分配。

## ⚠️ 重要降级记录（GR4 诚实优先）

原计划 Panel B 为"公共代谢组重分析（MassIVE MSV000090919/090920 + GNPS FBMN）"。经核查：
- GNPS 任务 `069e4c5dc7d846a4a96e485091d199a4` 状态 DONE、元数据可访问，但**中间文件已被清理**
- `DownloadResultFile` 全部返回 500，错误明确："Source file ... specified in result.xml, but the file could not be found"
- MassIVE FTP 超时、HTTPS 路径 405、查询 API 400

**用户选择方案 C**：Panel B 改为"adapted from Khatib et al. 2025"，只用已到手同行评议全文中报告的分类级别分布事实；**不伪造 fold-change 数值**，图内红字明确标注此限制。Phase 0 的 R1 判断据此修正为"目录存在但数据不可下载"。

## 数据溯源

| 面板 | raw_data 文件 | 行数 | 来源 |
|---|---|---|---|
| A | `substrate_composition.tsv` | 3 | Chen 2017 PMID 28860534；Tissue 2025 PMC11969743（**仅定性方向**；核查报告中"未逐一核实"的百分比全部排除） |
| B | `literature_feature_table.tsv` | 7 | Khatib 2025 DOI 10.1007/s11306-025-02257-9 全文 Section 2.6.5/Results（hericenone 家族 FB 特异、erinacerin 菌丝体富集、enniatin 随 OMSW 下降） |
| C | `odt_evidence_matrix.tsv` | 6 | Chen 2017、Microbiol Res 2026 PMID 42632391、Ma 2019 SI PMID 30977375、Tannous 2023 PMID 37162223、Nat Commun 2019 |

## 复现

```
cd research/figures/fig2
python code/draw_fig2.py
```

- 输入：三份 TSV（`utf-8-sig` 读取，过滤注释行）
- 输出：
  - 投稿版（图内全英文）：`output/fig_g2_chemotype.pdf`（矢量）+ `fig_g2_chemotype.png`（300 dpi）
  - 中文解读版（2026-12-11 补做）：`output/fig_g2_chemotype_zh.pdf` + `.png`，由 `code/draw_fig2_zh.py` 从同一份三 TSV 生成；代谢物名/基因名/accession/PMID/DOI 保留英文原文，仅展示文字中文化
- 依赖：Python + matplotlib；无 R
- 校验：脚本 assert 三份数据行数（3/7/6），不足则中止

## 规格核对

| 项 | 状态 |
|---|---|
| 图内文字全英文 | ✅ |
| 三面板均支撑论断 | ✅（A 底物分工、B 代谢物家族分布、C 防御模式） |
| 真实数据、无编造 | ✅（全部来自已到手全文/核查报告，GNPS 不可用已标注） |
| 限制说明可见 | ✅（Panel B 顶部与底部红字） |
| PDF + PNG 双格式 | ✅ |
| 按图复现 | ✅ |

## 审核要点

1. Panel B 的"adapted from Khatib 2025"降级是否可接受？
2. Panel A 只用定性方向（不画未核实百分比）是否合适？
3. Panel C 的 ODT 2×2 是否把"组成型/诱导型"证据放对了格子？

审核通过后进入 Fig 3；如要换回 GNPS 重分析，需先解决数据源问题（换数据集或等 GNPS 恢复）。
