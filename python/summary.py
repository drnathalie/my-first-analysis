"""Summarise the example counts: mean per condition and log2 fold change per gene.

Run from the top folder of the repository:
    python python/summary.py
Needs pandas (pip install pandas).
"""
import math
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # save plots to a file; no window needed
import matplotlib.pyplot as plt
# Genes whose mean count across all samples is below this are removed
# before fold changes are calculated (low counts give unreliable fold changes).
MIN_MEAN_COUNT = 10

counts = pd.read_csv("data/example_counts.csv", index_col="gene")
# Filter out genes with low counts, and report which ones were removed.
mean_all = counts.mean(axis=1)
removed = mean_all[mean_all < MIN_MEAN_COUNT].index.tolist()
counts = counts[mean_all >= MIN_MEAN_COUNT]
print(f"Low-count filter (mean count >= {MIN_MEAN_COUNT}): removed {len(removed)} gene(s): {', '.join(removed) or 'none'}\n")
samples = pd.read_csv("data/samples.csv")

control = samples.loc[samples["condition"] == "control", "sample"]
treated = samples.loc[samples["condition"] == "treated", "sample"]

summary = pd.DataFrame({
    "mean_control": counts[control].mean(axis=1).round(1),
    "mean_treated": counts[treated].mean(axis=1).round(1),
})
summary["log2_fold_change"] = [
    round(math.log2(t / c), 2) for c, t in zip(summary["mean_control"], summary["mean_treated"])
]
summary = summary.sort_values("log2_fold_change")

print(summary.to_string())
summary.to_csv("results_summary.csv")
print("\nSaved results_summary.csv")
# Plot the log2 fold changes as a horizontal bar chart (means only, no statistics).
colours = ["tab:red" if v > 0 else "tab:blue" for v in summary["log2_fold_change"]]
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.barh(summary.index, summary["log2_fold_change"], color=colours)
ax.axvline(0, color="black", linewidth=0.8)
ax.set_xlabel("log2 fold change (treated vs control)")
ax.set_title("Mean log2 fold change per gene\n(3 control vs 3 treated samples, synthetic data)")
fig.tight_layout()
fig.savefig("fold_changes.png", dpi=150)
print("Saved fold_changes.png")
