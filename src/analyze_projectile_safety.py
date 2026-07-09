"""Exploratory analysis for the Projectile Toy Safety project.

This script uses summary-level measurements reconstructed from the school
physics project. Because trial-level measurements are unavailable, all analyses
are descriptive and exploratory.
"""
from __future__ import annotations

from pathlib import Path
import math

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "summary_measurements.csv"
FIG_DIR = ROOT / "figures"

BENCHMARK = 0.16


def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    df["benchmark_multiple"] = df["avg_specific_kinetic_energy_j_cm2"] / BENCHMARK
    return df


def pearson_corr(x: np.ndarray, y: np.ndarray) -> float:
    if len(x) < 2:
        return float("nan")
    return float(np.corrcoef(x, y)[0, 1])


def rankdata(a: np.ndarray) -> np.ndarray:
    """Simple average-rank implementation for Spearman correlation."""
    order = np.argsort(a)
    ranks = np.empty(len(a), dtype=float)
    i = 0
    while i < len(a):
        j = i
        while j + 1 < len(a) and a[order[j + 1]] == a[order[i]]:
            j += 1
        avg_rank = (i + j) / 2 + 1
        for k in range(i, j + 1):
            ranks[order[k]] = avg_rank
        i = j + 1
    return ranks


def spearman_corr(x: np.ndarray, y: np.ndarray) -> float:
    return pearson_corr(rankdata(x), rankdata(y))


def fit_simple_regression(df: pd.DataFrame) -> dict[str, float]:
    x = df["avg_specific_kinetic_energy_j_cm2"].to_numpy(dtype=float)
    y = df["max_paper_penetration"].to_numpy(dtype=float)
    slope, intercept = np.polyfit(x, y, 1)
    pred = slope * x + intercept
    ss_res = float(np.sum((y - pred) ** 2))
    ss_tot = float(np.sum((y - np.mean(y)) ** 2))
    r2 = 1 - ss_res / ss_tot if ss_tot else float("nan")
    return {"slope": float(slope), "intercept": float(intercept), "r2": r2}


def save_summary_stats(df: pd.DataFrame) -> None:
    x = df["avg_specific_kinetic_energy_j_cm2"].to_numpy(dtype=float)
    y = df["max_paper_penetration"].to_numpy(dtype=float)
    reg = fit_simple_regression(df)
    summary = {
        "n_items": len(df),
        "benchmark_j_cm2": BENCHMARK,
        "n_exceeding_benchmark": int((df["avg_specific_kinetic_energy_j_cm2"] > BENCHMARK).sum()),
        "pearson_ske_penetration": pearson_corr(x, y),
        "spearman_ske_penetration": spearman_corr(x, y),
        "linear_regression_slope": reg["slope"],
        "linear_regression_intercept": reg["intercept"],
        "linear_regression_r2": reg["r2"],
    }
    out = ROOT / "data" / "analysis_summary.csv"
    pd.DataFrame([summary]).to_csv(out, index=False)


def plot_ske_by_launcher(df: pd.DataFrame) -> None:
    ordered = df.sort_values("avg_specific_kinetic_energy_j_cm2")
    plt.figure(figsize=(10, 6))
    plt.barh(ordered["launcher"] + " (" + ordered["projectile_type"].fillna("Unknown") + ")",
             ordered["avg_specific_kinetic_energy_j_cm2"])
    plt.axvline(BENCHMARK, linestyle="--", label="0.16 J/cm^2 benchmark")
    plt.xlabel("Average specific kinetic energy (J/cm^2)")
    plt.ylabel("Launcher / projectile")
    plt.title("Specific kinetic energy by launcher-projectile combination")
    plt.legend()
    plt.tight_layout()
    plt.savefig(FIG_DIR / "ske_by_launcher.png", dpi=200)
    plt.close()


def plot_penetration_by_launcher(df: pd.DataFrame) -> None:
    ordered = df.sort_values("max_paper_penetration")
    plt.figure(figsize=(10, 6))
    plt.barh(ordered["launcher"] + " (" + ordered["projectile_type"].fillna("Unknown") + ")",
             ordered["max_paper_penetration"])
    plt.axvline(1, linestyle="--", label="1-sheet penetration boundary")
    plt.xlabel("Maximum A4 paper sheets penetrated")
    plt.ylabel("Launcher / projectile")
    plt.title("Observed paper penetration by launcher-projectile combination")
    plt.legend()
    plt.tight_layout()
    plt.savefig(FIG_DIR / "penetration_by_launcher.png", dpi=200)
    plt.close()


def plot_ske_vs_penetration(df: pd.DataFrame) -> None:
    x = df["avg_specific_kinetic_energy_j_cm2"].to_numpy(dtype=float)
    y = df["max_paper_penetration"].to_numpy(dtype=float)
    reg = fit_simple_regression(df)
    xs = np.linspace(x.min(), x.max(), 100)
    ys = reg["slope"] * xs + reg["intercept"]

    plt.figure(figsize=(8, 6))
    plt.scatter(x, y)
    for _, row in df.iterrows():
        label = row["launcher"].replace(" toy launcher", "")
        plt.annotate(label, (row["avg_specific_kinetic_energy_j_cm2"], row["max_paper_penetration"]),
                     textcoords="offset points", xytext=(4, 4), fontsize=7)
    plt.plot(xs, ys, linestyle="--", label=f"Linear fit (R^2={reg['r2']:.2f})")
    plt.axvline(BENCHMARK, linestyle=":", label="0.16 J/cm^2 benchmark")
    plt.xlabel("Average specific kinetic energy (J/cm^2)")
    plt.ylabel("Maximum A4 paper sheets penetrated")
    plt.title("Specific kinetic energy vs. penetration")
    plt.legend()
    plt.tight_layout()
    plt.savefig(FIG_DIR / "ske_vs_penetration.png", dpi=200)
    plt.close()


def plot_benchmark_multiple(df: pd.DataFrame) -> None:
    ordered = df.sort_values("benchmark_multiple")
    plt.figure(figsize=(10, 6))
    plt.barh(ordered["launcher"] + " (" + ordered["projectile_type"].fillna("Unknown") + ")",
             ordered["benchmark_multiple"])
    plt.axvline(1, linestyle="--", label="Benchmark multiple = 1")
    plt.xlabel("Multiple of 0.16 J/cm^2 benchmark")
    plt.ylabel("Launcher / projectile")
    plt.title("How far each item is above or below the benchmark")
    plt.legend()
    plt.tight_layout()
    plt.savefig(FIG_DIR / "benchmark_multiple.png", dpi=200)
    plt.close()


def main() -> None:
    FIG_DIR.mkdir(exist_ok=True)
    df = load_data()
    save_summary_stats(df)
    plot_ske_by_launcher(df)
    plot_penetration_by_launcher(df)
    plot_ske_vs_penetration(df)
    plot_benchmark_multiple(df)
    print("Analysis complete. Outputs saved to data/ and figures/.")


if __name__ == "__main__":
    main()
