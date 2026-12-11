"""
Fig 3 — Tissue-specific expression landscape of H. erinaceus secondary metabolism
Data: Chen et al. 2017, Scientific Reports 7:10151 (DOI 10.1038/s41598-017-10376-0)
All values transcribed from published Figure 1 and Tables 2-5. Zero fabrication.
Figure text = English (GR13). Okabe-Ito colorblind-safe palette. PDF + PNG 300 dpi (GR12).
"""
import csv
import statistics as st
from pathlib import Path
from collections import defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
RAW = ROOT / "raw_data"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

# Okabe-Ito
C_BLUE = "#0072B2"; C_ORANGE = "#E69F00"; C_GREEN = "#009E73"
C_PURPLE = "#CC79A7"; C_GREY = "#999999"; C_RED = "#D55E00"
SAMPLES = ["MK1","MK2","MK3","FB1","FB2","FB3","DK1","DK2","DK3"]
GROUPS = {"MK":["MK1","MK2","MK3"], "DK":["DK1","DK2","DK3"], "FB":["FB1","FB2","FB3"]}


def read_tsv(name):
    with (RAW / name).open(encoding="utf-8-sig") as f:
        return list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))


# ---------- load data ----------
raw_rel = list((ln for ln in (RAW / "chen2017_fig1_relationships.tsv").open(encoding="utf-8-sig") if not ln.startswith("#")))
# corr block: header = section,row,MK1..DK3
corr_lines = [ln for ln in raw_rel if ln.startswith("corr\t")]
import io
corr_reader = csv.DictReader(io.StringIO("section\trow\t" + "\t".join(SAMPLES) + "\n" + "".join(corr_lines)), delimiter="\t")
corr = {r["row"]: {s: float(r[s]) for s in SAMPLES} for r in corr_reader}
# venn block: header = section,set,count
venn_lines = [ln for ln in raw_rel if ln.startswith("venn\t")]
venn_reader = csv.DictReader(io.StringIO("section\tset\tcount\n" + "".join(venn_lines)), delimiter="\t")
venn = {r["set"]: int(r["count"]) for r in venn_reader}
bgc = read_tsv("chen2017_bgc_fpkm.tsv")

# sanity: symmetry + Venn consistency
for a in corr:
    for b in SAMPLES:
        assert abs(corr[a][b] - corr[b][a]) < 1e-9, f"asymmetric {a},{b}"
assert venn["all_three"] + venn["MK_only"] + venn["DK_only"] + venn["FB_only"] + \
       venn["MK_and_DK_only"] + venn["MK_and_FB_only"] + venn["DK_and_FB_only"] == venn["total_expressed"]

# ---------- compute ----------
def between(g1, g2):
    return [corr[a][b] for a in GROUPS[g1] for b in GROUPS[g2]]

cat = defaultdict(list)
for r in bgc:
    cat[r["category"]].append((r["gene_id"], float(r["log2_MK_FB"])))
order = ["Terpenoid_backbone", "Diterpenoid", "Sesquiterpenoid", "Polyketide_cluster"]
short = {"Terpenoid_backbone":"Terpenoid\nbackbone", "Diterpenoid":"Diterpenoid\n(erinacine)",
         "Sesquiterpenoid":"Sesquiterpenoid", "Polyketide_cluster":"Polyketide\ncluster"}

fig = plt.figure(figsize=(15.5, 5.6), facecolor="white")
gs = fig.add_gridspec(1, 3, width_ratios=[1.05, 0.85, 1.5], wspace=0.42, left=0.045, right=0.985, top=0.86, bottom=0.14)

# ===== Panel A: correlation matrix =====
axA = fig.add_subplot(gs[0, 0])
row_order = ["MK1","MK2","MK3","FB1","FB2","FB3","DK1","DK2","DK3"]
M = [[corr[r][c] for c in SAMPLES] for r in row_order]
im = axA.imshow(M, cmap="Blues", vmin=0.5, vmax=1.0, aspect="equal")
axA.set_xticks(range(9)); axA.set_xticklabels(SAMPLES, rotation=45, ha="right", fontsize=7)
axA.set_yticks(range(9)); axA.set_yticklabels(row_order, fontsize=7)
for i in range(9):
    for j in range(9):
        v = M[i][j]
        axA.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=5.6,
                 color="white" if v > 0.82 else "#222222")
for e in [3, 6]:
    axA.axhline(e - 0.5, color="white", lw=1.2); axA.axvline(e - 0.5, color="white", lw=1.2)
axA.set_title("A  Transcriptome correlation (9 samples)", fontsize=10.5, loc="left", weight="bold")
cb = fig.colorbar(im, ax=axA, fraction=0.046, pad=0.03)
cb.ax.tick_params(labelsize=7); cb.set_label("Pearson r (FPKM)", fontsize=7)
# bracket annotations of between-group means
mkdk = st.mean(between("MK","DK")); mkfb = st.mean(between("MK","FB")); dkfb = st.mean(between("DK","FB"))
axA.text(0.5, -0.20, f"MK–DK r={mkdk:.3f}  |  MK–FB r={mkfb:.3f}  |  DK–FB r={dkfb:.3f}",
         transform=axA.transAxes, ha="center", fontsize=7.5, color=C_RED, weight="bold")

