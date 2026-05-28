"""
graph/components.py

Extraction and labeling of connected components (orbits).

Under a group action, connected components correspond to orbits:
the equivalence classes of states reachable from one another
via the generator system.
"""

import networkx as nx
from typing import List, Tuple, Dict


def get_components(G: nx.Graph) -> List[List[Tuple[int, ...]]]:
    """
    Return connected components as a list of node lists,
    sorted by size (descending).
    """
    components = [list(c) for c in nx.connected_components(G)]
    return sorted(components, key=len, reverse=True)


def label_components(G: nx.Graph) -> Dict[Tuple[int, ...], int]:
    """
    Assign an integer component label to each node.

    Label 0 = largest component, 1 = second largest, etc.

    Returns a dict mapping state -> component_id.
    """
    components = get_components(G)
    labels = {}
    for idx, comp in enumerate(components):
        for node in comp:
            labels[node] = idx
    return labels


def component_size_list(G: nx.Graph) -> List[int]:
    """Return a sorted list of component sizes (descending)."""
    return sorted([len(c) for c in nx.connected_components(G)], reverse=True)
