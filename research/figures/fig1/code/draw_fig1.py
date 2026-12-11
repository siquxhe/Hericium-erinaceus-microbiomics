# -*- coding: utf-8 -*-
"""
Fig 1 — Study logic and data landscape flowchart.
Reproduces output/fig_g1_logic.pdf and .png from raw_data/fig1_nodes.tsv.
All in-figure text is English (GR13). Okabe-Ito colorblind-safe palette.
Run: python code/draw_fig1.py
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

# --- provenance check: nodes listed in TSV are the verified data backbone ---
with RAW.open(encoding="utf-8") as f:
    nodes = list(csv.DictReader(f, delimiter="\t"))
assert len(nodes) >= 15, "raw_data/fig1_nodes.tsv incomplete"
assert all(r["verified"] == "yes" for r in nodes), "unverified data source in raw_data"

# Okabe-Ito colorblind-safe palette
C_ORANGE = "#E69F00"   # fruiting body
C_BLUE   = "#0072B2"   # mycelium
C_SKY    = "#56B4E9"
C_GREEN  = "#009E73"   # interfaces / wet-lab
C_VERM   = "#D55E00"
C_PURPLE = "#CC79A7"
C_GREY   = "#999999"
C_LIGHT  = "#F2F2F2"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8,
    "axes.linewidth": 0.8,
})

fig = plt.figure(figsize=(18, 12.5))
gs = fig.add_gridspec(3, 1, height_ratios=[1.12, 1.12, 0.86], hspace=0.32)
axA = fig.add_subplot(gs[0]); axB = fig.add_subplot(gs[1]); axC = fig.add_subplot(gs[2])
for ax in (axA, axB, axC):
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")


def box(ax, x, y, w, h, title, lines, fc, ec=C_GREY, tc="#111111", title_size=8.6, line_size=6.3):
    """Draw a rounded node with title and small Datasets/Methods lines."""
    patch = FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                           boxstyle="round,pad=0.006,rounding_size=0.012",
                           linewidth=0.9, edgecolor=ec, facecolor=fc, zorder=2)
    ax.add_patch(patch)
    ax.text(x, y + h / 2 - 0.048, title, ha="center", va="top",
            fontsize=title_size, fontweight="bold", color=tc, zorder=3)
    if lines:
        ax.text(x, y + h / 2 - 0.135, "\n".join(lines), ha="center", va="top",
                fontsize=line_size, color="#333333", linespacing=1.25, zorder=3)


def arrow(ax, x1, y1, x2, y2, color=C_GREY, style="-|>", lw=1.25, ls="-", rad=0.0):
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=11,
                        linewidth=lw, linestyle=ls, color=color,
                        connectionstyle=f"arc3,rad={rad}", zorder=1)
    ax.add_patch(a)


def panel_tag(ax, tag, title):
    ax.text(0.005, 0.97, tag, ha="left", va="top", fontsize=12,
            fontweight="bold", color=C_VERM)
    ax.text(0.045, 0.97, title, ha="left", va="top", fontsize=10,
            fontweight="bold", color="#222222")


# ============================ Panel A: problem-to-question lineage ============================
panel_tag(axA, "A", "From community claim to falsifiable hypotheses")

xs = [0.17, 0.50, 0.83]
y_top, y_bot = 0.63, 0.20
wA, hA = 0.285, 0.34

A_nodes = [
    (0, 0, "Community claim\n'7-day gut flora shift'",
     ["Data: WeChat article 1.pdf", "Method: claim-to-evidence audit"], C_LIGHT, C_GREY),
    (1, 0, "Evidence audit\nuncontrolled 13-subject pilot",
     ["Data: PMID 33800983; NCT07405957", "Method: design appraisal; washout check"], C_SKY, C_BLUE),
    (2, 0, "Attribution\ncategory effect, not species",
     ["Data: PMID 33800983/38890878/42632391", "Method: substrate-vs-species decomposition"], C_SKY, C_BLUE),
    (2, 1, "Variable reconstruction\nsubstrate x structure x dose x host",
     ["Data: PRJNA361340; SRP109925", "Method: cell-wall pathway annotation"], C_ORANGE, C_VERM),
    (1, 1, "Life-history framing\nallocation, induction, cost, community",
     ["Data: library F55716AB (24 items)", "Method: optimal defense theory mapping"], C_ORANGE, C_VERM),
    (0, 1, "Three falsifiable\nhypotheses H1-H3",
     ["Data: all above", "Method: hypothesis formalization"], C_GREEN, C_GREEN),
]
pos = {}
for col, row, title, lines, fc, ec in A_nodes:
    x = xs[col]; y = y_top if row == 0 else y_bot
    pos[(col, row)] = (x, y)
    box(axA, x, y, wA, hA, title, lines, fc, ec, title_size=8.2, line_size=6.0)

arrow(axA, xs[0] + wA/2 - 0.005, y_top, xs[1] - wA/2 + 0.005, y_top, C_BLUE)
arrow(axA, xs[1] + wA/2 - 0.005, y_top, xs[2] - wA/2 + 0.005, y_top, C_BLUE)
arrow(axA, xs[2], y_top - hA/2 - 0.005, xs[2], y_bot + hA/2 + 0.005, C_VERM)
arrow(axA, xs[2] - wA/2 + 0.005, y_bot, xs[1] + wA/2 - 0.005, y_bot, C_VERM)
arrow(axA, xs[1] - wA/2 + 0.005, y_bot, xs[0] + wA/2 - 0.005, y_bot, C_GREEN)


# ============================ Panel B: data landscape & dual-track ============================
panel_tag(axB, "B", "Public-omics computation track and wet-lab MPU run in parallel")

wB, hB = 0.175, 0.30
y_up, y_dn = 0.70, 0.20
up_x = [0.10, 0.30, 0.50, 0.70, 0.90]
up_nodes = [
    ("Genome backbone", ["PRJNA361340; PRJEB65377", "Method: BUSCO; antiSMASH 9"], C_SKY, C_BLUE),
    ("Tissue transcriptome", ["SRP109925; PRJNA503307", "Method: STAR; pyDESeq2"], C_SKY, C_BLUE),
    ("Public metabolome", ["MSV000090919/090920", "Method: GNPS FBMN; ClassyFire"], C_SKY, C_BLUE),
    ("Perturbation omics", ["GSE165264; PRJNA693840", "Method: WGCNA; proteomics"], C_SKY, C_BLUE),
    ("Computational track", ["Fig 1-5", "Method: cross-omics ranking"], C_ORANGE, C_VERM),
]
for x, (t, l, fc, ec) in zip(up_x, up_nodes):
    box(axB, x, y_up, wB, hB, t, l, fc, ec, title_size=8.0, line_size=6.0)
for i in range(4):
    arrow(axB, up_x[i] + wB/2 - 0.003, y_up, up_x[i+1] - wB/2 + 0.003, y_up, C_BLUE)

# wet-lab track
box(axB, 0.10, y_dn, 0.175, hB, "Wet-lab MPU",
    ["5-10 strains x 3 tissues", "x 2-3 antagonists; 4-6 mo", "Method: LC-MS/MS; qPCR"], C_GREEN, C_GREEN,
    title_size=8.0, line_size=6.0)
iface_x = [0.37, 0.60, 0.83]
ifaces = [
    ("Interface 1", "chemotype -> Fig 2", C_PURPLE),
    ("Interface 2", "co-culture RNA-seq -> Fig 3/4", C_PURPLE),
    ("Interface 3", "genotyping -> Fig 4C", C_PURPLE),
]
for x, (t, l, ec) in zip(iface_x, ifaces):
    box(axB, x, y_dn, 0.19, hB, t, ["Data: MPU samples", "Method: " + l], C_LIGHT, ec,
        title_size=8.0, line_size=6.0)
arrow(axB, 0.10 + 0.175/2 - 0.003, y_dn, iface_x[0] - 0.19/2 + 0.003, y_dn, C_GREEN)
arrow(axB, iface_x[0] + 0.19/2 - 0.003, y_dn, iface_x[1] - 0.19/2 + 0.003, y_dn, C_GREEN)
arrow(axB, iface_x[1] + 0.19/2 - 0.003, y_dn, iface_x[2] - 0.19/2 + 0.003, y_dn, C_GREEN)
# three vertical interface links (wet-lab -> computation)
arrow(axB, iface_x[0], y_dn + hB/2 + 0.005, 0.50, y_up - hB/2 - 0.005, C_PURPLE, ls="--", rad=-0.12)
arrow(axB, iface_x[1], y_dn + hB/2 + 0.005, 0.30, y_up - hB/2 - 0.005, C_PURPLE, ls="--", rad=-0.05)
arrow(axB, iface_x[2], y_dn + hB/2 + 0.005, 0.70, y_up - hB/2 - 0.005, C_PURPLE, ls="--", rad=0.05)


# ============================ Panel C: causal chain & roadmap ============================
panel_tag(axC, "C", "Fixed causal chain and figure roadmap")

wc, hc = 0.215, 0.50
cx = [0.12, 0.375, 0.63, 0.885]
cy = 0.47
c_nodes = [
    ("Phenotype", "Fig 2", ["Tissue chemotype divergence", "Data: MSV000090919/090920", "Method: LC-MS/MS"], C_ORANGE, C_VERM),
    ("Gradient", "Fig 3", ["Substrate & BGC expression", "Data: SRP109925", "Method: pyDESeq2; CAZy"], C_SKY, C_BLUE),
    ("Network", "Fig 4", ["BGC regulatory module", "Data: GSE165264", "Method: WGCNA; TF network"], C_SKY, C_BLUE),
    ("Mechanism", "Fig 5 (TBD)", ["Falsifiable target", "Data: Fig 4 ranking table", "Method: data-driven selection"], C_LIGHT, C_GREY),
]
for x, (t, figtag, lines, fc, ec) in zip(cx, c_nodes):
    box(axC, x, cy, wc, hc, f"{t}  |  {figtag}", lines, fc, ec, title_size=8.4, line_size=6.2)
for i in range(3):
    arrow(axC, cx[i] + wc/2 - 0.004, cy, cx[i+1] - wc/2 + 0.004, cy, C_VERM, lw=1.4)
# explicit data-chain outputs
axC.text(0.505, cy - hc/2 - 0.105, "output: candidate_genes.tsv  ->  Fig 4", ha="center", fontsize=6.6, color=C_BLUE)
axC.text(0.76, cy - hc/2 - 0.105, "output: mechanism_ranking.tsv  ->  Fig 5", ha="center", fontsize=6.6, color=C_BLUE)
# step numbers make the snake reading order unambiguous
for col, row in pos.keys():
    pass
for i, (col, row) in enumerate([(0,0),(1,0),(2,0),(2,1),(1,1),(0,1)]):
    x, y = pos[(col, row)]
    axA.text(x - wA/2 - 0.012, y + hA/2 - 0.012, str(i+1), ha="right", va="top",
             fontsize=8, fontweight="bold", color=C_VERM, zorder=4)

fig.suptitle("Hericium erinaceus: tissue-resolved defense atlas - study logic and data landscape",
             fontsize=13, fontweight="bold", y=0.995)

pdf = OUT / "fig_g1_logic.pdf"
png = OUT / "fig_g1_logic.png"
fig.savefig(pdf, format="pdf", bbox_inches="tight")
fig.savefig(png, format="png", dpi=300, bbox_inches="tight")
print("Saved:", pdf)
print("Saved:", png)
print(f"Provenance: {len(nodes)} verified data sources from {RAW.name}")
