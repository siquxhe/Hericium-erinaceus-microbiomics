# -*- coding: utf-8 -*-
"""
Fig 1 — Chinese reading version (中文解读版).
Same layout and verified data backbone as draw_fig1.py; text layer in Chinese.
The English version remains the submission figure; this is for reading/teaching only.
Run: python code/draw_fig1_zh.py
"""
from pathlib import Path
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "raw_data" / "fig1_nodes.tsv"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

with RAW.open(encoding="utf-8") as f:
    nodes = list(csv.DictReader(f, delimiter="\t"))
assert len(nodes) >= 15 and all(r["verified"] == "yes" for r in nodes)

C_ORANGE, C_BLUE, C_SKY = "#E69F00", "#0072B2", "#56B4E9"
C_GREEN, C_VERM, C_PURPLE = "#009E73", "#D55E00", "#CC79A7"
C_GREY, C_LIGHT = "#999999", "#F2F2F2"

plt.rcParams.update({
    "font.family": "Microsoft YaHei",
    "font.size": 9,
    "axes.linewidth": 0.8,
    "axes.unicode_minus": False,
})

fig = plt.figure(figsize=(18, 12.5))
gs = fig.add_gridspec(3, 1, height_ratios=[1.12, 1.12, 0.86], hspace=0.32)
axA = fig.add_subplot(gs[0]); axB = fig.add_subplot(gs[1]); axC = fig.add_subplot(gs[2])
for ax in (axA, axB, axC):
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")


def box(ax, x, y, w, h, title, lines, fc, ec=C_GREY, title_size=9.2, line_size=6.8):
    ax.add_patch(FancyBboxPatch((x - w/2, y - h/2), w, h,
        boxstyle="round,pad=0.006,rounding_size=0.012",
        linewidth=0.9, edgecolor=ec, facecolor=fc, zorder=2))
    ax.text(x, y + h/2 - 0.05, title, ha="center", va="top",
            fontsize=title_size, fontweight="bold", color="#111111", zorder=3)
    if lines:
        ax.text(x, y + h/2 - 0.14, "\n".join(lines), ha="center", va="top",
                fontsize=line_size, color="#333333", linespacing=1.28, zorder=3)


def arrow(ax, x1, y1, x2, y2, color=C_GREY, lw=1.25, ls="-", rad=0.0):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
        mutation_scale=11, linewidth=lw, linestyle=ls, color=color,
        connectionstyle=f"arc3,rad={rad}", zorder=1))


def panel_tag(ax, tag, title):
    ax.text(0.005, 0.97, tag, ha="left", va="top", fontsize=12,
            fontweight="bold", color=C_VERM)
    ax.text(0.045, 0.97, title, ha="left", va="top", fontsize=10.5,
            fontweight="bold", color="#222222")


# ---------- A 问题转化链 ----------
panel_tag(axA, "A", "从科普叙事到可证伪命题")
xs = [0.17, 0.50, 0.83]
y_top, y_bot = 0.63, 0.20
wA, hA = 0.285, 0.34
A_nodes = [
    (0,0,"科普叙事\n『7 天改善菌群』",["数据：微信推文 1.pdf","方法：主张—证据逐条核查"],C_LIGHT,C_GREY),
    (1,0,"证据核查\n13 人无对照试点",["数据：PMID 33800983；NCT07405957","方法：设计评价；洗脱期信号检查"],C_SKY,C_BLUE),
    (2,0,"归因拆解\n类别效应而非物种特异",["数据：PMID 33800983/38890878/42632391","方法：底物—物种效应分解"],C_SKY,C_BLUE),
    (2,1,"变量重构\n底物 × 结构 × 剂量 × 宿主",["数据：PRJNA361340；SRP109925","方法：细胞壁通路注释"],C_ORANGE,C_VERM),
    (1,1,"生活史问题\n分配、诱导、代价、群落",["数据：文献库 F55716AB（24 条）","方法：最优防御理论映射"],C_ORANGE,C_VERM),
    (0,1,"三个可证伪命题\nH1 / H2 / H3",["数据：以上全部","方法：命题形式化"],C_GREEN,C_GREEN),
]
pos = {}
for col,row,title,lines,fc,ec in A_nodes:
    x,y = xs[col], (y_top if row==0 else y_bot)
    pos[(col,row)] = (x,y)
    box(axA,x,y,wA,hA,title,lines,fc,ec,title_size=8.8,line_size=6.6)
arrow(axA, xs[0]+wA/2-0.005, y_top, xs[1]-wA/2+0.005, y_top, C_BLUE)
arrow(axA, xs[1]+wA/2-0.005, y_top, xs[2]-wA/2+0.005, y_top, C_BLUE)
arrow(axA, xs[2], y_top-hA/2-0.005, xs[2], y_bot+hA/2+0.005, C_VERM)
arrow(axA, xs[2]-wA/2+0.005, y_bot, xs[1]+wA/2-0.005, y_bot, C_VERM)
arrow(axA, xs[1]-wA/2+0.005, y_bot, xs[0]+wA/2-0.005, y_bot, C_GREEN)
for i,(col,row) in enumerate([(0,0),(1,0),(2,0),(2,1),(1,1),(0,1)]):
    x,y = pos[(col,row)]
    axA.text(x-wA/2-0.012, y+hA/2-0.012, str(i+1), ha="right", va="top",
             fontsize=8.5, fontweight="bold", color=C_VERM, zorder=4)

