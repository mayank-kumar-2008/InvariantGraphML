"""
invariants/invariant_metrics.py

Distance metrics between states in invariant space.

These are NOT metrics on the raw state values but on
derived invariant representations, allowing us to quantify
how "different" two states are in terms of their structural
properties rather than their specific cell values.
"""

import numpy as np
from typing import Tuple
from invariants.pair_signature import pair_distance_multiset
from invariants.geometry import geometry_signature


def pair_distance_l1(s1: Tuple[int, ...], s2: Tuple[int, ...]) -> float:
    """
    L1 distance between the sorted pair-distance multisets of two states.

    This measures how differently the two states distribute
    their complementary pairs in space.
    """
    d1 = np.array(pair_distance_multiset(s1), dtype=float)
    d2 = np.array(pair_distance_multiset(s2), dtype=float)
    return float(np.sum(np.abs(d1 - d2)))


def geometry_distance(s1: Tuple[int, ...], s2: Tuple[int, ...]) -> int:
    """
    Binary distance: 0 if the two states share the same geometry
    signature, 1 otherwise.
    """
    return 0 if geometry_signature(s1) == geometry_signature(s2) else 1


def cell_l1(s1: Tuple[int, ...], s2: Tuple[int, ...]) -> int:
    """Raw L1 distance between cell values of two states."""
    return sum(abs(a - b) for a, b in zip(s1, s2))


def cell_hamming(s1: Tuple[int, ...], s2: Tuple[int, ...]) -> int:
    """Number of positions where two states differ."""
    return sum(1 for a, b in zip(s1, s2) if a != b)
