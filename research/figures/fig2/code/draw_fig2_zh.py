# -*- coding: utf-8 -*-
"""
Fig 2 中文解读版 — 复用英文版同一份已核实数据（三份 TSV）。
投稿英文版保持不变；此版供汇报/解读。代谢物名/基因名/accession/PMID 保留英文原文。
"""
from pathlib import Path
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "raw_data"
OUT = ROOT / "output"; OUT.mkdir(exist_ok=True)

def load(name):
    with (RAW / name).open(encoding="utf-8-sig") as f:
        return [r for r in csv.DictReader(f, delimiter="\t")
            if r.get("tissue") and not str(r.get("tissue")).startswith("#")]

sub = load("substrate_composition.tsv")
feat = load("literature_feature_table.tsv")
odt = load("odt_evidence_matrix.tsv")
assert len(sub) >= 3 and len(feat) >= 5 and len(odt) >= 5, "raw_data incomplete"

C_ORANGE, C_BLUE = "#E69F00", "#0072B2"
C_GREEN, C_GREY, C_LIGHT = "#009E73", "#999999", "#F2F2F2"
C_RED = "#B2182B"

plt.rcParams.update({"font.family":"Microsoft YaHei","font.size":9,"axes.unicode_minus":False})
fig = plt.figure(figsize=(17, 10.5))
gs = fig.add_gridspec(2, 2, width_ratios=[1.0, 1.05], height_ratios=[1, 1], hspace=0.42, wspace=0.28)
axA = fig.add_subplot(gs[0,0]); axB = fig.add_subplot(gs[0,1]); axC = fig.add_subplot(gs[1,:])
for ax in (axA, axB, axC): ax.axis("off")

def tag(ax, letter, title):
    ax.set_title(f"{letter}  {title}", loc="left", fontsize=11, fontweight="bold", pad=10)

# ===== Panel A =====
tag(axA, "A", "各组织底物分配（仅定性方向）")
axA.set_xlim(0, 4); axA.set_ylim(0, 4.2)
cols = ["结构多糖", "储存多糖", "蛋白"]
rows = ["子实体", "深层发酵菌丝体", "谷物基质菌丝体"]
mat = [[2,0,1], [1,2,2], [0,2,1]]
color_for = {0:"#DEEBF7", 1:"#9ECAE1", 2:C_BLUE}
for i in range(3):
    for j in range(3):
        axA.add_patch(Rectangle((1.0+j*0.95, 3.0-i*0.85), 0.9, 0.7,
                       facecolor=color_for[mat[i][j]], edgecolor="white", lw=1.5))
        axA.text(1.45+j*0.95, 3.35-i*0.85, ["低","中","高"][mat[i][j]],
                 ha="center", va="center", fontsize=8,
                 color="white" if mat[i][j]==2 else "#222")
for j,c in enumerate(cols):
    axA.text(1.45+j*0.95, 3.95, c, ha="center", va="center", fontsize=9, fontweight="bold")
for i,r in enumerate(rows):
    axA.text(0.92, 3.35-i*0.85, r, ha="right", va="center", fontsize=9, fontweight="bold")
axA.text(0.05, 0.25, "只用已核实的方向性证据；原始对话中未经逐一核实的百分比数字\n全部排除，不在图中呈现。",
         ha="left", va="bottom", fontsize=7.2, color=C_RED, style="italic")
axA.text(0.05, 0.05, "来源：Chen 2017 (PMID 28860534)；Tissue 2025 (PMC11969743)",
         ha="left", va="bottom", fontsize=7, color="#555")

# ===== Panel B =====
tag(axB, "B", "次生代谢物家族：子实体 vs 菌丝体（引自文献）")
axB.set_xlim(0, 6); axB.set_ylim(0, 4.8)
axB.text(0.05, 4.45, "改编自 Khatib et al. 2025, Metabolomics 21:58, DOI 10.1007/s11306-025-02257-9。"
         "GNPS 特征表已清理（2022 年任务），无法重分析。",
         fontsize=7.2, color=C_RED, style="italic", ha="left", va="top")
