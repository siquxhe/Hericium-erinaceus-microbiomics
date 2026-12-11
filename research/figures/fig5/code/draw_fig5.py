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
axA.set_yticks(ypos); axA.set_yticklabels(["Carbohydrate\n(n=12)", "Sterol/acetyl-CoA\n(n=16)"], fontsize=9)
axA.axvline(0, color="#444", lw=0.8)
axA.set_xlim(-0.45, 0.75)
axA.set_xlabel("Mean log2(FPKM HEC / HEA)", fontsize=9)
axA.set_title("A  Observed carbon-flux divergence", fontsize=10.5, loc="left", weight="bold")
axA.grid(axis="x", ls=":", alpha=0.4)
# stats box inside axes, upper area
axA.text(0.98, 0.93,
         f"Δ={sel['difference']:+.3f}, p={sel['permutation_p']:.4f}\n(10k perm)\nHEC +47.45% polysaccharide",
         transform=axA.transAxes, ha="right", va="top", fontsize=6.8, color=C_RED, weight="bold",
         bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=C_RED, alpha=0.9))
# top converged genes as compact annotation in lower-left empty area
top = rank.head(5).iloc[::-1]
txt = "\n".join([f"{r.symbol} {r.log2FC_HEC_HEA:+.2f} (p{r.protein_ratio_HEC:.2f}x)" for _, r in top.iterrows()])
axA.text(0.02, 0.30, "Top (RNA+prot+module):\n" + txt, transform=axA.transAxes,
         ha="left", va="bottom", fontsize=6.3, color="#444", family="monospace",
         bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=C_GREY, alpha=0.85))

# ================= Panel B: falsifiable proposition =================
axB = fig.add_subplot(gs[0,1]); axB.set_xlim(0, 10); axB.set_ylim(0, 10); axB.axis("off")
axB.set_title("B  Falsifiable trade-off proposition", fontsize=10.5, loc="left", weight="bold")

def box(x, y, w, h, text, fc, ec, dashed=False, fs=7.2, tc="#222"):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04",
                       fc=fc, ec=ec, lw=1.4, ls="--" if dashed else "-")
    axB.add_patch(p)
    axB.text(x + w/2, y + h/2, text, ha="center", va="center", fontsize=fs, color=tc, weight="bold")

# OBSERVED (solid)
box(0.2, 7.6, 3.0, 1.3, "Acetyl-CoA → MVA\n(G6P shunting UP)", "#DDEBF4", C_BLUE, fs=7)
box(3.8, 7.6, 2.6, 1.3, "Ergosterol branch\nDOWN (obs.)", "#F4E3F0", C_PURPLE, fs=7)
box(7.0, 7.6, 2.8, 1.3, "Polysaccharide\nUP +47% (obs.)", "#DDEBF4", C_BLUE, fs=7)
axB.add_patch(FancyArrowPatch((3.2, 8.25), (3.8, 8.25), arrowstyle="->", color=C_GREY, lw=1.3))
axB.add_patch(FancyArrowPatch((3.2, 8.0), (7.0, 8.0), arrowstyle="->", color=C_BLUE, lw=1.6,
                               connectionstyle="arc3,rad=-0.25"))
axB.text(5.0, 9.15, "OBSERVED in GSE165264 (solid)", fontsize=7, color=C_BLUE, weight="bold", ha="center")

# PREDICTION (dashed) — the extrapolation to defense
box(3.8, 5.0, 2.6, 1.2, "GGPP pool\n(shared precursor)", "#FFF4E0", C_ORANGE, dashed=True, fs=7)
box(7.0, 5.0, 2.8, 1.2, "Erinacine / diterpene\ndefense (PREDICTED)", "#FFF4E0", C_ORANGE, dashed=True, fs=6.8)
axB.add_patch(FancyArrowPatch((5.1, 7.6), (5.1, 6.2), arrowstyle="->", color=C_ORANGE, lw=1.3,
                               ls="--", mutation_scale=12))
axB.add_patch(FancyArrowPatch((6.4, 5.6), (7.0, 5.6), arrowstyle="->", color=C_ORANGE, lw=1.3,
                               ls="--"))
axB.text(5.0, 6.45, "TESTABLE PREDICTION (dashed) — NOT measured", fontsize=6.8,
         color=C_RED, weight="bold", ha="center")

# Proposition box
box(0.3, 1.2, 9.4, 2.6,
    "PROPOSITION P1: Polysaccharide yield and ergosterol branch are linked by\n"
    "a carbon-flux trade-off. EXTRAPOLATION P2: if GGPP is the shared node,\n"
    "higher flux to polysaccharide/sterol should reduce diterpene (erinacine)\n"
    "defense — a prediction, not a result. Falsifier: erinacine unchanged or\n"
    "increased when sterol genes are down-regulated.",
    "#F7F7F7", C_GREY, fs=7.6)

# ================= Panel C: decisive tests =================
axC = fig.add_subplot(gs[0,2]); axC.set_xlim(0, 10); axC.set_ylim(0, 10); axC.axis("off")
axC.set_title("C  Decisive tests & falsification criteria", fontsize=10.5, loc="left", weight="bold")

tests = [
    ("T1  Natural variation", "15 strains: beta-glucan vs erinacine A\n(content, Foods 2024 panel)",
     "REFUTE if r ~ 0 (no trade-off)", C_BLUE),
    ("T2  Targeted perturbation", "SA/ERG elicitation (Microbiol Res 2026)\n+ sterol gene expression",
     "REFUTE if sterol not↓ when eri↑", C_ORANGE),
    ("T3  QTL co-localization", "erA-1/erA-2 loci vs polysaccharide QTL\n(Gong 2020 map)",
     "REFUTE if loci independent", C_PURPLE),
    ("T4  Wet-lab MPU", "Antagonist challenge × LC-MS\n(erinacine + ergosterol + biomass)",
     "REFUTE if defense not costed", C_GREEN),
]
y = 8.7
for title, desc, crit, col in tests:
    axC.add_patch(FancyBboxPatch((0.2, y-1.85), 9.5, 1.75, boxstyle="round,pad=0.05",
                                  fc="#FAFAFA", ec=col, lw=1.2, ls="--"))
    axC.text(0.45, y-0.15, title, fontsize=8, color=col, weight="bold", va="top")
    axC.text(0.45, y-0.72, desc, fontsize=6.8, color="#333", va="top")
    axC.text(0.45, y-1.35, crit, fontsize=6.8, color=C_RED, weight="bold", va="top")
    y -= 2.2
axC.text(5.0, -0.10, "Any single REFUTE → reject P2; P1 retained only for polysaccharide trait.",
         ha="center", fontsize=6.8, color=C_RED, weight="bold")

fig.suptitle("Carbon-flux reallocation: a data-driven, falsifiable mechanism for Hericium erinaceus",
             fontsize=12.5, weight="bold", y=0.975)
fig.text(0.5, 0.022,
         "Solid = observed (GSE165264, polysaccharide mutants); dashed = testable prediction (chemical defense, not measured). "
         "Selected from Fig 4 ranking by permutation p=0.0058. No claim that polysaccharide yield equals defense strength.",
         ha="center", fontsize=6.6, color="#444")

pdf = OUT / "fig_g5_mechanism.pdf"; png = OUT / "fig_g5_mechanism.png"
fig.savefig(pdf, format="pdf", bbox_inches="tight")
fig.savefig(png, format="png", dpi=300, bbox_inches="tight")
print("saved", pdf.name, png.name)
