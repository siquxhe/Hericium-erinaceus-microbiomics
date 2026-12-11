# -*- coding: utf-8 -*-
"""
Reanalysis of Liu et al. 2024, Foods 13(11):1649 (PMC11172171), Table 2.
Question: does the public strain panel support a growth-defense tradeoff
(cost hypothesis) for erinacine A production in Hericium?

The paper tested mycelial BIOMASS vs erinacine A content (n.s.) and
content vs yield (p<0.01), but never tested GROWTH RATE vs content.

Method: Pearson + Spearman with two-sided Monte Carlo permutation p-values
(200,000 permutations, seed=20261209). No scipy dependency.
Run: python reanalyze.py  (from the folder containing raw_data/)
"""
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "raw_data" / "foods2024_table2.csv"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

N_PERM = 200_000
SEED = 20261209

df = pd.read_csv(RAW)
df["is_erinaceus"] = df["species"].eq("Hericium erinaceus")

def perm_p(x, y, stat, n_perm=N_PERM, seed=SEED):
    """Two-sided permutation p-value for a correlation-like statistic."""
    rng = np.random.default_rng(seed)
    x = np.asarray(x, float); y = np.asarray(y, float)
    obs = stat(x, y)
    cnt = 0
    for _ in range(n_perm // 1000):  # chunked to bound memory
        idx = np.argsort(rng.random((1000, len(y))), axis=1)
        yp = y[idx]                                  # (1000, n)
        if stat is pearson:
            xm = x - x.mean()
            ym = yp - yp.mean(axis=1, keepdims=True)
            r = (ym * xm).sum(1) / np.sqrt((ym**2).sum(1) * (xm**2).sum())
        else:  # spearman on pre-ranked vectors
            xm = x
            ym = yp - yp.mean(axis=1, keepdims=True)
            r = (ym * xm).sum(1) / np.sqrt((ym**2).sum(1) * (xm**2).sum())
        cnt += int((np.abs(r) >= abs(obs) - 1e-15).sum())
    return obs, (cnt + 1) / (n_perm + 1)

def pearson(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float)
    xm = x - x.mean(); ym = y - y.mean()
    return float((xm * ym).sum() / np.sqrt((xm**2).sum() * (ym**2).sum()))

def spearman(x, y):
    xr = pd.Series(x).rank().to_numpy(); yr = pd.Series(y).rank().to_numpy()
    return pearson(xr, yr)

def corr_block(x, y, label, group):
    xr = pd.Series(x).rank().to_numpy()
    yr = pd.Series(y).rank().to_numpy()
    # Pearson (permute y)
    rp, pp = perm_p(np.asarray(x, float), np.asarray(y, float), pearson)
    # Spearman (permute y ranks; x ranks fixed)
    xm = xr - xr.mean()
    rng = np.random.default_rng(SEED)
    obs = pearson(xr, yr); cnt = 0
    for _ in range(N_PERM // 1000):
        idx = np.argsort(rng.random((1000, len(yr))), axis=1)
        yp = yr[idx]; ym = yp - yp.mean(axis=1, keepdims=True)
        r = (ym * xm).sum(1) / np.sqrt((ym**2).sum(1) * (xm**2).sum())
        cnt += int((np.abs(r) >= abs(obs) - 1e-15).sum())
    ps = (cnt + 1) / (N_PERM + 1)
    return dict(pair=label, group=group, n=len(x), pearson_r=round(rp, 3),
                pearson_p_perm=round(pp, 5), spearman_rho=round(obs, 3),
                spearman_p_perm=round(ps, 5))

pairs = [
    ("growth_rate_mm_d", "erinacineA_mg_g", "growth_rate ~ content"),
    ("biomass_g_L", "erinacineA_mg_g", "biomass ~ content"),
    ("growth_rate_mm_d", "erinacineA_yield_mg_L", "growth_rate ~ yield"),
    ("biomass_g_L", "erinacineA_yield_mg_L", "biomass ~ yield"),
    ("erinacineA_mg_g", "erinacineA_yield_mg_L", "content ~ yield"),
]

rows = []
for gx, gy, label in pairs:
    rows.append(corr_block(df[gx], df[gy], label, "all_17"))
    sub = df[df["is_erinaceus"]]
    rows.append(corr_block(sub[gx], sub[gy], label, "erinaceus_only_15"))

res = pd.DataFrame(rows)
res.to_csv(OUT / "correlation_results.tsv", sep="\t", index=False)
print(res.to_string(index=False))

# --- Revision v2: log10-space analysis (content spans 0.23-42.16, raw-scale Pearson is HeG-dominated) ---
df["log10_content"] = np.log10(df["erinacineA_mg_g"])
df["log10_yield"] = np.log10(df["erinacineA_yield_mg_L"])
log_pairs = [
    ("growth_rate_mm_d", "log10_content", "growth_rate ~ log10(content)"),
    ("biomass_g_L", "log10_content", "biomass ~ log10(content)"),
    ("growth_rate_mm_d", "log10_yield", "growth_rate ~ log10(yield)"),
]
rows2 = []
for gx, gy, label in log_pairs:
    rows2.append(corr_block(df[gx], df[gy], label, "all_17"))
    sub = df[df["is_erinaceus"]]
    rows2.append(corr_block(sub[gx], sub[gy], label, "erinaceus_only_15"))
res2 = pd.DataFrame(rows2)
res2.to_csv(OUT / "correlation_results_log10.tsv", sep="\t", index=False)
print("\n[log10-space]")
print(res2.to_string(index=False))

# --- Revision v2: paper's own threshold, >1 mg/g producers (6 strains) vs rest ---
hi = set(df[df["is_erinaceus"] & (df["erinacineA_mg_g"] > 1.0)]["strain"])
eri = df[df["is_erinaceus"]].copy()
g_hi = eri[eri["strain"].isin(hi)]["growth_rate_mm_d"].to_numpy()
g_lo = eri[~eri["strain"].isin(hi)]["growth_rate_mm_d"].to_numpy()
obs_d2 = g_hi.mean() - g_lo.mean()
rng = np.random.default_rng(SEED)
allg2 = np.concatenate([g_hi, g_lo]); cnt = 0
for _ in range(N_PERM // 1000):
    perm = np.argsort(rng.random((1000, len(allg2))), axis=1)
    ap = allg2[perm]
    d = ap[:, :len(g_hi)].mean(1) - ap[:, len(g_hi):].mean(1)
    cnt += int((np.abs(d) >= abs(obs_d2) - 1e-15).sum())
print(f"\n>1 mg/g producers {sorted(hi)} (n={len(g_hi)}): mean growth {g_hi.mean():.2f} vs rest {g_lo.mean():.2f} mm/d; "
      f"diff={obs_d2:.2f}, permutation p={(cnt+1)/(N_PERM+1):.4f}")


# --- Leave-one-out influence on Pearson(growth, content) ---
loo = []
for i in range(len(df)):
    sub = df.drop(df.index[i])
    loo.append((df.iloc[i]["strain"], pearson(sub["growth_rate_mm_d"], sub["erinacineA_mg_g"])))
loo = sorted(loo, key=lambda t: t[1])
print("\nLeave-one-out Pearson(growth, content), most influential:")
print("  removes least:", loo[0], "\n  removes most :", loo[-1])

# --- Top-3 producers vs rest: growth rate, permutation test on mean diff ---
eri = df[df["is_erinaceus"]].copy()
top3 = set(eri.nlargest(3, "erinacineA_mg_g")["strain"])
g_top = eri[eri["strain"].isin(top3)]["growth_rate_mm_d"].to_numpy()
g_rst = eri[~eri["strain"].isin(top3)]["growth_rate_mm_d"].to_numpy()
obs_d = g_top.mean() - g_rst.mean()
rng = np.random.default_rng(SEED)
allg = np.concatenate([g_top, g_rst]); cnt = 0
for _ in range(N_PERM // 1000):
    perm = np.argsort(rng.random((1000, len(allg))), axis=1)
    ap = allg[perm]
    d = ap[:, :len(g_top)].mean(1) - ap[:, len(g_top):].mean(1)
    cnt += int((np.abs(d) >= abs(obs_d) - 1e-15).sum())
p_d = (cnt + 1) / (N_PERM + 1)
print(f"\nTop-3 producers {sorted(top3)}: mean growth {g_top.mean():.2f} vs rest {g_rst.mean():.2f} mm/d; "
      f"diff={obs_d:.2f}, permutation p={p_d:.4f}")

# --- Figure: A) growth vs content  B) biomass vs content ---
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8, "axes.linewidth": 0.8,
    "axes.spines.top": False, "axes.spines.right": False,
})
fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.2))

