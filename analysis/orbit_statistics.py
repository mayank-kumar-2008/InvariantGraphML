"""
analysis/orbit_statistics.py

Summary statistics and reporting for orbit structure.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
from typing import List, Dict, Any
from core.encoding import load_states_from_file
from core.validation import filter_valid
from graph.builder import build_undirected_graph
from graph.orbit_analysis import orbit_statistics


DATA_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "data", "magic_4x4_states.txt"
)


def orbit_size_percentiles(sizes: List[int]) -> Dict[str, float]:
    arr = np.array(sizes, dtype=float)
    return {
        "p25": float(np.percentile(arr, 25)),
        "p50": float(np.percentile(arr, 50)),
        "p75": float(np.percentile(arr, 75)),
        "p90": float(np.percentile(arr, 90)),
        "mean": float(arr.mean()),
        "std": float(arr.std()),
    }


def run(generators, label="Generator set"):
    raw = load_states_from_file(DATA_PATH)
    states = filter_valid(raw)
    valid_set = set(states)

    G = build_undirected_graph(states, generators, valid_set)
    stats = orbit_statistics(G)
    sizes = stats["sizes"]

    print(f"\n{'Orbit Statistics — ' + label:^60}")
    print(f"  n_states   : {len(states)}")
    print(f"  n_orbits   : {stats['n_orbits']}")
    print(f"  singletons : {stats['singleton_count']}")

    pct = orbit_size_percentiles(sizes)
    print(f"  Mean size  : {pct['mean']:.2f}  ± {pct['std']:.2f}")
    print(f"  p25/p50/p75: {pct['p25']:.0f} / {pct['p50']:.0f} / {pct['p75']:.0f}")
    print(f"  p90        : {pct['p90']:.0f}")

    return stats


if __name__ == "__main__":
    from generators.d4 import D4_GENERATORS
    from generators.algebraic_ops import ALGEBRAIC_GENERATORS
    from generators.permutation_ops import PERMUTATION_GENERATORS

    gens = D4_GENERATORS + ALGEBRAIC_GENERATORS + PERMUTATION_GENERATORS
    run(gens, "D4 + complement + permutations")
