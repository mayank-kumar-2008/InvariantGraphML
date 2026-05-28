"""
experiments/magic_square_4x4.py

Full pipeline experiment: load states, build graph, compute orbits,
classify invariant families, and report fragmentation.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.encoding import load_states_from_file
from core.validation import filter_valid
from graph.builder import build_undirected_graph
from graph.connectivity import connectivity_summary, print_connectivity_summary
from graph.orbit_analysis import orbit_statistics
from invariants.family_classifier import classify_states, family_summary

from generators.d4 import D4_GENERATORS
from generators.algebraic_ops import ALGEBRAIC_GENERATORS
from generators.permutation_ops import PERMUTATION_GENERATORS
from generators.composite_ops import COMPOSITE_GENERATORS
from generators.local_perturbations import LOCAL_GENERATORS


DATA_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "data", "magic_4x4_states.txt"
)


def run(generator_set=None, label="Full generator set"):
    print(f"\n{'='*60}")
    print(f"  Experiment: {label}")
    print(f"{'='*60}")

    raw = load_states_from_file(DATA_PATH)
    states = filter_valid(raw)
    valid_set = set(states)
    print(f"  Loaded {len(raw)} lines, {len(states)} valid magic squares.")

    if generator_set is None:
        generator_set = (
            D4_GENERATORS
            + ALGEBRAIC_GENERATORS
            + PERMUTATION_GENERATORS
            + COMPOSITE_GENERATORS
        )

    G = build_undirected_graph(states, generator_set, valid_set)
    summary = connectivity_summary(G)
    print_connectivity_summary(summary)

    orbit_stats = orbit_statistics(G)
    print(f"\n  Orbit size distribution:")
    for size, count in sorted(orbit_stats["size_distribution"].items()):
        print(f"    size {size:4d} : {count} orbit(s)")

    families = classify_states(states)
    fam_stats = family_summary(families)
    print(f"\n  Invariant families: {fam_stats['n_families']}")
    print(f"  Largest family    : {fam_stats['largest_family']}")
    print(f"  Mean family size  : {fam_stats['mean_family_size']:.2f}")

    return summary, orbit_stats, families


if __name__ == "__main__":
    run()
