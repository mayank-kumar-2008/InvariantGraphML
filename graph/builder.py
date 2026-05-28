"""
graph/builder.py

Constructs a directed graph over a state space using a generator set.

For each state s and generator g:
  - Compute t = g(s)
  - If t is in the valid state set, add edge (s, t)

The resulting graph encodes reachability under the generator system.
"""

import networkx as nx
from typing import List, Tuple, Callable, Set


def build_graph(
    states: List[Tuple[int, ...]],
    generators: List[Callable],
    valid_set: Set[Tuple[int, ...]] = None,
) -> nx.DiGraph:
    """
    Build a directed graph over the given states.

    Parameters
    ----------
    states : list of state tuples
    generators : list of transformation functions (state -> state)
    valid_set : optional set for fast membership testing.
                If None, constructed from states.

    Returns
    -------
    nx.DiGraph with states as nodes and generator-derived edges.
    """
    if valid_set is None:
        valid_set = set(states)

    G = nx.DiGraph()
    G.add_nodes_from(states)

    for state in states:
        for gen in generators:
            target = gen(state)
            if target in valid_set and target != state:
                G.add_edge(state, target)

    return G


def build_undirected_graph(
    states: List[Tuple[int, ...]],
    generators: List[Callable],
    valid_set: Set[Tuple[int, ...]] = None,
) -> nx.Graph:
    """
    Build an undirected graph by symmetrizing the directed version.

    Two states are connected if any generator maps one to the other.
    """
    directed = build_graph(states, generators, valid_set)
    return directed.to_undirected()
