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
# ===== Panel B: functional co-expression network (row layout, no label overlap) =====
axB = fig.add_subplot(gs[0,1]); axB.set_xlim(-1.05, 6); axB.set_ylim(0, 5.0); axB.axis("off")
axB.set_title("B  Functional co-expression network", fontsize=10.5, loc="left", weight="bold")
# four pathways as four horizontal rows; nodes evenly spaced along x
row_y = {"carbohydrate metabolism": 3.95, "ergosterol/sterol": 2.75,
         "RAS-cAMP-PKA": 1.55, "acetyl-CoA/fatty acid": 0.45}
pos = {}
for pw, y in row_y.items():
    nodes = net[net.pathway == pw].reset_index(drop=True)
    m = len(nodes)
    for i, r in nodes.iterrows():
        x = 0.95 + (4.7 * i / max(1, m - 1)) if m > 1 else 3.0
        pos[r.gene_id] = (x, y)
# edges within pathway: arcs above/below row to avoid covering nodes
for _, e in ed.iterrows():
    if e.source in pos and e.target in pos:
        x1, y1 = pos[e.source]; x2, y2 = pos[e.target]
        bend = 0.10 if (int(e.source[1:]) % 2 == 0) else -0.10
        axB.annotate("", xy=(x2, y2), xytext=(x1, y1),
                     arrowprops=dict(arrowstyle="-", color=PW_COLOR.get(e.pathway, C_GREY),
                                     lw=0.5, alpha=0.06 + 0.18*abs(e.r),
                                     connectionstyle=f"arc3,rad={bend}"))
# duplicate symbols disambiguated by gene ID suffix
sym_count = net.symbol.value_counts().to_dict()
for _, r in net.iterrows():
    x, y = pos[r.gene_id]
    sig = r.padj < 0.05
    axB.scatter([x], [y], s=(52 if sig else 26), c=PW_COLOR[r.pathway],
                edgecolor="white", lw=0.6, zorder=3)
    label = r.symbol if sym_count[r.symbol] == 1 else f"{r.symbol}-{r.gene_id[-3:]}"
    axB.text(x, y + 0.16, label, fontsize=6.0, ha="right", va="bottom",
             rotation=45, rotation_mode="anchor", color="#222", zorder=4)
# row labels at left margin
for pw, y in row_y.items():
    short_pw = {"carbohydrate metabolism":"Carbohydrate", "ergosterol/sterol":"Ergosterol",
                "RAS-cAMP-PKA":"RAS/cAMP", "acetyl-CoA/fatty acid":"Acetyl-CoA"}[pw]
    axB.text(-1.0, y + 0.32, short_pw, fontsize=7.5, color=PW_COLOR[pw],
             weight="bold", ha="left", va="center")
axB.text(2.5, 4.75, "Solid edges: Spearman |r| -- line alpha scales with |r|",
         fontsize=6.3, color=C_GREY, ha="center")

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
