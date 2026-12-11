# research_log.md — 研究日志

## 2026-12-09 选题评估与方向凝练

**输入**：工作区两份 ima 对话核查报告（菌群构效；菌丝体免疫/化学防御）。

**决策**：问题二（化学防御多组学）为主线，组织差异整合分析为切入点，问题一降级为方案设计 + 等数据状态。依据：公共数据基础悬殊（问题一人体数据几乎为零；问题二基因组/转录组/蛋白组/QTL 齐备）。

**已核实来源（PMID / accession）**：
- Xie 2021 Nutrients 13 人试点：PMID 33800983（16S，补充材料含 DADA2 ASV 表，可重分析）
- 基因组：PRJNA361340（Sci Rep 2017, 39.35 Mb, 9,895 基因）；PRJEB65377（Darwin Tree of Life）
- 组织转录组：SRP109925（MK/DK/FB，2018，深度偏老 → 风险 R2）
- 比较转录组：PRJNA503307（6 菌株）
- ARTP 突变株多组学：GSE165264 / PRJNA693840（RNA-seq + 蛋白组）
- erinacine A 诱导 + QTL：Microbiol Res 2026（S0944501326002545；SA/ERG 诱导，eriG/eriF hub，erA-1/erA-2 QTL）——原始数据可得性待查（风险 R4）

**待查（Phase 0 任务）**：17 株自然变异数据 accession；GNPS/MetaboLights 公共代谢组；Microbiol Res 2026 原始数据。

## Phase 0 三项待查结果（2026-12-09 晚）

1. **17 株基因组数据**：无。Foods 2024 数据声明仅含文内数据，未测序。最近的公共资源是同一湖南团队的 Gong et al. 2020 Front Microbiol（PMC7005679）：127 个 F1 单孢分离体重测序 + 1,174 bins/37,082 SNP 超高密度遗传图谱（HeD127 群体的构建论文）——重测序原始数据按惯例应入 SRA，Phase 2 开题时落实 accession。HeG 无公开基因组。
2. **公共代谢组**：✅ 比预期好。Khatib et al. 2025（PMC12031845）橄榄渣诱导猴头菇 LC-MS/MS 已存 MassIVE（MSV000090919 正 / MSV000090920 负）+ GNPS 分子网络公开——含 FB 与菌丝体；另有野生 vs 栽培猴头菇代谢组（S2772502226000971，GNPS 流程）。R1 预案部分解除，Fig 2 可用真实公共代谢组。另发现方向一数据点：MTBLS12195（血清）+ PRJNA1215323（16S，猴头菇膳食纤维小鼠）。
3. **Microbiol Res 2026（PMID 42632391, DOI 10.1016/j.micres.2026.128690）**：摘要/方法未见 GEO/SRA accession → R4 风险按"不公开"处理，Fig 4C 以 GSE165264 独立支撑。菌株（HeC9、HeD127）保藏于湖南农业大学食用菌研究所（非公库，需合作获取）。erinacine A 标准品为作者自制 → 印证"标准品稀缺"的工程判断。
4. **"414 mg/L"来源查明**：甲基紫精预印本（Research Square rs-8698276，2026-02，浙工大；5 mg/L MV → 23 mg/g、414 mg/L，自称迄今最高）——未经同行评审，与报告2"预印本"标注吻合；已据此修正重分析笔记。

**产出**：`fig_atlas_outline_v1.md`（待用户确认后进入 Phase 1 逐图细纲）。
