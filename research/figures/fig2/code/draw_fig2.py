# -*- coding: utf-8 -*-
"""
Fig 2 — Tissue chemotype map.
Panel A: qualitative substrate composition (verified directions only).
Panel B: metabolite family distribution adapted from Khatib et al. 2025
         (GNPS raw data unavailable - see fig2_log.md; no fabricated fold-changes).
Panel C: constitutive vs inducible evidence matrix (ODT 2x2).
All in-figure text English. Okabe-Ito palette. Run: python code/draw_fig2.py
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
C_SKY, C_GREEN, C_GREY, C_LIGHT = "#56B4E9", "#009E73", "#999999", "#F2F2F2"
C_VERM, C_RED = "#D55E00", "#B2182B"

plt.rcParams.update({"font.family":"DejaVu Sans","font.size":8,"axes.unicode_minus":False})
fig = plt.figure(figsize=(17, 10.5))
gs = fig.add_gridspec(2, 2, width_ratios=[1.0, 1.05], height_ratios=[1, 1], hspace=0.42, wspace=0.28)
axA = fig.add_subplot(gs[0,0]); axB = fig.add_subplot(gs[0,1]); axC = fig.add_subplot(gs[1,:])

for ax in (axA, axB, axC):
    ax.axis("off")

def tag(ax, letter, title):
    ax.set_title(f"{letter}  {title}", loc="left", fontsize=10.5, fontweight="bold", pad=10)

# ================= Panel A: qualitative substrate composition =================
tag(axA, "A", "Substrate allocation across tissue types (qualitative)")
axA.set_xlim(0, 4); axA.set_ylim(0, 4.2)
cols = ["Structure\npolysaccharide", "Storage\npolysaccharide", "Protein"]
rows = ["Fruiting body", "Deep-culture\nmycelium", "Grain-substrate\nmycelium"]
levels = {"high":2, "present, varies with medium":1, "diluted by grain starch":0,
          "low":0, "high (glycogen-like alpha-glucan)":2, "very high (mostly from grain)":2,
          "medium":1, "high":2, "medium-high":1}
# manual matrix from verified qualitative directions in TSV
mat = [[2,0,1], [1,2,2], [0,2,1]]
color_for = {0:"#DEEBF7", 1:"#9ECAE1", 2:C_BLUE}
for i in range(3):
    for j in range(3):
        axA.add_patch(Rectangle((1.0+j*0.95, 3.0-i*0.85), 0.9, 0.7,
                       facecolor=color_for[mat[i][j]], edgecolor="white", lw=1.5))
        axA.text(1.45+j*0.95, 3.35-i*0.85, ["low","mid","high"][mat[i][j]],
                 ha="center", va="center", fontsize=7,
                 color="white" if mat[i][j]==2 else "#222")
for j,c in enumerate(cols):
    axA.text(1.45+j*0.95, 3.95, c, ha="center", va="center", fontsize=8, fontweight="bold")
for i,r in enumerate(rows):
    axA.text(0.92, 3.35-i*0.85, r, ha="right", va="center", fontsize=8, fontweight="bold")
axA.text(0.05, 0.25, "Directional evidence only; quantitative polysaccharide percentages\n"
         "from the source dialogue were NOT individually verified and are excluded.",
         ha="left", va="bottom", fontsize=6.8, color=C_RED, style="italic")
axA.text(0.05, 0.05, "Source: Chen 2017 (PMID 28860534); Tissue 2025 (PMC11969743)",
         ha="left", va="bottom", fontsize=6.5, color="#555")

# ================= Panel B: adapted from Khatib 2025 =================
tag(axB, "B", "Specialized metabolite families: FB vs mycelium (adapted)")
axB.set_xlim(0, 6); axB.set_ylim(0, 4.8)
axB.text(0.05, 4.45, "Adapted from Khatib et al. 2025, Metabolomics 21:58, "
         "DOI 10.1007/s11306-025-02257-9. GNPS feature tables unavailable (2022 job purged).",
         fontsize=6.8, color=C_RED, style="italic", ha="left", va="top")
# two columns: FB vs Mycelium
axB.text(1.85, 3.95, "Fruiting body", ha="center", fontsize=9.5, fontweight="bold", color=C_ORANGE)
axB.text(4.55, 3.95, "Mycelium (SMS)", ha="center", fontsize=9.5, fontweight="bold", color=C_BLUE)
items = [
    ("Hericenone derivatives", "FB", "5 (DEREP+) / 9 (SNAP-MS)", "up with OMSW"),
    ("Hericenone J analogs m/z 317.1745", "FB", "SNAP-MS", "up with OMSW"),
    ("Hericenones C/D/E, A", "FB", "1H-NMR confirmed", "n/a"),
    ("Erinacerins and analogs", "MY", "DEREP+ & SNAP-MS", "some up with OMSW"),
    ("Enniatin derivatives (toxic)", "FB", "SNAP-MS", "decreased at high OMSW"),
]
for k,(name,side,how,resp) in enumerate(items):
    y = 3.45 - k*0.58
    x = 1.85 if side=="FB" else 4.55
    col = C_ORANGE if side=="FB" else C_BLUE
    axB.add_patch(Rectangle((0.2, y-0.22), 5.6, 0.5, facecolor="#FAFAFA", edgecolor="#DDD", lw=0.8))
    axB.text(0.3, y, name, ha="left", va="center", fontsize=7.8, fontweight="bold", color=col)
    axB.text(3.0, y, how, ha="center", va="center", fontsize=7, color="#333")
    axB.text(5.35, y, resp, ha="right", va="center", fontsize=6.8, color=C_GREEN if "up" in resp else C_RED)
axB.text(0.2, 0.35, "No fold-change values are plotted: the source paper reports family-level\n"
         "distribution and direction of OMSW response, not extractable numeric abundances.",
         ha="left", va="bottom", fontsize=6.8, color=C_RED, style="italic")

# ================= Panel C: ODT 2x2 evidence matrix =================
tag(axC, "C", "Constitutive vs inducible defense evidence (ODT 2x2)")
axC.set_xlim(0, 10); axC.set_ylim(0, 4.3)
axC.text(3.2, 3.85, "Constitutive", ha="center", fontsize=9.5, fontweight="bold", color=C_ORANGE)
axC.text(7.4, 3.85, "Inducible", ha="center", fontsize=9.5, fontweight="bold", color=C_BLUE)
axC.text(0.9, 2.75, "Fruiting\nbody", ha="center", va="center", fontsize=9, fontweight="bold")
axC.text(0.9, 1.05, "Mycelium", ha="center", va="center", fontsize=9, fontweight="bold")
cells = {
 (0,0): ("Structural polymer allocation\nPKS cluster up-regulated\nPMID 28860534", C_LIGHT),
 (1,0): ("Storage polymers; terpenoid\nclusters up-regulated\nPMID 28860534", "#FFF3D6"),
 (0,1): ("Nontoxic pigment deters\n predators (aurofusarin)\nNat Commun 2019", "#E8F4F8"),
 (1,1): ("eri cluster induced by SA/ERG\nLaeA controls antibacterial traits\nPMID 42632391; 37162223", "#DCEEFA"),
}
for (r,c),(txt,fc) in cells.items():
    x = 2.0 + c*4.2; y = 2.75 if r==0 else 1.05
    axC.add_patch(Rectangle((x-1.9, y-0.7), 3.8, 1.4, facecolor=fc, edgecolor=C_GREY, lw=1))
    axC.text(x, y, txt, ha="center", va="center", fontsize=7.8, linespacing=1.4)
axC.text(0.3, 0.2, "Evidence: A = verified in peer-reviewed full text. No strength scores fabricated.",
         fontsize=6.8, color=C_RED, style="italic")

fig.suptitle("Hericium erinaceus: tissue chemotype map - substrate, metabolite families and defense mode",
             fontsize=13, fontweight="bold", y=0.995)
pdf = OUT/"fig_g2_chemotype.pdf"; png = OUT/"fig_g2_chemotype.png"
fig.savefig(pdf, format="pdf", bbox_inches="tight")
fig.savefig(png, format="png", dpi=300, bbox_inches="tight")
print("Saved:", pdf)
print("Saved:", png)
print(f"Provenance: substrate={len(sub)}, features={len(feat)}, ODT={len(odt)} raw_data rows")
