#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fig 3 analysis: contig-level expression landscape from salmon quant.sf.
Requires 9 quant.sf files produced by fetch_and_quant.sh on the server.
Outputs: matrices/ (TPM matrix, DE summary) -> to be used by draw_fig3.py.
All in-figure text English. No R. Run on server after quant completes.
"""
import csv
from pathlib import Path
import numpy as np

BASE = Path("/home/wuyanching/biotools/fungal_rnaseq")
QUANT = BASE / "quant"
OUT = Path(__file__).resolve().parents[1] / "matrices"
OUT.mkdir(parents=True, exist_ok=True)

RUNS = [("SRR7791366","MK"),("SRR7791369","MK"),("SRR7791367","MK"),
        ("SRR7791371","DK"),("SRR7791370","DK"),("SRR7791368","DK"),
        ("SRR7791373","FB"),("SRR7791372","FB"),("SRR7791365","FB")]

# Load TPM per contig from salmon quant.sf (Name, Length, EffectiveLength, TPM, NumReads)
samples = {}
for acc, grp in RUNS:
    sf = QUANT / acc / "quant.sf"
    if not sf.exists():
        raise SystemExit(f"MISSING {sf} - fetch_and_quant.sh not finished")
    d = {}
    with sf.open() as f:
        r = csv.DictReader(f, delimiter="\t")
        for row in r:
            d[row["Name"]] = float(row["TPM"])
    samples[acc] = d
    print(f"{acc} ({grp}): {len(d)} contigs, sum TPM={sum(d.values()):.1f}")

contigs = sorted(set().union(*[set(d) for d in samples.values()]))
accs = [a for a,_ in RUNS]
groups = [g for _,g in RUNS]
M = np.array([[samples[a].get(c, 0.0) for a in accs] for c in contigs])  # contigs x samples

# log-transform for PCA/DE
L = np.log2(M + 1.0)

# --- PCA on samples (center contigs) ---
X = (L - L.mean(axis=1, keepdims=True)).T  # samples x contigs
U, S, Vt = np.linalg.svd(X, full_matrices=False)
pcs = U[:, :2] * S[:2]
var = (S**2 / (S**2).sum())[:2]
with (OUT / "pca_coordinates.tsv").open("w") as f:
    f.write("sample\tgroup\tPC1\tPC2\n")
    for i,(a,g) in enumerate(RUNS):
        f.write(f"{a}\t{g}\t{pcs[i,0]:.4f}\t{pcs[i,1]:.4f}\n")
print(f"PCA var explained: PC1={var[0]:.1%}, PC2={var[1]:.1%}")

# --- crude tissue contrast: FB vs mycelium (MK+DK), MK vs DK ---
def contrast(idx1, idx2, label):
    a, b = L[:, idx1], L[:, idx2]
    diff = a.mean(axis=1) - b.mean(axis=1)
    pooled = np.sqrt((a.var(axis=1, ddof=1) + b.var(axis=1, ddof=1)) / 2 + 1e-9)
    t = diff / pooled * np.sqrt(len(idx1))
    order = np.argsort(-np.abs(t))
    with (OUT / f"de_{label}.tsv").open("w") as f:
        f.write("contig\tlog2FC\tt_stat\tgroup1_mean_log\tgroup2_mean_log\n")
        for k in order[:200]:
            f.write(f"{contigs[k]}\t{diff[k]:.3f}\t{t[k]:.3f}\t{a[k].mean():.3f}\t{b[k].mean():.3f}\n")
    return diff, t, order

fb = [i for i,g in enumerate(groups) if g=="FB"]
my = [i for i,g in enumerate(groups) if g!="FB"]
mk = [i for i,g in enumerate(groups) if g=="MK"]
dk = [i for i,g in enumerate(groups) if g=="DK"]
contrast(fb, my, "FB_vs_mycelium")
contrast(mk, dk, "MK_vs_DK")

# --- full TPM matrix ---
with (OUT / "tpm_matrix.tsv").open("w") as f:
    f.write("contig\t" + "\t".join(accs) + "\tgroup_mean_FB\tgroup_mean_MK\tgroup_mean_DK\n")
    for i,c in enumerate(contigs):
        means = [M[i, [j for j,g in enumerate(groups) if g==t]].mean() for t in ("FB","MK","DK")]
        f.write(c + "\t" + "\t".join(f"{v:.3f}" for v in M[i]) + "\t" +
                "\t".join(f"{v:.3f}" for v in means) + "\n")

print(f"Wrote matrices: {len(contigs)} contigs x {len(accs)} samples -> {OUT}")