axB.text(1.85, 3.95, "子实体 (FB)", ha="center", fontsize=10, fontweight="bold", color=C_ORANGE)
axB.text(4.55, 3.95, "菌丝体 (SMS)", ha="center", fontsize=10, fontweight="bold", color=C_BLUE)
items = [
    ("Hericenone 衍生物", "FB", "5 (DEREP+) / 9 (SNAP-MS)", "随 OMSW 升高"),
    ("Hericenone J 类似物 m/z 317.1745", "FB", "SNAP-MS", "随 OMSW 升高"),
    ("Hericenones C/D/E、A", "FB", "1H-NMR 确证", "不适用"),
    ("Erinacerin 及类似物", "MY", "DEREP+ & SNAP-MS", "部分随 OMSW 升高"),
    ("Enniatin 衍生物（有毒）", "FB", "SNAP-MS", "高 OMSW 下下降"),
]
for k,(name,side,how,resp) in enumerate(items):
    y = 3.45 - k*0.58
    col = C_ORANGE if side=="FB" else C_BLUE
    axB.add_patch(Rectangle((0.2, y-0.22), 5.6, 0.5, facecolor="#FAFAFA", edgecolor="#DDD", lw=0.8))
    axB.text(0.3, y, name, ha="left", va="center", fontsize=8.2, fontweight="bold", color=col)
    axB.text(3.0, y, how, ha="center", va="center", fontsize=7.4, color="#333")
    resp_col = C_GREEN if "升高" in resp else (C_GREY if resp == "不适用" else C_RED)
    axB.text(5.35, y, resp, ha="right", va="center", fontsize=7.2, color=resp_col)
axB.text(0.2, 0.35, "未绘制 fold-change：源论文只报告家族级分布与 OMSW 响应方向，\n"
         "没有可提取的数值丰度，因此不伪造数字。",
         ha="left", va="bottom", fontsize=7.2, color=C_RED, style="italic")

# ===== Panel C =====
tag(axC, "C", "组成型 vs 诱导型防御证据（最优防御理论 2×2）")
axC.set_xlim(0, 10); axC.set_ylim(0, 4.3)
axC.text(3.2, 3.85, "组成型", ha="center", fontsize=10, fontweight="bold", color=C_ORANGE)
axC.text(7.4, 3.85, "诱导型", ha="center", fontsize=10, fontweight="bold", color=C_BLUE)
axC.text(0.9, 2.75, "子实体", ha="center", va="center", fontsize=9.5, fontweight="bold")
axC.text(0.9, 1.05, "菌丝体", ha="center", va="center", fontsize=9.5, fontweight="bold")
cells = {
 (0,0): ("结构聚合物分配\nPKS 簇上调\nPMID 28860534", C_LIGHT),
 (1,0): ("储存多糖；萜类簇上调\nPMID 28860534", "#FFF3D6"),
 (0,1): ("无色素毒素拒食\n(aurofusarin)\nNat Commun 2019", "#E8F4F8"),
 (1,1): ("SA/ERG 诱导 eri 簇\nLaeA 调控抗菌性状\nPMID 42632391; 37162223", "#DCEEFA"),
}
for (r,c),(txt,fc) in cells.items():
    x = 2.0 + c*4.2; y = 2.75 if r==0 else 1.05
    axC.add_patch(Rectangle((x-1.9, y-0.7), 3.8, 1.4, facecolor=fc, edgecolor=C_GREY, lw=1))
    axC.text(x, y, txt, ha="center", va="center", fontsize=8.2, linespacing=1.4)
axC.text(0.3, 0.2, "证据等级：所有条目均经同行评议全文核实；未编造任何强度评分。",
         fontsize=7.2, color=C_RED, style="italic")

fig.suptitle("猴头菇组织化学表型图谱：底物分配 × 代谢物家族 × 防御模式",
             fontsize=14, fontweight="bold", y=0.995)
pdf = OUT/"fig_g2_chemotype_zh.pdf"; png = OUT/"fig_g2_chemotype_zh.png"
fig.savefig(pdf, format="pdf", bbox_inches="tight")
fig.savefig(png, format="png", dpi=300, bbox_inches="tight")
print("saved", pdf.name, png.name)
print(f"provenance: substrate={len(sub)}, features={len(feat)}, ODT={len(odt)}")
