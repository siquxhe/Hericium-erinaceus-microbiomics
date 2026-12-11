"""
Fig 4 — BGC regulatory network and mechanism ranking (English submission version)
Real computation from analyze_fig4.py on GSE165264 (Gong 2021, PMID 33676419).
Panels: A module-yield association; B functional co-expression network; C mechanism ranking.
Okabe-Ito palette, all figure text English, PDF (vector) + PNG 300 dpi.
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parent.parent
MAT = ROOT / "matrices"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

C_BLUE="#0072B2"; C_ORANGE="#E69F00"; C_GREEN="#009E73"; C_PURPLE="#CC79A7"; C_RED="#D55E00"; C_GREY="#999999"
PW_COLOR = {"ergosterol/sterol": C_PURPLE, "carbohydrate metabolism": C_BLUE,
            "RAS-cAMP-PKA": C_RED, "acetyl-CoA/fatty acid": C_ORANGE}

mt = pd.read_csv(MAT / "module_trait_association.tsv", sep="\t")
net = pd.read_csv(MAT / "functional_network_nodes.tsv", sep="\t")
ed = pd.read_csv(MAT / "functional_network_edges.tsv", sep="\t")
rank = pd.read_csv(MAT / "mechanism_ranking.tsv", sep="\t")
summary = json.loads((ROOT / "fig4_analysis_summary.json").read_text())

fig = plt.figure(figsize=(15.5, 5.6), facecolor="white")
gs = fig.add_gridspec(1, 3, width_ratios=[0.95, 1.25, 1.5], wspace=0.38, left=0.045, right=0.985, top=0.85, bottom=0.16)

# ===== Panel A: module-trait lollipop =====
axA = fig.add_subplot(gs[0,0])
mts = mt.sort_values("r_yield")
colors = [C_RED if p < 0.05 else C_GREY for p in mts.p_perm]
ypos = np.arange(len(mts))
axA.hlines(ypos, 0, mts.r_yield, color=colors, lw=2.2)
axA.scatter(mts.r_yield, ypos, s=70, c=colors, zorder=3)
axA.set_yticks(ypos); axA.set_yticklabels([f"{m} (n={n})" for m, n in zip(mts.module, mts.n_genes)], fontsize=8)
axA.axvline(0, color="#444", lw=0.8)
axA.set_xlabel("Pearson r (module eigengene vs polysaccharide yield)", fontsize=9)
axA.set_title("A  Co-expression modules vs yield", fontsize=10.5, loc="left", weight="bold")
axA.grid(axis="x", ls=":", alpha=0.4)
for yi, (_, r) in enumerate(mts.iterrows()):
    axA.text(r.r_yield + (0.03 if r.r_yield >= 0 else -0.03), yi,
             f"r={r.r_yield:.2f}{'*' if r.p_perm<0.05 else ''}",
             fontsize=6.8, va="center", ha="left" if r.r_yield >= 0 else "right", color="#333")
axA.text(0.5, -0.16, "* permutation p<0.05 (2000 perms)", transform=axA.transAxes, ha="center", fontsize=7, color=C_RED)

# ===== Panel B: functional co-expression network =====
axB = fig.add_subplot(gs[0,1]); axB.axis("off")
axB.set_title("B  Functional co-expression network", fontsize=10.5, loc="left", weight="bold")
# circular layout grouped by pathway
paths = list(PW_COLOR.keys())
pos = {}
for pw in paths:
    nodes = net[net.pathway == pw].reset_index(drop=True)
    base = paths.index(pw) * (2*np.pi/4) + 0.18
    span = 0.85
    for i, r in nodes.iterrows():
        ang = base + (i / max(1, len(nodes)-1)) * span if len(nodes)>1 else base
        rad = 1.0 - 0.12 * paths.index(pw)
        pos[r.gene_id] = (rad*np.cos(ang), rad*np.sin(ang))
# edges
for _, e in ed.iterrows():
    if e.source in pos and e.target in pos:
        x1, y1 = pos[e.source]; x2, y2 = pos[e.target]
        alpha = 0.05 + 0.25 * abs(e.r)
        axB.plot([x1,x2],[y1,y2], color=PW_COLOR.get(e.pathway, C_GREY), lw=0.5, alpha=alpha, zorder=1)
# nodes
for _, r in net.iterrows():
    x, y = pos[r.gene_id]
    sig = r.padj < 0.05
    size = 55 if sig else 25
    axB.scatter([x],[y], s=size, c=PW_COLOR[r.pathway], edgecolor="white", lw=0.6, zorder=3)
    axB.text(x*1.16, y*1.16, r.symbol, fontsize=6.3, ha="center", va="center", zorder=4)
# pathway legend
handles = [Line2D([0],[0], marker="o", color="w", markerfacecolor=c, markersize=8, label=p) for p,c in PW_COLOR.items()]
axB.legend(handles=handles, loc="lower center", ncol=2, frameon=False, fontsize=7, bbox_to_anchor=(0.5,-0.08))
axB.set_xlim(-1.45,1.45); axB.set_ylim(-1.35,1.35)

# ===== Panel C: mechanism ranking =====
axC = fig.add_subplot(gs[0,2])
top = rank.head(12).iloc[::-1]
ypos = np.arange(len(top))
cols = [PW_COLOR.get(p, C_GREY) for p in top.pathway]
axC.barh(ypos, top.score, color=cols, alpha=0.85, height=0.72)
axC.set_yticks(ypos)
axC.set_yticklabels([f"{s} ({p[:4]})" for s, p in zip(top.symbol, top.pathway)], fontsize=7.5)
axC.set_xlabel("Convergence score (|RNA log2FC| x |module r| + protein evidence)", fontsize=8.5)
axC.set_title("C  Cross-omics mechanism ranking", fontsize=10.5, loc="left", weight="bold")
axC.grid(axis="x", ls=":", alpha=0.4)
for yi, (_, r) in enumerate(top.iterrows()):
    ev = "3/3" if "module_high_corr" in str(r.evidence) and "protein_concordant" in str(r.evidence) else "2/3"
    axC.text(r.score + 0.03, yi, ev, fontsize=6.5, va="center", color="#444")
axC.text(0.5, -0.14, "3/3 = RNA DE + protein concordant + module |r|>0.8; full table → mechanism_ranking.tsv",
         transform=axC.transAxes, ha="center", fontsize=6.8, color=C_RED)

fig.suptitle("Regulatory modules and cross-omics mechanism ranking of high-polysaccharide Hericium erinaceus",
             fontsize=12.5, weight="bold", y=0.975)
fig.text(0.5, 0.025, f"Data: Gong et al. 2021 BMC Genomics 22:160 (GSE165264); real computation on 9 samples / "
         f"{summary['n_expressed']} expressed genes; 8 modules; {summary['n_de_significant']} DE genes; "
         f"{summary['n_protein_measured']} protein ratios. n=9 → WGCNA-style simplified (k-means modules + permutation p).",
         ha="center", fontsize=6.6, color="#444")

pdf = OUT / "fig_g4_regulatory_network.pdf"
png = OUT / "fig_g4_regulatory_network.png"
fig.savefig(pdf, format="pdf", bbox_inches="tight")
fig.savefig(png, format="png", dpi=300, bbox_inches="tight")
print("saved", pdf.name, png.name)
