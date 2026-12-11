# Phase 1 图集逐图大纲（待确认）
# 猴头菇组织特异性多组学图谱：结构多糖底物 × 次生代谢化学防御

日期：2026-12-10 ｜ 阶段：Phase 1（图集大纲）｜ 状态：待用户确认 ｜ 依据：`fig_atlas_outline_v2.md`

**本阶段纪律**：本文件只做规划，不画任何图、不运行任何分析代码。确认后进入 Phase 2，按 Fig 1 → 5 顺序推进，每完成一张图等你审核再做下一张。

---

## 通用规格（所有图适用）

| 项 | 规格 |
|---|---|
| 语言 | 本大纲中文；**图内文字一律英文**（面板标签、坐标轴、图例、节点、注释） |
| 面板 | A/B/C 三面板，每个面板必须直接支撑该图科学论断，无凑数面板 |
| 颜色 | 色盲安全调色板；组织编码固定：子实体 FB = 橙、菌丝体 Mycelium = 蓝、对照 = 灰 |
| 格式 | 每图 `output/` 同时出 PDF（矢量/≥300 dpi）+ PNG（≥300 dpi） |
| 复现 | 每图独立目录 `figures/figX/{raw_data/, matrices/, code/, output/, figX_log.md}`；`code/` 能在 `raw_data/` 上复现 `output/` |
| 节点标注 | 流程图每个节点标注英文 Datasets（真实 accession/PMID）与 Methods |
| 因果链 | 全图集固定：表型 → 差异梯度 → 调控网络 → 评判标准与干预靶点 |
| 数据链 | Fig 3 向 Fig 4 输出 `candidate_genes.tsv`；Fig 5 机制由 Fig 4 排序表决定，不预设 |
| 零编造 | 一切来自真实计算；数据不足如实说明并停止，不用占位数值凑图 |

**数据可用性基线（Phase 0 + 文献周已核实）**：
- 基因组 PRJNA361340（Sci Rep 2017）/ PRJEB65377（DToL）
- 组织转录组 SRP109925（MK/DK/FB，深度偏老，需交叉验证）
- 6 菌株比较转录组 PRJNA503307
- ARTP 突变株 RNA-seq + 蛋白组 GSE165264 / PRJNA693840
- 公共代谢组 MassIVE MSV000090919 / MSV000090920（Khatib 2025）+ GNPS 分子网络
- 17 株面板 Foods 2024 Table 2（已完成重分析）+ Xie 2021 补充 ASV 表（3 MB）
- HeD127 遗传图谱 Gong 2020 PMC7005679（重测序 accession 待落实）
- 文献库分类 `F55716AB` 共 24 条，全文 25/26 到位

---

## Fig 1 — 研究逻辑与数据景观流程图

**科学论断**：本研究把"科普叙事中的模糊菌群效应"转化为"组织间防御分工"的可证伪命题，并以双线并行（公共组学计算主线 + 湿实验 MPU）沿固定因果链推进。

### A 面板 · 问题转化链（Problem-to-Question Lineage）

| 项 | 内容 |
|---|---|
| 分析项 | 六步转化：科普叙事 → 证据核查 → 归因拆解 → 变量重构 → 生活史问题 → 三个可证伪命题（H1/H2/H3） |
| 数据层 | 科普文 PDF（`1.pdf`）；两份核查报告；PMID 33800983、PMID 38890878、PMID 42632391 |
| 统计检验 | 无（概念流程） |
| 可视化 | 左→右六节点流程图，箭头标注转化动作 |
| CNS 规格 | 节点标题英文、每个节点下标注英文 Datasets 与 Methods；节点标题结合主题（禁用通用裸标签） |

**节点清单（英文标题 / Datasets / Methods）**：

