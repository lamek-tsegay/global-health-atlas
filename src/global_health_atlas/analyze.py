from __future__ import annotations
from pathlib import Path
import json
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def correlation_report(df: pd.DataFrame, report_path: str | Path, heatmap_path: str | Path) -> None:
    numeric = df.select_dtypes(include=["number"]).copy()
    corr = numeric.corr(numeric_only=True)

    # simple heatmap without seaborn
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111)
    im = ax.imshow(corr.values, aspect="auto")
    ax.set_xticks(range(len(corr.columns)))
    ax.set_yticks(range(len(corr.index)))
    ax.set_xticklabels(corr.columns, rotation=90, fontsize=7)
    ax.set_yticklabels(corr.index, fontsize=7)
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    fig.tight_layout()
    Path(heatmap_path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(heatmap_path, dpi=200)
    plt.close(fig)

    # a few helpful ranked correlations (absolute value)
    flat = (
        corr.where(~np.eye(corr.shape[0], dtype=bool))
        .stack()
        .reset_index()
        .rename(columns={"level_0": "a", "level_1": "b", 0: "corr"})
    )
    flat["abs"] = flat["corr"].abs()
    top = flat.sort_values("abs", ascending=False).head(12)

    lines = []
    lines.append("# Global Health Atlas – Summary\n")
    lines.append(f"- Countries in merged dataset: **{len(df)}**\n")
    lines.append("## Top correlations (by absolute value)\n")
    for _, r in top.iterrows():
        lines.append(f"- {r['a']} vs {r['b']}: {r['corr']:.3f}\n")
    lines.append("\n## Quick looks\n")
    if "Life expectancy" in df.columns and "Per_100000_Deaths" in df.columns:
        sub = df[["country", "Life expectancy", "Per_100000_Deaths"]].dropna()
        if len(sub) > 0:
            worst = sub.sort_values("Per_100000_Deaths", ascending=False).head(10)
            lines.append("### Highest deaths per 100k (top 10)\n")
            for _, r in worst.iterrows():
                lines.append(f"- {r['country']}: {r['Per_100000_Deaths']:.1f} deaths/100k, "
                             f"life exp {r['Life expectancy']:.1f}\n")

    rp = Path(report_path)
    rp.parent.mkdir(parents=True, exist_ok=True)
    rp.write_text("".join(lines))
