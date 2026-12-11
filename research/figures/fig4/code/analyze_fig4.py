"""
Fig 4 — BGC regulatory network and mechanism ranking
Real computation on GSE165264 FPKM matrix (9 samples, 11267 genes).
Data: Gong et al. 2021 BMC Genomics 22:160 (PMID 33676419), GEO GSE165264.
Pure numpy/pandas — no scipy/statsmodels/networkx (not installed). All stats hand-implemented.
Outputs matrices/*.tsv consumed by draw_fig4.py.
"""
import gzip, json
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "raw_data"
MAT = ROOT / "matrices"
MAT.mkdir(exist_ok=True)
rng = np.random.default_rng(20261211)

# ---------- load ----------
with gzip.open(RAW / "GSE165264_fpkm.txt.gz", "rt") as f:
    df = pd.read_csv(f, sep="\t", index_col=0)
print(f"FPKM: {df.shape[0]} genes x {df.shape[1]} samples")
assert list(df.columns) == ["HEA1","HEA2","HEA3","HEB1","HEB2","HEB3","HEC1","HEC2","HEC3"]

idmap = {}
with (RAW / "gong2021_idmap.tsv").open(encoding="utf-8") as f:
    for line in f:
        if line.startswith("#"): continue
        pid, syms = line.rstrip("\n").split("\t")
        idmap[pid] = syms.split(";")[0]

# protein ratios (symbol -> dict group->ratio)
protein = {}
with (RAW / "gong2021_protein_ratios.tsv").open(encoding="utf-8") as f:
    for line in f:
        if line.startswith("#"): continue
        pid, sym, ratio, group = line.rstrip("\n").split("\t")
        protein.setdefault(sym, {})[group] = float(ratio)

# ---------- traits ----------
trait_map = {"HEA":0.0, "HEB":23.25, "HEC":47.45}  # Gong 2021 abstract
trait = np.array([trait_map[c[:3]] for c in df.columns])

# ---------- filter / log ----------
expr = (df > 1).sum(axis=1) >= 3
X = df[expr]
L = np.log2(X + 1)
print(f"expressed genes: {X.shape[0]}")

# ---------- helpers: pearson & spearman (pure numpy) ----------
import math

def pearson(a, b):
    a = np.asarray(a, float); b = np.asarray(b, float)
    if np.std(a) == 0 or np.std(b) == 0: return 0.0
    return float(np.corrcoef(a, b)[0, 1])

def rankdata(a):
    a = np.asarray(a, float)
    order = np.argsort(a, kind="stable")
    ranks = np.empty(len(a), dtype=float)
    ranks[order] = np.arange(1, len(a) + 1, dtype=float)
    vals = a[order]; i = 0
    while i < len(vals):
        j = i
        while j < len(vals) and vals[j] == vals[i]:
            j += 1
        if j - i > 1:
            ranks[order[i:j]] = (i + 1 + j) / 2.0
        i = j
    return ranks

def ttest_ind_1d(a, b):
    # Welch t-test; p via normal approximation (documented in fig4_log.md)
    na, nb = len(a), len(b)
    va, vb = a.var(ddof=1), b.var(ddof=1)
    se2 = va / na + vb / nb
    if se2 == 0: return 0.0, 1.0
    t = (a.mean() - b.mean()) / np.sqrt(se2)
    p = 2 * (1 - 0.5 * (1 + math.erf(abs(t) / np.sqrt(2))))
    return float(t), float(p)

def bh(pvals):
    p = np.asarray(pvals, float); n = len(p)
    order = np.argsort(p)
    q = np.empty(n)
    prev = 1.0
    for rank_i, idx in enumerate(order[::-1]):
        i = n - rank_i
        prev = min(prev, p[idx] * n / i)
        q[idx] = prev
    return q

