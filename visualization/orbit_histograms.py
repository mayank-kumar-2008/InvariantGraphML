"""
visualization/orbit_histograms.py

Plot orbit (connected component) size distributions.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import matplotlib.pyplot as plt
import numpy as np
from typing import List, Optional


def plot_orbit_size_histogram(
    sizes: List[int],
    title: str = "Orbit Size Distribution",
    output_path: Optional[str] = None,
) -> None:
    """
    Plot a histogram of orbit sizes.

    Parameters
    ----------
    sizes : list of orbit sizes
    title : plot title
    output_path : if provided, save figure to this path
    """
    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    fig.suptitle(title, fontsize=13)

    # Left: raw histogram
    ax = axes[0]
    unique_sizes = sorted(set(sizes))
    counts = [sizes.count(s) for s in unique_sizes]
    ax.bar(unique_sizes, counts, color="steelblue", edgecolor="white", linewidth=0.5)
    ax.set_xlabel("Orbit size")
    ax.set_ylabel("Number of orbits")
    ax.set_title("Orbit size frequency")
    ax.axvline(np.mean(sizes), color="tomato", linestyle="--", linewidth=1.2,
               label=f"Mean = {np.mean(sizes):.1f}")
    ax.legend(fontsize=9)

    # Right: coverage (size × count)
    ax2 = axes[1]
    coverage = [s * c for s, c in zip(unique_sizes, counts)]
    ax2.bar(unique_sizes, coverage, color="darkorange", edgecolor="white", linewidth=0.5)
    ax2.set_xlabel("Orbit size")
    ax2.set_ylabel("States covered")
    ax2.set_title("State coverage by orbit size")

    plt.tight_layout()

    if output_path:
        plt.savefig(output_path, dpi=120, bbox_inches="tight")
        print(f"  Saved histogram to {output_path}")
    else:
        plt.show()
    plt.close()


def plot_ablation_comparison(
    ablation_results: list,
    output_path: Optional[str] = None,
) -> None:
    """
    Bar chart comparing number of components across ablation configs.

    ablation_results: list of (label, summary_dict)
    """
    labels = [r[0] for r in ablation_results]
    n_components = [r[1]["n_components"] for r in ablation_results]
    largest = [r[1]["largest_component"] for r in ablation_results]

    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    fig.suptitle("Generator Ablation: Connectivity Comparison", fontsize=13)

    x = range(len(labels))

    ax = axes[0]
    ax.bar(x, n_components, color="steelblue", edgecolor="white")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=15, ha="right", fontsize=8)
    ax.set_ylabel("Number of components")
    ax.set_title("Fragmentation by generator set")

    ax2 = axes[1]
    ax2.bar(x, largest, color="seagreen", edgecolor="white")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, rotation=15, ha="right", fontsize=8)
    ax2.set_ylabel("Largest component size")
    ax2.set_title("Largest orbit by generator set")

    plt.tight_layout()

    if output_path:
        plt.savefig(output_path, dpi=120, bbox_inches="tight")
        print(f"  Saved ablation chart to {output_path}")
    else:
        plt.show()
    plt.close()