# ===== Panel B: Venn (schematic proportional circles) =====
axB = fig.add_subplot(gs[0, 1]); axB.set_xlim(0, 1); axB.set_ylim(0, 1.08); axB.axis("off")
axB.set_title("B  Gene allocation (9,711 expressed)", fontsize=10.5, loc="left", weight="bold")
c1 = (0.36, 0.66, 0.19, C_BLUE); c2 = (0.62, 0.66, 0.19, C_PURPLE); c3 = (0.49, 0.40, 0.19, C_GREEN)
for x, y, r, col in [c1, c2, c3]:
    axB.add_patch(Circle((x, y), r, fc=col, ec="white", alpha=0.62, lw=1.5))
axB.text(0.24, 0.80, "MK", color=C_BLUE, fontsize=10, weight="bold", ha="center")
axB.text(0.78, 0.80, "FB", color=C_PURPLE, fontsize=10, weight="bold", ha="center")
axB.text(0.51, 0.26, "DK", color=C_GREEN, fontsize=10, weight="bold", ha="center")
axB.text(0.30, 0.66, str(venn["MK_only"]), fontsize=10, weight="bold", ha="center")
axB.text(0.72, 0.66, str(venn["FB_only"]), fontsize=10, weight="bold", ha="center")
axB.text(0.51, 0.30, str(venn["DK_only"]), fontsize=10, weight="bold", ha="center")
axB.text(0.51, 0.60, str(venn["all_three"]), fontsize=12, weight="bold", ha="center", color="#222")
axB.text(0.51, 0.74, str(venn["MK_and_FB_only"]), fontsize=8, ha="center")
axB.text(0.37, 0.47, str(venn["MK_and_DK_only"]), fontsize=8, ha="center", color="white")
axB.text(0.66, 0.47, str(venn["DK_and_FB_only"]), fontsize=8, ha="center", color="white")
axB.text(0.5, 0.02, "77.1% core shared  |  240 tissue-specific (MK 114 / DK 56 / FB 70)",
         transform=axB.transAxes, ha="center", fontsize=7, color=C_RED, weight="bold")

# ===== Panel C: BGC pathway tissue preference (the breakthrough panel) =====
axC = fig.add_subplot(gs[0, 2])
data = [ [v[1] for v in cat[k]] for k in order ]
bps = axC.boxplot(data, positions=range(1,5), widths=0.6, patch_artist=True,
                  showfliers=False, medianprops=dict(color="#222", lw=1.4))
for patch, col in zip(bps["boxes"], [C_BLUE, C_BLUE, C_GREEN, C_PURPLE]):
    patch.set_facecolor(col); patch.set_alpha(0.35)
for k, vals in enumerate(data, 1):
    axC.scatter([k]*len(vals), vals, s=14, color="#333", zorder=3, alpha=0.7)
    n_mk = sum(1 for v in vals if v > 1); n_fb = sum(1 for v in vals if v < -1)
    axC.text(k, 2.95, f"MK↑{n_mk}/FB↑{n_fb}", ha="center", fontsize=6.8, color=C_RED, weight="bold")
axC.axhline(0, color="#444", lw=0.8, ls="--")
axC.text(4.42, -0.35, "FB", fontsize=7, color=C_PURPLE, ha="center")
axC.text(4.42, 0.85, "MYC", fontsize=7, color=C_BLUE, ha="center")
axC.set_xticks(range(1,5)); axC.set_xticklabels([short[k] for k in order], fontsize=8)
axC.set_ylabel("log2(FPKM MK / FPKM FB)", fontsize=9)
axC.set_ylim(-4.6, 3.7)
axC.set_title("C  Secondary-metabolism BGC tissue preference", fontsize=10.5, loc="left", weight="bold")
axC.grid(axis="y", ls=":", alpha=0.4)
# highlight key genes
axC.annotate("Her1A2028 PKS\nlog2=-2.60 (FB 6x)", xy=(4, -2.60), xytext=(2.6, -3.9),
             fontsize=7, color=C_PURPLE,
             arrowprops=dict(arrowstyle="->", color=C_PURPLE, lw=1))
axC.annotate("Sesquiterpene synthases\nMK-biased (mean +0.45)", xy=(3, 0.68), xytext=(1.4, 2.35),
             fontsize=7, color=C_BLUE,
             arrowprops=dict(arrowstyle="->", color=C_BLUE, lw=1))

fig.suptitle("Tissue-specific expression landscape of Hericium erinaceus secondary metabolism",
             fontsize=12.5, weight="bold", y=0.98)
fig.text(0.5, 0.022,
         "Data: Chen et al. 2017 Sci Rep 7:10151 (Fig 1, Tables 2-5), re-visualized from published values; "
         "no new data. log2(MK/FB)>0 = mycelium-biased. Transcriptome re-analysis: MK/DK near-identical (r=0.917), FB distinct (r~0.58).",
         ha="center", fontsize=6.8, color="#444")

pdf = OUT / "fig_g3_express_gradient.pdf"
png = OUT / "fig_g3_express_gradient.png"
fig.savefig(pdf, format="pdf", bbox_inches="tight")
fig.savefig(png, format="png", dpi=300, bbox_inches="tight")
print("saved", pdf.name, png.name)
print(f"panel A means: MK-DK={mkdk:.3f} MK-FB={mkfb:.3f} DK-FB={dkfb:.3f}")
