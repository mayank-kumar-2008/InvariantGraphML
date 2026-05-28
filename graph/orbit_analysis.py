"""
graph/orbit_analysis.py

Analysis of orbits (connected components) in the state graph.

An orbit is the set of states reachable from a given state
under the generator system. Under a group action, orbits
partition the state space.
"""

from typing import List, Tuple, Dict, Any
from graph.components import get_components
import networkx as nx


def orbit_statistics(G: nx.Graph) -> Dict[str, Any]:
    """
    Compute per-orbit statistics.

    Returns:
      - orbits: list of node lists (sorted by size)
      - sizes: list of orbit sizes
      - n_orbits: number of distinct orbits
      - singleton_count: orbits of size 1
      - size_distribution: dict mapping size -> count
    """
    orbits = get_components(G)
    sizes = [len(o) for o in orbits]

    size_dist: Dict[int, int] = {}
    for s in sizes:
        size_dist[s] = size_dist.get(s, 0) + 1

    return {
        "orbits": orbits,
        "sizes": sizes,
        "n_orbits": len(orbits),
        "singleton_count": size_dist.get(1, 0),
        "size_distribution": size_dist,
    }


def representative_per_orbit(orbits: List[List[Tuple[int, ...]]]) -> List[Tuple[int, ...]]:
    """Return the lexicographically smallest element from each orbit."""
    return [min(o) for o in orbits]
