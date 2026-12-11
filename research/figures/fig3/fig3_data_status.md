# Phase 2 Fig 3 数据获取记录（进行中）

日期：2026-12-11 ｜ 状态：后台下载定量中 ｜ 策略：路 3（基因组区域层面表达梯度）

## 决策链（如实记录）

1. **用户要求全部迁移服务器**：本地只留代码与图交付物。
2. **工具链**：服务器无 conda、GitHub 不通、sudo 需密码 → 用 `apt-get download` + `dpkg -x` 把 salmon 1.10.2 / bowtie2 2.5.4 + 依赖装到 `~/biotools/local/root/`，设置 LD_LIBRARY_PATH 后可用。
3. **严重错误已纠正**：初次下载基因组误用 `GCF_000816485.1`（实为 *Streptomyces*），发现后立即删除，重建为正确 accession **GCA_006506795.2**（*H. erinaceus* CS-4，染色体级，45 条序列，FASTA 校验首行确认）。
4. **方案 A 失败**：尝试从 GenBank gbff 提取 CDS 生成 GTF → gbff 只有 45 个 source feature、0 CDS → 该 assembly 无基因注释，方案 A 在数据源头不通。
5. **方案 B 失败**：检索 GEO/论文补充材料，无 Chen 2017 基因模型的 GTF（GEO 唯一相关 GSE165264 是 ARTP 突变株，另作 Fig 4 用）。
6. **采用方案 C**：salmon 对基因组建索引已成功 → 定量到 contig/chromosome 层面 → 科学表述降级为"基因组区域表达梯度"，诚实标注。

## 数据（已核实）

- 转录组：ENA portal API `study_accession=PRJNA361340` → 9 runs，MK×3 / DK×3 / FB×3，每样本 22–54 M reads，fastq_ftp 路径齐全（`/tmp/runs.tsv`）
- 参考基因组：GCA_006506795.2 FASTA，`salmon index -k 31 --gencode` 已建（15 文件）
- 注释：无（见决策 4–5），故不做基因级/通路级分析

## 下载策略（资源约束）

- 磁盘余量 53 GB；全量 9 样本约 100 GB → 不可行
- ENA `ftp.sra.ebi.ac.uk` 全文件 GET 间歇失败，但 **Range 请求（HTTP 206）稳定**
- 每样本 R1/R2 各取前 200 MB（约 2M read pairs）→ 9 样本共约 3.6 GB
- salmon quant `-l A --gcBias --seqBias`，输出到 `~/biotools/fungal_rnaseq/quant/`

## 后台任务

脚本 `code/fetch_and_quant.sh` 在服务器执行中（task_id 由会话记录）。完成后核验 9 个 `quant.sf` 存在且非空，再写 Python 分析脚本。

## 诚实声明（将写入图注）

- 使用每样本 200 MB subsample，非全量数据
- 定量单位为 contig/chromosome 层面 salmon TPM，非基因级
- 无 GTF/基因注释，不做 KEGG/CAZy 通路富集或 BGC 表达热图
- Fig 3 科学论断从"通路/BGC 表达梯度"降级为"基因组区域表达梯度"
