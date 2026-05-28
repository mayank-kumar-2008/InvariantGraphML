"""
visualization/graph_plots.py

Visualize the state transition graph and its connected components.

Uses matplotlib only. For large graphs (>500 nodes), only the
largest few components are plotted.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import matplotlib.pyplot as plt
import matplotlib.cm as cm
import networkx as nx
import numpy as np
from typing import Optional
from graph.components import get_components


MAX_NODES_FOR_FULL_PLOT = 200
MAX_COMPONENTS_TO_SHOW = 5


def plot_component_subgraphs(
    G: nx.Graph,
    title: str = "State Transition Graph — Largest Components",
    output_path: Optional[str] = None,
) -> None:
    """
    Draw the N largest connected components side by side.

    Nodes are colored uniformly within each component.
    Layout uses spring layout within each component.
    """
    components = get_components(G)
    n_to_show = min(MAX_COMPONENTS_TO_SHOW, len(components))

    fig, axes = plt.subplots(1, n_to_show, figsize=(4 * n_to_show, 4))
    if n_to_show == 1:
        axes = [axes]

    fig.suptitle(title, fontsize=12)
    colors = cm.tab10.colors

    for i, (ax, comp) in enumerate(zip(axes, components[:n_to_show])):
        subG = G.subgraph(comp)
        if len(subG) > MAX_NODES_FOR_FULL_PLOT:
            # Sample a subset for visualization
            sample = list(subG.nodes)[:MAX_NODES_FOR_FULL_PLOT]
            subG = subG.subgraph(sample)

        pos = nx.spring_layout(subG, seed=42)
        nx.draw_networkx(
            subG, pos, ax=ax,
            node_color=[colors[i % len(colors)]] * len(subG),
            node_size=30,
            with_labels=False,
            edge_color="gray",
            alpha=0.7,
            width=0.5,
        )
        ax.set_title(f"Component {i+1}\n({len(comp)} states)", fontsize=9)
        ax.axis("off")

    plt.tight_layout()

    if output_path:
        plt.savefig(output_path, dpi=100, bbox_inches="tight")
        print(f"  Saved graph plot to {output_path}")
    else:
        plt.show()
    plt.close()


def plot_component_size_cdf(
    sizes: list,
    title: str = "Component Size CDF",
    output_path: Optional[str] = None,
) -> None:
    """
    Cumulative distribution function of component sizes.
    Shows the fraction of states in components up to a given size.
    """
    sorted_sizes = sorted(sizes)
    total = sum(sorted_sizes)
    cumulative = np.cumsum(sorted_sizes) / total

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(sorted_sizes, cumulative, marker="o", markersize=4,
            linewidth=1.5, color="steelblue")
    ax.set_xlabel("Component size")
    ax.set_ylabel("Cumulative fraction of states")
    ax.set_title(title)
    ax.axhline(0.5, color="gray", linestyle="--", linewidth=0.8)
    ax.grid(alpha=0.3)
    plt.tight_layout()

    if output_path:
        plt.savefig(output_path, dpi=120, bbox_inches="tight")
        print(f"  Saved CDF plot to {output_path}")
    else:
        plt.show()
    plt.close()
