"""
invariants/pair_signature.py

Pair-complement signature invariant for 4×4 magic squares.

In a normal 4×4 magic square, each value x has a complement 17-x.
The spatial relationship between x and its complement is an
invariant under certain transformations.

The pair signature encodes the positional structure of
complementary pairs as a sorted, canonical descriptor.
"""

import numpy as np
from typing import Tuple, FrozenSet


def _position_of(grid: np.ndarray, val: int) -> Tuple[int, int]:
    idx = np.argwhere(grid == val)
    r, c = idx[0]
    return (int(r), int(c))


def pair_displacement(state: Tuple[int, ...]) -> Tuple[Tuple[int, int], ...]:
    """
    For each complementary pair (x, 17-x) where x < 9:
    compute (row_diff, col_diff) = pos(x) - pos(17-x).

    Returns a sorted tuple of (row_diff, col_diff) pairs.
    """
    grid = np.array(state).reshape(4, 4)
    displacements = []
    for x in range(1, 9):
        r1, c1 = _position_of(grid, x)
        r2, c2 = _position_of(grid, 17 - x)
        displacements.append((r1 - r2, c1 - c2))
    return tuple(sorted(displacements))


def pair_distance_multiset(state: Tuple[int, ...]) -> Tuple[float, ...]:
    """
    For each complementary pair, compute Manhattan distance.
    Returns a sorted tuple of distances.

    This is invariant under permutations of the pair set but
    loses directional information compared to pair_displacement.
    """
    grid = np.array(state).reshape(4, 4)
    dists = []
    for x in range(1, 9):
        r1, c1 = _position_of(grid, x)
        r2, c2 = _position_of(grid, 17 - x)
        dists.append(abs(r1 - r2) + abs(c1 - c2))
    return tuple(sorted(dists))


def pair_signature(state: Tuple[int, ...]) -> Tuple:
    """
    Combined pair signature:
    (pair_displacement, pair_distance_multiset)

    Coarser than pair_displacement alone but more stable across
    geometric transformations.
    """
    return pair_distance_multiset(state)
