# Phase 2 Fig 3 数据获取记录（已终止 / 历史存档）

日期：2026-12-11 ｜ 状态：**已终止，不再续跑** ｜ 最终交付：改为重可视化 Chen 2017 已发表数值（见 `fig3_log.md`）

> **状态收口说明（2026-12-11 晚）**：原计划的 SRP109925 转录组重定量路线全部放弃——① GCA_006506795.2 无任何 CDS 注释（gbff 45 LOCUS / 0 CDS），无法生成 GTF；② GEO/补充材料无 Chen 2017 基因模型；③ ENA FASTQ 下载实测 5 分钟仅 2–11 MB，9 样本需数十小时。以下记录的"后台任务"" salmon 索引""下载策略"均为已放弃路线的历史存档，**服务器上的任何残留进程/文件不必继续，也不必清理**。Fig 3 的最终数据与图在 `fig3_log.md` 与 `output/` 中，与本文件描述的路线无关。后续会话请勿依据本文件恢复下载。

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

## 后台任务（已放弃，仅为历史记录）

脚本 `code/fetch_and_quant.sh` 曾尝试在服务器执行。**该任务已停止，无后续核验步骤**——Fig 3 已于 2026-12-11 改为重可视化已发表数据交付。本文件其余段落（下载策略、诚实声明）描述的是未采用的路线，仅供审计，不代表最终方法。

## 诚实声明（将写入图注）

- 使用每样本 200 MB subsample，非全量数据
- 定量单位为 contig/chromosome 层面 salmon TPM，非基因级
- 无 GTF/基因注释，不做 KEGG/CAZy 通路富集或 BGC 表达热图
- Fig 3 科学论断从"通路/BGC 表达梯度"降级为"基因组区域表达梯度"
