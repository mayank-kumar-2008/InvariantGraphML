"""
analysis/displacement_analysis.py

Analyze how generators displace states in value-space.

For each generator g and each state s in its domain (where g(s)
is also valid), compute the cell-level L1 distance between s and g(s).
This quantifies the "reach" of each generator.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
from typing import List, Tuple, Callable, Dict
from core.encoding import load_states_from_file
from core.validation import filter_valid
from invariants.invariant_metrics import cell_l1, cell_hamming


DATA_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "data", "magic_4x4_states.txt"
)


def displacement_stats(
    states: List[Tuple[int, ...]],
    generator: Callable,
    valid_set: set,
) -> Dict[str, float]:
    """
    Compute displacement statistics for a single generator
    over the valid state space.
    """
    l1_dists = []
    hamming_dists = []
    for s in states:
        t = generator(s)
        if t in valid_set and t != s:
            l1_dists.append(cell_l1(s, t))
            hamming_dists.append(cell_hamming(s, t))

    if not l1_dists:
        return {"n_valid": 0, "mean_l1": 0.0, "mean_hamming": 0.0,
                "max_l1": 0, "min_l1": 0}

    return {
        "n_valid": len(l1_dists),
        "mean_l1": float(np.mean(l1_dists)),
        "mean_hamming": float(np.mean(hamming_dists)),
        "max_l1": max(l1_dists),
        "min_l1": min(l1_dists),
    }


def run_displacement_analysis(generator_dict: Dict[str, Callable]) -> None:
    raw = load_states_from_file(DATA_PATH)
    states = filter_valid(raw)
    valid_set = set(states)

    print(f"\n{'Displacement Analysis':^60}")
    print(f"  {'Generator':<25} {'Valid':>6} {'Mean L1':>9} {'Mean Ham':>10} {'Max L1':>8}")
    print(f"  {'-'*60}")

    for name, gen in generator_dict.items():
        stats = displacement_stats(states, gen, valid_set)
        print(
            f"  {name:<25} "
            f"{stats['n_valid']:>6} "
            f"{stats['mean_l1']:>9.2f} "
            f"{stats['mean_hamming']:>10.2f} "
            f"{stats['max_l1']:>8}"
        )


if __name__ == "__main__":
    from generators.d4 import D4_GENERATORS, D4_NAMES
    from generators.algebraic_ops import ALGEBRAIC_GENERATORS, ALGEBRAIC_NAMES
    from generators.permutation_ops import PERMUTATION_GENERATORS, PERMUTATION_NAMES

    gen_dict = dict(
        list(zip(D4_NAMES, D4_GENERATORS))
        + list(zip(ALGEBRAIC_NAMES, ALGEBRAIC_GENERATORS))
        + list(zip(PERMUTATION_NAMES, PERMUTATION_GENERATORS))
    )
    run_displacement_analysis(gen_dict)