1. `Community claim: "7-day gut microbiome shift"` — Datasets: WeChat article `1.pdf` (2026-11-19) — Methods: claim-to-evidence audit
2. `Evidence audit: uncontrolled 13-subject pilot` — Datasets: PMID 33800983, NCT07405957 — Methods: design appraisal, washout signal check
3. `Attribution: category effect, not species-specific` — Datasets: PMID 33800983, PMID 38890878, PMID 42632391 — Methods: substrate-vs-species decomposition
4. `Variable reconstruction: substrate × structure × dose × host` — Datasets: PRJNA361340, SRP109925 — Methods: cell-wall pathway annotation
5. `Life-history framing: allocation, induction, cost, community` — Datasets: 24-item library F55716AB — Methods: optimal defense theory mapping
6. `Three falsifiable hypotheses H1-H3` — Datasets: all above — Methods: hypothesis formalization

### B 面板 · 数据景观与双线设计（Data Landscape & Dual-Track Design）

| 项 | 内容 |
|---|---|
| 分析项 | 上轨计算主线（Fig 1–5 用公共数据）；下轨湿实验线 MPU（4–6 月）；三个接口（化学地图回填 Fig 2、共培养 RNA-seq 喂 Fig 3/4、15 株基因分型喂 Fig 4C） |
| 数据层 | PRJNA361340 / PRJEB65377 / SRP109925 / PRJNA503307 / GSE165264 / MSV000090919+920 |
| 统计检验 | 无（设计图） |
| 可视化 | 双轨平行泳道图，三条竖向接口箭头连接两轨 |
| CNS 规格 | 每个数据节点标注英文 accession + 数据类型；接口标注方法 |

**节点清单**：
- `Genome backbone` — PRJNA361340, PRJEB65377 — Methods: BUSCO, antiSMASH 9
- `Tissue transcriptome axis` — SRP109925, PRJNA503307 — Methods: STAR + featureCounts, pyDESeq2
- `Public metabolome layer` — MSV000090919, MSV000090920 — Methods: GNPS FBMN, ClassyFire
- `Perturbation multi-omics` — GSE165264, PRJNA693840 — Methods: WGCNA, proteome integration
- `Computational track (Fig 1-5)` — above — Methods: cross-omics convergence ranking
- `Wet-lab track (MPU, 4-6 months)` — 5-10 strains × 3 tissues × 2-3 antagonists — Methods: LC-MS/MS, qPCR(eriG/eriF), feeding assay
- `Interface 1/2/3` — MPU samples — Methods: chemotype back-fill / co-culture RNA-seq / genotyping

### C 面板 · 因果链与图集路线（Causal Chain & Figure Roadmap）

| 项 | 内容 |
|---|---|
| 分析项 | 四层因果链映射到图：表型（Fig 2）→ 差异梯度（Fig 3）→ 调控网络（Fig 4）→ 评判标准与靶点（Fig 5） |
| 数据层 | 各图数据节点 |
| 统计检验 | 无（路线图） |
| 可视化 | 左→右四层箭头，每层挂对应图号与核心输出 |
| CNS 规格 | 四节点标题结合主题；输出产物英文标注（如 `candidate_genes.tsv`） |

**节点清单**：
- `Tissue chemotype divergence` → Fig 2 — Datasets: MSV000090919/920 — Methods: LC-MS/MS feature analysis
- `Substrate & BGC expression gradient` → Fig 3 — Datasets: SRP109925 — Methods: pyDESeq2, CAZy/antiSMASH
- `BGC regulatory module` → Fig 4 — Datasets: GSE165264 — Methods: WGCNA, TF-target network
- `Falsifiable mechanism & intervention target` → Fig 5 — Datasets: Fig 4 ranking — Methods: data-driven selection (TBD)

**数据需求**：无新数据拉取，全部来自基线清单
**工作量估算**：1–2 人日
**状态标签**：✅ 就绪（数据齐、无依赖）

---

## Fig 2 — 组织化学表型图谱

