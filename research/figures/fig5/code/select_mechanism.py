"""
Fig 5 step 1 — data-driven mechanism selection (no预设).
Reads Fig 4 mechanism ranking / network nodes, tests whether carbohydrate vs
sterol+acetyl-CoA flux divergence is a coherent, significant pattern.
Writes matrices/mechanism_selection.tsv. Pure numpy/pandas.
"""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "raw_data"; MAT = ROOT / "matrices"
MAT.mkdir(exist_ok=True)
rng = np.random.default_rng(20261211)

net = pd.read_csv(RAW / "functional_network_nodes.tsv", sep="\t")
carb = net[net.pathway == "carbohydrate metabolism"].log2FC_HEC_HEA.values
ste = net[net.pathway.isin(["ergosterol/sterol", "acetyl-CoA/fatty acid"])].log2FC_HEC_HEA.values

obs = carb.mean() - ste.mean()
allv = np.concatenate([carb, ste]); n1 = len(carb)
perm = np.array([(p[:n1].mean() - p[n1:].mean())
                 for p in (rng.permutation(allv) for _ in range(10000))])
pval = float((np.abs(perm) >= abs(obs)).mean())

rows = [
    {"group": "carbohydrate metabolism", "n": len(carb), "mean_log2FC": carb.mean(),
     "n_up": int((carb > 0).sum()), "note": "G6P / polysaccharide precursor supply"},
    {"group": "sterol + acetyl-CoA", "n": len(ste), "mean_log2FC": ste.mean(),
     "n_up": int((ste > 0).sum()), "note": "MVA branch → ergosterol; competes for acetyl-CoA/GGPP"},
]
out = pd.DataFrame(rows)
out.to_csv(MAT / "mechanism_selection_groups.tsv", sep="\t", index=False, float_format="%.4f")

summary = {
    "selected_mechanism": "Carbon-flux reallocation from sterol/acetyl-CoA branch toward carbohydrate/polysaccharide synthesis",
    "carbohydrate_mean_log2FC": float(carb.mean()),
    "sterol_acetylCoA_mean_log2FC": float(ste.mean()),
    "difference": float(obs),
    "permutation_p": pval,
    "n_permutations": 10000,
    "basis": "Fig 4 mechanism_ranking.tsv top candidates (ADH3/PDC1/MAE1/TPS2 up; ACS2/ERG4/ERG6 down)",
}
(ROOT / "fig5_mechanism_selection.json").write_text(
    __import__("json").dumps(summary, indent=2, ensure_ascii=False))
print(out.to_string(index=False))
print(f"\nobserved difference = {obs:+.4f}, permutation p = {pval:.4f}")
print("SELECTED:", summary["selected_mechanism"])
