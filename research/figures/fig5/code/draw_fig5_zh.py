"""
Fig 5 — Data-driven mechanism: carbon-flux reallocation as a falsifiable trade-off
Selected from Fig 4 mechanism_ranking.tsv (not pre-specified).
CRITICAL honesty rule (inherited from the科普文 audit that started this project):
  SOLID lines/boxes  = observed in GSE165264 data (polysaccharide-yield mutants)
  DASHED lines/boxes = testable prediction / extrapolation to chemical defense (NOT measured)
No new claim is made that polysaccharide yield == defense strength.
Okabe-Ito palette, English figure text, PDF + PNG 300 dpi.
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "raw_data"; MAT = ROOT / "matrices"; OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)
sel = json.loads((ROOT / "fig5_mechanism_selection.json").read_text())
rank = pd.read_csv(RAW / "mechanism_ranking.tsv", sep="\t")
groups = pd.read_csv(MAT / "mechanism_selection_groups.tsv", sep="\t")

plt.rcParams["font.sans-serif"]=["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"]=False

C_BLUE="#0072B2"; C_ORANGE="#E69F00"; C_GREEN="#009E73"; C_PURPLE="#CC79A7"; C_RED="#D55E00"; C_GREY="#999999"

fig = plt.figure(figsize=(15.5, 6.0), facecolor="white")
gs = fig.add_gridspec(1, 3, width_ratios=[1.0, 1.45, 1.15], wspace=0.34,
                      left=0.04, right=0.985, top=0.85, bottom=0.15)

# ================= Panel A: observed flux divergence =================
axA = fig.add_subplot(gs[0,0])
g = groups.set_index("group")
names = ["carbohydrate metabolism", "sterol + acetyl-CoA"]
vals = [g.loc[n, "mean_log2FC"] for n in names]
cols = [C_BLUE, C_PURPLE]
ypos = [1, 0]
for y, v, c, n in zip(ypos, vals, cols, names):
    axA.barh(y, v, color=c, alpha=0.85, height=0.5)
    axA.text(v + (0.02 if v > 0 else -0.02), y, f"{v:+.3f}",
             va="center", ha="left" if v > 0 else "right", fontsize=8, weight="bold")
axA.set_yticks(ypos); axA.set_yticklabels(["糖代谢\n(n=12)", "甾醇/乙酰-CoA\n(n=16)"], fontsize=9)
axA.axvline(0, color="#444", lw=0.8)
axA.set_xlim(-0.45, 0.75)
axA.set_xlabel("平均 log2(FPKM HEC / HEA)", fontsize=9)
axA.set_title("A  观察到的碳通量分歧", fontsize=10.5, loc="left", weight="bold")
axA.grid(axis="x", ls=":", alpha=0.4)
# stats box inside axes, upper area
axA.text(0.98, 0.93,
         f"Δ={sel['difference']:+.3f}, p={sel['permutation_p']:.4f}\n(10k perm)\nHEC +47.45% polysaccharide",
         transform=axA.transAxes, ha="right", va="top", fontsize=6.8, color=C_RED, weight="bold",
         bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=C_RED, alpha=0.9))
# top converged genes as compact annotation in lower-left empty area
top = rank.head(5).iloc[::-1]
txt = "\n".join([f"{r.symbol} {r.log2FC_HEC_HEA:+.2f} (p{r.protein_ratio_HEC:.2f}x)" for _, r in top.iterrows()])
axA.text(0.02, 0.30, "Top（转录+蛋白+模块）：\n" + txt, transform=axA.transAxes,
         ha="left", va="bottom", fontsize=6.3, color="#444",
         bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=C_GREY, alpha=0.85))

# ================= Panel B: falsifiable proposition =================
axB = fig.add_subplot(gs[0,1]); axB.set_xlim(0, 10); axB.set_ylim(0, 10); axB.axis("off")
axB.set_title("B  可证伪的权衡命题", fontsize=10.5, loc="left", weight="bold")

def box(x, y, w, h, text, fc, ec, dashed=False, fs=7.2, tc="#222"):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04",
                       fc=fc, ec=ec, lw=1.4, ls="--" if dashed else "-")
    axB.add_patch(p)
    axB.text(x + w/2, y + h/2, text, ha="center", va="center", fontsize=fs, color=tc, weight="bold")

# OBSERVED (solid)
box(0.2, 7.6, 3.0, 1.3, "乙酰-CoA → MVA\n（G6P 分流↑）", "#DDEBF4", C_BLUE, fs=7)
box(3.8, 7.6, 2.6, 1.3, "麦角甾醇分支\n下调（已观察）", "#F4E3F0", C_PURPLE, fs=7)
box(7.0, 7.6, 2.8, 1.3, "多糖\n↑47%（已观察）", "#DDEBF4", C_BLUE, fs=7)
axB.add_patch(FancyArrowPatch((3.2, 8.25), (3.8, 8.25), arrowstyle="->", color=C_GREY, lw=1.3))
axB.add_patch(FancyArrowPatch((3.2, 8.0), (7.0, 8.0), arrowstyle="->", color=C_BLUE, lw=1.6,
                               connectionstyle="arc3,rad=-0.25"))
axB.text(5.0, 9.15, "已观察于 GSE165264（实线）", fontsize=7, color=C_BLUE, weight="bold", ha="center")

# PREDICTION (dashed) — the extrapolation to defense
box(3.8, 5.0, 2.6, 1.2, "GGPP 池\n（共享前体）", "#FFF4E0", C_ORANGE, dashed=True, fs=7)
box(7.0, 5.0, 2.8, 1.2, "Erinacine / 二萜\n防御（预测）", "#FFF4E0", C_ORANGE, dashed=True, fs=6.8)
axB.add_patch(FancyArrowPatch((5.1, 7.6), (5.1, 6.2), arrowstyle="->", color=C_ORANGE, lw=1.3,
                               ls="--", mutation_scale=12))
axB.add_patch(FancyArrowPatch((6.4, 5.6), (7.0, 5.6), arrowstyle="->", color=C_ORANGE, lw=1.3,
                               ls="--"))
axB.text(5.0, 6.45, "待检验预测（虚线）—— 未测定", fontsize=6.8,
         color=C_RED, weight="bold", ha="center")

# Proposition box
box(0.3, 1.2, 9.4, 2.6,
    "命题 P1：多糖产量与麦角甾醇分支由碳通量权衡连接。\n"
    "外推 P2：若 GGPP 是共享节点，流向多糖/甾醇的通量↑\n"
    "应降低二萜（erinacine）防御 —— 这是预测，非结果。\n"
    "证伪条件：甾醇基因下调时 erinacine 不变或升高。",
    "#F7F7F7", C_GREY, fs=8.2)

# ================= Panel C: decisive tests =================
axC = fig.add_subplot(gs[0,2]); axC.set_xlim(0, 10); axC.set_ylim(0, 10); axC.axis("off")
axC.set_title("C  判别性检验与证伪条件", fontsize=10.5, loc="left", weight="bold")

tests = [
    ("T1  自然变异", "15 株：β-葡聚糖 vs erinacine A\n（Foods 2024 菌株面板）",
     "证伪：r≈0（无权衡）", C_BLUE),
    ("T2  定向扰动", "SA/ERG 诱导（Microbiol Res 2026）\n+ 甾醇基因表达",
     "证伪：eri↑时甾醇不降", C_ORANGE),
    ("T3  QTL 共定位", "erA-1/erA-2 位点 vs 多糖 QTL\n（Gong 2020 遗传图谱）",
     "证伪：位点彼此独立", C_PURPLE),
    ("T4  湿实验 MPU", "拮抗者挑战 × LC-MS\n（erinacine + 麦角甾醇 + 生物量）",
     "证伪：防御无代价", C_GREEN),
]
y = 8.7
for title, desc, crit, col in tests:
    axC.add_patch(FancyBboxPatch((0.2, y-1.85), 9.5, 1.75, boxstyle="round,pad=0.05",
                                  fc="#FAFAFA", ec=col, lw=1.2, ls="--"))
    axC.text(0.45, y-0.15, title, fontsize=8, color=col, weight="bold", va="top")
    axC.text(0.45, y-0.72, desc, fontsize=6.8, color="#333", va="top")
    axC.text(0.45, y-1.35, crit, fontsize=6.8, color=C_RED, weight="bold", va="top")
    y -= 2.2
axC.text(5.0, -0.10, "任一证伪 → 否定 P2；P1 仅对多糖性状成立。",
         ha="center", fontsize=6.8, color=C_RED, weight="bold")

fig.suptitle("猴头菇碳通量重分配：数据驱动的可证伪机制",
             fontsize=12.5, weight="bold", y=0.975)
fig.text(0.5, 0.022,
         "实线 = 已观察（GSE165264，多糖突变株）；虚线 = 待检验预测（化学防御，未测定）。 "
         "由图 4 排序表选出（置换 p=0.0058）。不主张多糖产量等同于防御强度。",
         ha="center", fontsize=6.6, color="#444")

pdf = OUT / "fig_g5_mechanism_zh.pdf"; png = OUT / "fig_g5_mechanism_zh.png"
fig.savefig(pdf, format="pdf", bbox_inches="tight")
fig.savefig(png, format="png", dpi=300, bbox_inches="tight")
print("saved", pdf.name, png.name)