# ---------- B 双线设计 ----------
panel_tag(axB, "B", "公共组学计算主线与湿实验线并行")
wB,hB = 0.175,0.30
y_up,y_dn = 0.70,0.20
up_x = [0.10,0.30,0.50,0.70,0.90]
up_nodes = [
    ("基因组底座",["PRJNA361340；PRJEB65377","方法：BUSCO；antiSMASH 9"],C_SKY,C_BLUE),
    ("组织转录组轴",["SRP109925；PRJNA503307","方法：STAR；pyDESeq2"],C_SKY,C_BLUE),
    ("公共代谢组层",["MSV000090919/090920","方法：GNPS FBMN；ClassyFire"],C_SKY,C_BLUE),
    ("扰动多组学",["GSE165264；PRJNA693840","方法：WGCNA；蛋白组整合"],C_SKY,C_BLUE),
    ("计算主线",["Fig 1–5","方法：跨组学收敛排序"],C_ORANGE,C_VERM),
]
for x,(t,l,fc,ec) in zip(up_x,up_nodes):
    box(axB,x,y_up,wB,hB,t,l,fc,ec,title_size=8.6,line_size=6.6)
for i in range(4):
    arrow(axB,up_x[i]+wB/2-0.003,y_up,up_x[i+1]-wB/2+0.003,y_up,C_BLUE)

box(axB,0.10,y_dn,0.175,hB,"湿实验线 MPU",
    ["5–10 株 × 3 组织 × 2–3 拮抗者","周期 4–6 个月","方法：LC-MS/MS；qPCR"],C_GREEN,C_GREEN,
    title_size=8.6,line_size=6.6)
iface_x=[0.37,0.60,0.83]
ifaces=[("接口 1","化学图谱回填 → Fig 2"),("接口 2","共培养 RNA-seq → Fig 3/4"),("接口 3","基因型分型 → Fig 4C")]
for x,(t,l) in zip(iface_x,ifaces):
    box(axB,x,y_dn,0.19,hB,t,["数据：MPU 样本","方法："+l],C_LIGHT,C_PURPLE,title_size=8.6,line_size=6.6)
arrow(axB,0.10+0.175/2-0.003,y_dn,iface_x[0]-0.19/2+0.003,y_dn,C_GREEN)
arrow(axB,iface_x[0]+0.19/2-0.003,y_dn,iface_x[1]-0.19/2+0.003,y_dn,C_GREEN)
arrow(axB,iface_x[1]+0.19/2-0.003,y_dn,iface_x[2]-0.19/2+0.003,y_dn,C_GREEN)
arrow(axB,iface_x[0],y_dn+hB/2+0.005,0.50,y_up-hB/2-0.005,C_PURPLE,ls="--",rad=-0.12)
arrow(axB,iface_x[1],y_dn+hB/2+0.005,0.30,y_up-hB/2-0.005,C_PURPLE,ls="--",rad=-0.05)
arrow(axB,iface_x[2],y_dn+hB/2+0.005,0.70,y_up-hB/2-0.005,C_PURPLE,ls="--",rad=0.05)

# ---------- C 因果链 ----------
panel_tag(axC, "C", "固定因果链与图集路线")
wc,hc=0.215,0.50
cx=[0.12,0.375,0.63,0.885]
cy=0.47
c_nodes=[
    ("表型","Fig 2",["组织化学型分化","数据：MSV000090919/090920","方法：LC-MS/MS 特征分析"],C_ORANGE,C_VERM),
    ("差异梯度","Fig 3",["底物与 BGC 表达梯度","数据：SRP109925","方法：pyDESeq2；CAZy/antiSMASH"],C_SKY,C_BLUE),
    ("调控网络","Fig 4",["BGC 调控模块","数据：GSE165264","方法：WGCNA；TF 网络"],C_SKY,C_BLUE),
    ("机制与靶点","Fig 5（待定）",["可证伪机制","数据：Fig 4 排序表","方法：数据驱动选定"],C_LIGHT,C_GREY),
]
for x,(t,ft,lines,fc,ec) in zip(cx,c_nodes):
    box(axC,x,cy,wc,hc,f"{t}  |  {ft}",lines,fc,ec,title_size=9.0,line_size=6.8)
for i in range(3):
    arrow(axC,cx[i]+wc/2-0.004,cy,cx[i+1]-wc/2+0.004,cy,C_VERM,lw=1.4)
axC.text(0.505,cy-hc/2-0.105,"输出：candidate_genes.tsv  →  Fig 4",ha="center",fontsize=7.0,color=C_BLUE)
axC.text(0.76,cy-hc/2-0.105,"输出：mechanism_ranking.tsv  →  Fig 5",ha="center",fontsize=7.0,color=C_BLUE)

fig.suptitle("猴头菇组织分辨防御图谱 —— 研究逻辑与数据景观", fontsize=14, fontweight="bold", y=0.995)

pdf=OUT/"fig_g1_logic_zh.pdf"
png=OUT/"fig_g1_logic_zh.png"
fig.savefig(pdf,format="pdf",bbox_inches="tight")
fig.savefig(png,format="png",dpi=300,bbox_inches="tight")
print("Saved:",pdf)
print("Saved:",png)
print(f"Provenance: {len(nodes)} verified data sources (same raw_data as English version)")
