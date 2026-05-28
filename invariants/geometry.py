"""
invariants/geometry.py

Geometric invariants of 4×4 magic squares.

These capture structural properties that are preserved under
certain transformations but not others — defining equivalence
classes over the state space.
"""

import numpy as np
from typing import Tuple


def row_sums(state: Tuple[int, ...]) -> Tuple[int, ...]:
    grid = np.array(state).reshape(4, 4)
    return tuple(int(x) for x in grid.sum(axis=1))


def col_sums(state: Tuple[int, ...]) -> Tuple[int, ...]:
    grid = np.array(state).reshape(4, 4)
    return tuple(int(x) for x in grid.sum(axis=0))


def diagonal_sums(state: Tuple[int, ...]) -> Tuple[int, int]:
    grid = np.array(state).reshape(4, 4)
    main = int(grid.trace())
    anti = int(np.fliplr(grid).trace())
    return (main, anti)


def corner_sum(state: Tuple[int, ...]) -> int:
    """Sum of the four corner cells."""
    g = np.array(state).reshape(4, 4)
    return int(g[0, 0] + g[0, 3] + g[3, 0] + g[3, 3])


def center_sum(state: Tuple[int, ...]) -> int:
    """Sum of the four central cells."""
    g = np.array(state).reshape(4, 4)
    return int(g[1, 1] + g[1, 2] + g[2, 1] + g[2, 2])


def quadrant_sums(state: Tuple[int, ...]) -> Tuple[int, int, int, int]:
    """Sum of each 2×2 quadrant."""
    g = np.array(state).reshape(4, 4)
    q1 = int(g[:2, :2].sum())
    q2 = int(g[:2, 2:].sum())
    q3 = int(g[2:, :2].sum())
    q4 = int(g[2:, 2:].sum())
    return (q1, q2, q3, q4)


def geometry_signature(state: Tuple[int, ...]) -> Tuple:
    """
    Composite geometric signature:
    (corner_sum, center_sum, sorted_quadrant_sums)

    Sorting quadrant sums removes orientation-dependent variation,
    yielding a coarser but more stable invariant.
    """
    qs = sorted(quadrant_sums(state))
    return (corner_sum(state), center_sum(state), tuple(qs))
