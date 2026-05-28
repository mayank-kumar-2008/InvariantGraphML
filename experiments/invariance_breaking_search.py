"""
experiments/invariance_breaking_search.py

Search for generators that reduce state space fragmentation.

Tests each local perturbation independently to determine
whether it produces valid state transitions, and which
if any can connect otherwise disconnected components.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.encoding import load_states_from_file
from core.validation import filter_valid, is_valid_magic_4x4
from graph.builder import build_undirected_graph
from graph.connectivity import connectivity_summary
from graph.components import label_components

from generators.d4 import D4_GENERATORS
from generators.algebraic_ops import ALGEBRAIC_GENERATORS
from generators.permutation_ops import PERMUTATION_GENERATORS, PERMUTATION_NAMES
from generators.local_perturbations import LOCAL_GENERATORS, LOCAL_NAMES


DATA_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "data", "magic_4x4_states.txt"
)


def generator_validity_rate(states, generator, valid_set):
    """
    What fraction of (state, generator) applications produce
    a valid magic square?
    """
    hits = sum(1 for s in states if generator(s) in valid_set)
    return hits / len(states) if states else 0.0


def invariance_breaking_search():
    raw = load_states_from_file(DATA_PATH)
    states = filter_valid(raw)
    valid_set = set(states)

    # Baseline: D4 + complement
    base_gens = D4_GENERATORS + ALGEBRAIC_GENERATORS
    G_base = build_undirected_graph(states, base_gens, valid_set)
    s_base = connectivity_summary(G_base)
    base_labels = label_components(G_base)

    print(f"\n{'Invariance-Breaking Search':^60}")
    print(f"  Baseline (D4 + complement): {s_base['n_components']} components")
    print()

    candidates = list(zip(PERMUTATION_NAMES, PERMUTATION_GENERATORS)) + \
                 list(zip(LOCAL_NAMES, LOCAL_GENERATORS))

    print(f"  {'Generator':<25} {'Validity%':>10} {'Components':>12} {'Delta':>8}")
    print(f"  {'-'*57}")

    for name, gen in candidates:
        rate = generator_validity_rate(states, gen, valid_set)
        G_test = build_undirected_graph(states, base_gens + [gen], valid_set)
        s_test = connectivity_summary(G_test)
        delta = s_test["n_components"] - s_base["n_components"]
        print(
            f"  {name:<25} "
            f"{rate*100:>9.1f}% "
            f"{s_test['n_components']:>12} "
            f"{delta:>+8}"
        )


if __name__ == "__main__":
    invariance_breaking_search()