for ax, xcol, xlab, title in [
    (axes[0], "growth_rate_mm_d", "Mycelial growth rate (mm/day)", "A"),
    (axes[1], "biomass_g_L", "Mycelial biomass (g/L)", "B"),
]:
    for _, r in df.iterrows():
        if r["strain"] == "HeG":
            ax.scatter(r[xcol], r["erinacineA_mg_g"], c="#D62728", s=42, zorder=5,
                       edgecolor="black", linewidth=0.6)
        elif not r["is_erinaceus"]:
            ax.scatter(r[xcol], r["erinacineA_mg_g"], marker="^", c="#7F7F7F",
                       s=30, zorder=4, edgecolor="black", linewidth=0.5)
        else:
            ax.scatter(r[xcol], r["erinacineA_mg_g"], c="#1F77B4", s=28, zorder=3,
                       edgecolor="black", linewidth=0.4, alpha=0.85)
    for s in ["HeG", "HeC9", "HeT"]:
        r = df[df["strain"] == s].iloc[0]
        ax.annotate(s, (r[xcol], r["erinacineA_mg_g"]), textcoords="offset points",
                    xytext=(6, 4), fontsize=7)
    ax.set_yscale("log")
    ax.set_xlabel(xlab)
    ax.set_title(title, loc="left", fontweight="bold", fontsize=10)
axes[0].set_ylabel("Erinacine A content (mg/g, log scale)")
axes[1].scatter([], [], marker="^", c="#7F7F7F", edgecolor="black", label="H. coralloides (excluded)")
axes[1].scatter([], [], c="#D62728", edgecolor="black", label="HeG (wild, outlier)")
axes[1].scatter([], [], c="#1F77B4", edgecolor="black", label="H. erinaceus strains")
axes[1].legend(frameon=False, fontsize=7, loc="upper right")

fig.tight_layout()
fig.savefig(OUT / "fig_growth_vs_content.pdf")
fig.savefig(OUT / "fig_growth_vs_content.png", dpi=300)
print("\nSaved:", OUT / "fig_growth_vs_content.pdf", "and .png (300 dpi)")
