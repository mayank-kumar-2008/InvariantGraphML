"""
experiments/generator_ablation_study.py

Ablation study: compare connectivity under different generator sets.

Tests three configurations:
  1. D4 only (geometric symmetries)
  2. D4 + complement (algebraic symmetry added)
  3. Full set (D4 + complement + permutations + composites)

Reports number of components and largest component size for each.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.encoding import load_states_from_file
from core.validation import filter_valid
from graph.builder import build_undirected_graph
from graph.connectivity import connectivity_summary

from generators.d4 import D4_GENERATORS
from generators.algebraic_ops import ALGEBRAIC_GENERATORS
from generators.permutation_ops import PERMUTATION_GENERATORS
from generators.composite_ops import COMPOSITE_GENERATORS


DATA_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "data", "magic_4x4_states.txt"
)


def ablation():
    raw = load_states_from_file(DATA_PATH)
    states = filter_valid(raw)
    valid_set = set(states)
    n = len(states)

    configs = [
        ("D4 only",                D4_GENERATORS),
        ("D4 + complement",        D4_GENERATORS + ALGEBRAIC_GENERATORS),
        ("D4 + complement + perms",D4_GENERATORS + ALGEBRAIC_GENERATORS + PERMUTATION_GENERATORS),
        ("Full (+ composites)",    D4_GENERATORS + ALGEBRAIC_GENERATORS + PERMUTATION_GENERATORS + COMPOSITE_GENERATORS),
    ]

    print(f"\n{'Generator Ablation Study':^60}")
    print(f"  Dataset: {n} valid 4×4 magic squares")
    print(f"\n  {'Config':<30} {'Components':>10} {'Largest':>10} {'Connected':>10}")
    print(f"  {'-'*62}")

    results = []
    for label, gens in configs:
        G = build_undirected_graph(states, gens, valid_set)
        s = connectivity_summary(G)
        results.append((label, s))
        print(
            f"  {label:<30} "
            f"{s['n_components']:>10} "
            f"{s['largest_component']:>10} "
            f"{'yes' if s['is_connected'] else 'no':>10}"
        )

    return results


if __name__ == "__main__":
    ablation()
