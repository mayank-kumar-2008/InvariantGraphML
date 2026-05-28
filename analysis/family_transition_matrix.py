"""
analysis/family_transition_matrix.py

Compute the transition matrix between invariant families.

Entry (i, j) counts the number of generator-induced edges
that cross from family i to family j. A block-diagonal
matrix indicates generators respect invariant boundaries;
off-diagonal entries indicate invariant-breaking transitions.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
from typing import List, Tuple, Callable, Dict
from core.encoding import load_states_from_file
from core.validation import filter_valid
from invariants.family_classifier import classify_states, state_to_family


DATA_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "data", "magic_4x4_states.txt"
)


def build_transition_matrix(
    states: List[Tuple[int, ...]],
    generators: List[Callable],
    valid_set: set,
) -> Tuple[np.ndarray, List]:
    """
    Build a family-to-family transition count matrix.

    Returns (matrix, family_keys) where matrix[i][j] is the number
    of transitions from family i to family j under any generator.
    """
    state_family = state_to_family(states)
    family_keys = sorted(set(state_family.values()))
    idx = {k: i for i, k in enumerate(family_keys)}
    n = len(family_keys)
    matrix = np.zeros((n, n), dtype=int)

    for state in states:
        fi = idx[state_family[state]]
        for gen in generators:
            target = gen(state)
            if target in valid_set:
                fj = idx[state_family[target]]
                matrix[fi, fj] += 1

    return matrix, family_keys


def print_transition_summary(matrix: np.ndarray) -> None:
    n = matrix.shape[0]
    diagonal = int(np.trace(matrix))
    total = int(matrix.sum())
    off_diag = total - diagonal

    print(f"\n  Family Transition Matrix Summary")
    print(f"  Families          : {n}")
    print(f"  Total transitions : {total}")
    print(f"  Within-family     : {diagonal} ({100*diagonal/total:.1f}%)")
    print(f"  Cross-family      : {off_diag} ({100*off_diag/total:.1f}%)")


def run(generators, label="Generator set"):
    raw = load_states_from_file(DATA_PATH)
    states = filter_valid(raw)
    valid_set = set(states)

    matrix, keys = build_transition_matrix(states, generators, valid_set)
    print(f"\n  Family transition analysis — {label}")
    print_transition_summary(matrix)
    return matrix, keys


if __name__ == "__main__":
    from generators.d4 import D4_GENERATORS
    from generators.algebraic_ops import ALGEBRAIC_GENERATORS
    from generators.permutation_ops import PERMUTATION_GENERATORS

    gens = D4_GENERATORS + ALGEBRAIC_GENERATORS + PERMUTATION_GENERATORS
    run(gens)