# ---------- Panel A: gene modules via k-means on top-variable genes ----------
top = L.var(axis=1).nlargest(2000)
Lt = L.loc[top.index]
Z = Lt.sub(Lt.mean(axis=1), axis=0).div(Lt.std(axis=1).replace(0, np.nan), axis=0).fillna(0)
# PCA to 5 dims for clustering (pure numpy SVD)
U, S, Vt = np.linalg.svd(Z.values - Z.values.mean(axis=0), full_matrices=False)
scores = U[:, :5] * S[:5]
# k-means (k=8, 20 restarts, best inertia)
best = None
for _ in range(20):
    cent = scores[rng.choice(len(scores), 8, replace=False)].copy()
    for _ in range(60):
        d = ((scores[:, None, :] - cent[None, :, :])**2).sum(axis=2)
        lab = d.argmin(axis=1)
        newc = np.array([scores[lab==k].mean(axis=0) if (lab==k).any() else cent[k] for k in range(8)])
        if np.allclose(newc, cent): break
        cent = newc
    inertia = ((scores - cent[lab])**2).sum()
    if best is None or inertia < best[0]: best = (inertia, lab)
clusters = best[1]
print(f"modules: {len(set(clusters))}, sizes: {dict(pd.Series(clusters).value_counts().sort_index())}")

# module-trait association
module_trait = []
for c in sorted(set(clusters)):
    genes = Lt.index[clusters == c]
    sub = Z.loc[genes]
    eig = sub.mean(axis=0).values  # module eigengene approximation
    r = pearson(eig, trait)
    # p via permutation (n=9 -> 10000 perms)
    perm = np.array([pearson(eig, rng.permutation(trait)) for _ in range(2000)])
    p = float((np.abs(perm) >= abs(r)).mean())
    module_trait.append({"module": f"M{c+1}", "n_genes": len(genes), "r_yield": r, "p_perm": p,
                         "mean_HEA": float(X.loc[genes, ["HEA1","HEA2","HEA3"]].values.mean()),
                         "mean_HEC": float(X.loc[genes, ["HEC1","HEC2","HEC3"]].values.mean())})
mt = pd.DataFrame(module_trait).sort_values("r_yield", ascending=False)
mt.to_csv(MAT / "module_trait_association.tsv", sep="\t", index=False, float_format="%.4f")
print("\n=== Module-trait association ===")
print(mt.to_string(index=False))

# ---------- DE: HEC vs HEA ----------
hea = np.log2(df[["HEA1","HEA2","HEA3"]].values + 1)
hec = np.log2(df[["HEC1","HEC2","HEC3"]].values + 1)
heb = np.log2(df[["HEB1","HEB2","HEB3"]].values + 1)
lfc = hec.mean(axis=1) - hea.mean(axis=1)
lfc_heb = heb.mean(axis=1) - hea.mean(axis=1)
pvals = np.array([ttest_ind_1d(hec[i], hea[i])[1] for i in range(len(df))])
qvals = bh(np.nan_to_num(pvals, nan=1.0))
de = pd.DataFrame({"gene_id": df.index, "symbol": [idmap.get(g, "") for g in df.index],
                   "log2FC_HEC_HEA": lfc, "log2FC_HEB_HEA": lfc_heb,
                   "p_value": pvals, "padj": qvals,
                   "mean_HEA": df[["HEA1","HEA2","HEA3"]].mean(axis=1).values,
                   "mean_HEC": df[["HEC1","HEC2","HEC3"]].mean(axis=1).values})
de.to_csv(MAT / "de_hec_vs_hea.tsv", sep="\t", index=False, float_format="%.4f")
sig = de[(de.padj < 0.05) & (de.log2FC_HEC_HEA.abs() > 1)]
print(f"\nDE genes HEC vs HEA (padj<0.05, |log2FC|>1): {len(sig)}")
print(sig.sort_values("log2FC_HEC_HEA", ascending=False).head(12)[["gene_id","symbol","log2FC_HEC_HEA","padj"]].to_string(index=False))