**科学论断**：两组织在结构/储存多糖与次生代谢物上存在系统性分工，且调控方式（组成型 vs 诱导型）沿组织价值 × 攻击风险分配。

### A 面板 · 底物组成图谱
- **分析项**：β-1,3/1,6-葡聚糖、几丁质、α-葡聚糖、蛋白含量在子实体 vs 菌丝体的差异
- **数据层**：文献化学组成（PMID 28860534 Chen 2017；PMC11969743 Tissue 2025；PMID 38890878 Liu 2024）
- **统计检验**：描述性比较 + 效应量；样本量小，不做推断统计
- **可视化**：分组柱状图（FB 橙 / Mycelium 蓝），误差线为文献报告范围
- **CNS 规格**：面板 A，英文轴标签，单位统一 mg/g 或 %

### B 面板 · 公共代谢组重分析
- **分析项**：hericenone / erinacerin / erinacine 家族在 FB vs 菌丝体的分布
- **数据层**：MSV000090919（+ 离子）/ MSV000090920（− 离子）+ GNPS 分子网络任务
- **统计检验**：FBMN 特征表，FB vs mycelium 差异（FDR < 0.05，|log2FC| > 1）；MSI 分级标注
- **可视化**：火山图 + 分子网络子图（hericenone 家族高亮）
- **CNS 规格**：面板 B，色盲安全，网络节点英文注释

### C 面板 · 组成型 vs 诱导型证据矩阵
- **分析项**：ODT 二维预测（组织 × 调控方式）的证据强度分级
- **数据层**：PMID 42632391（SA/ERG 诱导）、PMID 37162223（LaeA）、Ma 2019 SI（热/UV 胁迫）
- **统计检验**：无（证据分级矩阵）
- **可视化**：2×2 矩阵（FB/Mycelium × 组成型/诱导型），格子内证据等级与 PMID
- **CNS 规格**：面板 C，英文格子标签

**数据需求**：需从 MassIVE 下载 mzML + GNPS 网络结果（Phase 2 拉取，校验 MD5）
**工作量估算**：3–5 人日
**状态标签**：✅ 就绪（MassIVE 已核实，R1 已部分解除）

---

## Fig 3 — 组织特异性表达梯度

**科学论断**：糖代谢与次生代谢 BGC 通路呈组织特异性表达梯度，构成底物分工的分子基础。

### A 面板 · MK/DK/FB 差异表达
- **分析项**：单核菌丝 vs 双核菌丝 vs 子实体转录组差异
- **数据层**：SRP109925（PRJNA361340 项目下）
- **统计检验**：pyDESeq2（Python 替代 DESeq2，注明），FDR < 0.05，|log2FC| > 1
- **可视化**：PCA + 差异基因火山图
- **CNS 规格**：面板 A，英文图例，三组织三色

### B 面板 · 通路富集
- **分析项**：CAZy（GH5/GH16/GH18）、糖原合成、几丁质合成通路富集
- **数据层**：PRJNA361340 基因组注释 + CAZy 数据库
- **统计检验**：超几何检验，FDR < 0.05
- **可视化**：富集点图（dotplot）
- **CNS 规格**：面板 B，英文通路名

### C 面板 · BGC 表达图谱与候选基因输出
- **分析项**：antiSMASH BGC 在 MK/DK/FB 的表达；鉴定组织特异簇
- **数据层**：PRJNA361340 + SRP109925 + PRJNA503307（交叉验证，R2）
- **统计检验**：BGC 表达聚类（Ward），差异检验同上
- **可视化**：BGC × 组织表达热图
- **输出**：`candidate_genes.tsv`（显式数据链 → Fig 4）
- **CNS 规格**：面板 C，英文 BGC 标签

**数据需求**：SRA 转录组 raw reads（Phase 2 拉取，校验 MD5）；PRJNA503307 交叉验证
**工作量估算**：5–7 人日
**状态标签**：✅ 就绪（SRP109925 深度偏老，标注置信度）

