"""
main.py

InvariantGraphML — entry point.

Loads the 4×4 magic square dataset, builds the state transition
graph under the full generator set, computes connected components
(orbits), and reports key statistics.

Also runs the ablation study and produces visualization outputs.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.encoding import load_states_from_file
from core.validation import filter_valid
from graph.builder import build_undirected_graph
from graph.connectivity import connectivity_summary, print_connectivity_summary
from graph.orbit_analysis import orbit_statistics

from generators.d4 import D4_GENERATORS, D4_NAMES
from generators.algebraic_ops import ALGEBRAIC_GENERATORS, ALGEBRAIC_NAMES
from generators.permutation_ops import PERMUTATION_GENERATORS, PERMUTATION_NAMES
from generators.composite_ops import COMPOSITE_GENERATORS, COMPOSITE_NAMES

from invariants.family_classifier import classify_states, family_summary

from experiments.generator_ablation_study import ablation
from analysis.displacement_analysis import run_displacement_analysis
from analysis.family_transition_matrix import run as run_family_transitions

from visualization.orbit_histograms import plot_orbit_size_histogram, plot_ablation_comparison
from visualization.graph_plots import plot_component_subgraphs, plot_component_size_cdf


DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "magic_4x4_states.txt")
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # ------------------------------------------------------------------ #
    # 1. Load and validate dataset
    # ------------------------------------------------------------------ #
    print("\n" + "="*60)
    print("  InvariantGraphML — 4×4 Magic Square Analysis")
    print("="*60)

    raw = load_states_from_file(DATA_PATH)
    states = filter_valid(raw)
    valid_set = set(states)

    print(f"\n  Dataset: {DATA_PATH}")
    print(f"  Lines loaded       : {len(raw)}")
    print(f"  Valid magic squares: {len(states)}")

    # ------------------------------------------------------------------ #
    # 2. Build graph under full generator set
    # ------------------------------------------------------------------ #
    all_generators = (
        D4_GENERATORS
        + ALGEBRAIC_GENERATORS
        + PERMUTATION_GENERATORS
        + COMPOSITE_GENERATORS
    )
    all_names = D4_NAMES + ALGEBRAIC_NAMES + PERMUTATION_NAMES + COMPOSITE_NAMES

    print(f"\n  Generator set ({len(all_generators)} generators):")
    for name in all_names:
        print(f"    - {name}")

    G = build_undirected_graph(states, all_generators, valid_set)

    # ------------------------------------------------------------------ #
    # 3. Connectivity report
    # ------------------------------------------------------------------ #
    print("\n  --- Graph Connectivity ---")
    summary = connectivity_summary(G)
    print_connectivity_summary(summary)

    # ------------------------------------------------------------------ #
    # 4. Orbit statistics
    # ------------------------------------------------------------------ #
    orbit_stats = orbit_statistics(G)
    print(f"\n  --- Orbit Statistics ---")
    print(f"  Number of orbits     : {orbit_stats['n_orbits']}")
    print(f"  Average orbit size   : {summary['mean_component_size']:.2f}")
    print(f"  Singleton orbits     : {orbit_stats['singleton_count']}")
    print(f"\n  Orbit size distribution:")
    for size, count in sorted(orbit_stats["size_distribution"].items()):
        bar = "#" * min(count, 40)
        print(f"    {size:4d} | {bar} {count}")

    # ------------------------------------------------------------------ #
    # 5. Invariant family analysis
    # ------------------------------------------------------------------ #
    families = classify_states(states)
    fam_stats = family_summary(families)
    print(f"\n  --- Invariant Families ---")
    print(f"  Number of families   : {fam_stats['n_families']}")
    print(f"  Largest family       : {fam_stats['largest_family']}")
    print(f"  Mean family size     : {fam_stats['mean_family_size']:.2f}")

    # ------------------------------------------------------------------ #
    # 6. Generator ablation study
    # ------------------------------------------------------------------ #
    print("\n  --- Generator Ablation Study ---")
    ablation_results = ablation()

    # ------------------------------------------------------------------ #
    # 7. Displacement analysis
    # ------------------------------------------------------------------ #
    gen_dict = dict(
        list(zip(D4_NAMES, D4_GENERATORS))
        + list(zip(ALGEBRAIC_NAMES, ALGEBRAIC_GENERATORS))
        + list(zip(PERMUTATION_NAMES, PERMUTATION_GENERATORS))
    )
    run_displacement_analysis(gen_dict)

    # ------------------------------------------------------------------ #
    # 8. Family transition matrix
    # ------------------------------------------------------------------ #
    run_family_transitions(all_generators)

    # ------------------------------------------------------------------ #
    # 9. Visualizations
    # ------------------------------------------------------------------ #
    print(f"\n  --- Generating Visualizations → {OUTPUT_DIR} ---")

    plot_orbit_size_histogram(
        orbit_stats["sizes"],
        title=f"Orbit Size Distribution (Full Generator Set, n={len(states)})",
        output_path=os.path.join(OUTPUT_DIR, "orbit_histogram.png"),
    )

    plot_ablation_comparison(
        ablation_results,
        output_path=os.path.join(OUTPUT_DIR, "ablation_comparison.png"),
    )

    plot_component_subgraphs(
        G,
        title="State Transition Graph — Largest Components",
        output_path=os.path.join(OUTPUT_DIR, "component_subgraphs.png"),
    )

    plot_component_size_cdf(
        orbit_stats["sizes"],
        title="Component Size CDF",
        output_path=os.path.join(OUTPUT_DIR, "component_cdf.png"),
    )

    print("\n" + "="*60)
    print("  Run complete.")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