# ---------- Panel B: functional network ----------
KEY_PW = {
    "ergosterol/sterol": ["ERG1","ERG4","ERG5","ERG6","ERG11","ERG24","ERG25","ERG26","HMG1","HMG2"],
    "carbohydrate metabolism": ["PDC1","PCK1","PGK1","ADH1","ADH2","ADH3","TPS2","GAL10","HXT13","MAE1"],
    "RAS-cAMP-PKA": ["RAS1","RAS2","CDC55","TPK1","TPK2","BCY1","SFL1"],
    "acetyl-CoA/fatty acid": ["ACC1","ACS2","FAS1","FAS2","OLE1","POX1"],
}
sym2id = {}
for g, s in idmap.items(): sym2id.setdefault(s, []).append(g)
lfc_series = pd.Series(lfc, index=df.index)
q_series = pd.Series(qvals, index=df.index)

network_rows, edges = [], []
for pw, syms in KEY_PW.items():
    members = []
    for s in syms: members.extend(sym2id.get(s, []))
    members = [g for g in dict.fromkeys(members) if g in L.index]
    if len(members) < 2: continue
    sub = L.loc[members]
    # sample-sample correlation -> gene-gene via transpose
    cmat = np.corrcoef(sub.values)
    for i, g in enumerate(members):
        network_rows.append({"gene_id": g, "symbol": idmap[g], "pathway": pw,
                             "log2FC_HEC_HEA": float(lfc_series[g]), "padj": float(q_series[g])})
        for j in range(i+1, len(members)):
            edges.append({"source": g, "target": members[j], "r": float(cmat[i,j]), "pathway": pw})
net = pd.DataFrame(network_rows).drop_duplicates("gene_id")
ed = pd.DataFrame(edges)
net.to_csv(MAT / "functional_network_nodes.tsv", sep="\t", index=False, float_format="%.4f")
ed.to_csv(MAT / "functional_network_edges.tsv", sep="\t", index=False, float_format="%.4f")
print(f"\nnetwork: {len(net)} nodes, {len(ed)} edges")
print(net.groupby("pathway").size().to_string())

# ---------- Panel C: mechanism ranking ----------
mod_of = {}
for c in sorted(set(clusters)):
    for g in Lt.index[clusters == c]: mod_of[g] = f"M{c+1}"
mt_dict = {r["module"]: r for _, r in mt.iterrows()}
rank_rows = []
for _, row in net.iterrows():
    g = row.gene_id; sym = row.symbol
    lv = float(lfc_series[g]); pv = float(q_series[g])
    mc = mt_dict[mod_of[g]]["r_yield"] if g in mod_of else 0.0  # not in top-2000 module genes → neutral
    prdict = protein.get(sym, {})
    pr = prdict.get("HEC", np.nan)
    score = abs(lv) * abs(mc)
    ev = []
    if pv < 0.05: ev.append("RNA_DE")
    if not np.isnan(pr):
        pr_lfc = np.log2(pr)
        if np.sign(lv) == np.sign(pr_lfc):
            ev.append("protein_concordant"); score += abs(pr_lfc)
        else:
            ev.append("protein_discordant")
    if abs(mc) > 0.8: ev.append("module_high_corr")
    rank_rows.append({"gene_id": g, "symbol": sym, "pathway": row.pathway, "module": mod_of.get(g, "NA"),
                      "log2FC_HEC_HEA": lv, "padj": pv, "module_r_yield": mc,
                      "protein_ratio_HEC": pr, "score": float(score), "evidence": ";".join(ev)})
rank = pd.DataFrame(rank_rows).sort_values("score", ascending=False)
rank.to_csv(MAT / "mechanism_ranking.tsv", sep="\t", index=False, float_format="%.4f")
print("\n=== Top mechanism candidates ===")
print(rank.head(12)[["symbol","pathway","module","log2FC_HEC_HEA","module_r_yield","protein_ratio_HEC","score","evidence"]].to_string(index=False))

summary = {"n_genes_total": int(df.shape[0]), "n_expressed": int(X.shape[0]),
           "n_modules": 8, "n_de_significant": int(len(sig)), "n_annotated": int(len(idmap)),
           "n_network_nodes": int(len(net)), "n_protein_measured": int(len(protein)),
           "top_module": mt.iloc[0]["module"], "top_module_r": float(mt.iloc[0]["r_yield"])}
(ROOT / "fig4_analysis_summary.json").write_text(json.dumps(summary, indent=2))
print("\nsummary:", json.dumps(summary))