---

## Fig 4 — BGC 调控网络与机制排序

**科学论断**：组织分工由 BGC 调控模块与全局因子塑造，且可由突变株多组学正交验证。

### A 面板 · 共表达模块-表型关联
- **分析项**：WGCNA 模块与 erinacine 含量/组织类型关联
- **数据层**：GSE165264 / PRJNA693840（ARTP 突变株 RNA-seq + 蛋白组）
- **统计检验**：WGCNA soft threshold，module-trait correlation，p < 0.05
- **可视化**：模块-性状热图
- **CNS 规格**：面板 A，英文模块名

### B 面板 · BGC–TF 调控网络
- **分析项**：以 Fig 3 `candidate_genes.tsv` 为核心目标集，构建 TF–BGC 网络（LaeA/VeA 同源）
- **数据层**：PRJNA361340 基因组 + candidate_genes.tsv
- **统计检验**：networkx 构建，motif 富集
- **可视化**：网络图（BGC 节点橙、TF 节点蓝）
- **CNS 规格**：面板 B，英文节点标签

### C 面板 · 正交验证与机制排序
- **分析项**：突变株多组学验证候选模块；输出跨组学收敛候选机制排序表
- **数据层**：GSE165264 蛋白组 + PRJNA503307
- **统计检验**：跨组学收敛秩（≥2 层显著），置换检验
- **可视化**：排序表/棒棒糖图
- **输出**：`mechanism_ranking.tsv`（唯一输入 → Fig 5）
- **CNS 规格**：面板 C，英文机制标签

**数据需求**：GSE165264 raw + 蛋白组（Phase 2 拉取）
**工作量估算**：5–7 人日
**状态标签**：✅ 就绪（R4 生效：Microbiol Res 2026 数据不公开，Fig 4C 以 GSE165264 独立支撑，该文仅作文献引用）

---

## Fig 5 — 机制深挖（TBD-mechanism）

**科学论断**：由 Fig 4 `mechanism_ranking.tsv` 数据驱动选定唯一主线机制，写成可证伪命题——**Phase 1 不预设**。

| 项 | 内容 |
|---|---|
| 分析项 | 待 Fig 4 完成后，从排序表选 top 机制；候选方向示例：eri 簇组织特异启动子 / 全局调控因子 / 底物反馈 |
| 数据层 | Fig 4 输出 + 必要时的补充公共数据 |
| 统计检验 | 依选定机制定（ Phase 2 细化） |
| 可视化 | 依选定机制定 |
| CNS 规格 | 待定 |
| 工作量 | TBD |

**状态标签**：🔒 TBD-mechanism（由数据决定，不预设）
**纪律**：Fig 4 未出排序表前，不写任何机制结论。

---

## 图集总览与资源台账

| 图 | 科学论断 | 状态 | 工作量 | 关键依赖 |
|---|---|---|---|---|
| Fig 1 | 逻辑与数据景观 | ✅ 就绪 | 1–2 人日 | 无 |
| Fig 2 | 组织化学表型分工 | ✅ 就绪 | 3–5 人日 | MassIVE 数据拉取 |
| Fig 3 | 组织特异表达梯度 | ✅ 就绪 | 5–7 人日 | SRA 转录组拉取 |
| Fig 4 | BGC 调控网络 | ✅ 就绪 | 5–7 人日 | GSE165264 + Fig 3 输出 |
| Fig 5 | TBD-mechanism | 🔒 TBD | TBD | Fig 4 排序表 |

**总计**：14–21 人日（不含 Fig 5）；按图审核制，不并行推进。

**Phase 1 → Phase 2 交接条件**：用户明确确认本大纲后，才开始 Fig 1 的 `raw_data/` 拉取与代码编写。

---

*本文件为 Phase 1 规划文档，确认后更新 research_log.md 台账并进入 Phase 2。*
