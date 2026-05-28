"""
graph/connectivity.py

Connectivity diagnostics for the state transition graph.

Answers:
  - Is the graph connected (transitive generator system)?
  - How many components exist?
  - What is the size distribution of components?
"""

import networkx as nx
from typing import Dict, Any


def connectivity_summary(G: nx.Graph) -> Dict[str, Any]:
    """
    Compute connectivity statistics for an undirected graph.

    Returns a dict with:
      - n_nodes: total node count
      - n_edges: total edge count
      - n_components: number of connected components
      - is_connected: True iff exactly one component
      - largest_component: size of the largest component
      - smallest_component: size of the smallest component
      - mean_component_size: mean component size
      - component_sizes: sorted list of all component sizes (descending)
    """
    components = list(nx.connected_components(G))
    sizes = sorted([len(c) for c in components], reverse=True)
    n = len(sizes)

    return {
        "n_nodes": G.number_of_nodes(),
        "n_edges": G.number_of_edges(),
        "n_components": n,
        "is_connected": n == 1,
        "largest_component": sizes[0] if sizes else 0,
        "smallest_component": sizes[-1] if sizes else 0,
        "mean_component_size": sum(sizes) / n if n > 0 else 0.0,
        "component_sizes": sizes,
    }


def print_connectivity_summary(summary: Dict[str, Any]) -> None:
    print(f"  States (nodes)       : {summary['n_nodes']}")
    print(f"  Edges                : {summary['n_edges']}")
    print(f"  Components           : {summary['n_components']}")
    print(f"  Connected            : {summary['is_connected']}")
    print(f"  Largest component    : {summary['largest_component']}")
    print(f"  Smallest component   : {summary['smallest_component']}")
    print(f"  Mean component size  : {summary['mean_component_size']:.2f}")
