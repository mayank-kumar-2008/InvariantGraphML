"""
generators/local_perturbations.py

Local perturbations: cyclic permutations of small cell subsets.

Unlike the global D4 symmetries, these act on a small patch
of the grid. They rarely preserve magic square constraints,
making them useful for probing the boundary of invariant families.
"""

import numpy as np
from typing import Tuple
from core.state import to_grid, to_tuple


def _cyclic_rotate(grid: np.ndarray, positions) -> np.ndarray:
    """
    Cyclically shift values at given (row, col) positions.
    positions: list of (r, c) tuples, cycled left by one step.
    """
    grid = grid.copy()
    vals = [grid[r, c] for r, c in positions]
    vals = vals[1:] + vals[:1]  # left rotation
    for (r, c), v in zip(positions, vals):
        grid[r, c] = v
    return grid


def center_rotation(state: Tuple[int, ...]) -> Tuple[int, ...]:
    """
    Cyclic rotation of the 4 central cells:
        (1,1), (1,2), (2,2), (2,1)
    """
    positions = [(1, 1), (1, 2), (2, 2), (2, 1)]
    grid = to_grid(state)
    return to_tuple(_cyclic_rotate(grid, positions))


def outer_ring_rotation(state: Tuple[int, ...]) -> Tuple[int, ...]:
    """
    Cyclic rotation of the 12 outer ring cells (clockwise order).
    Excludes the 4 corner cells for a tighter perturbation.
    """
    positions = [
        (0, 1), (0, 2),
        (1, 3), (2, 3),
        (3, 2), (3, 1),
        (2, 0), (1, 0),
    ]
    grid = to_grid(state)
    return to_tuple(_cyclic_rotate(grid, positions))


def corner_cycle(state: Tuple[int, ...]) -> Tuple[int, ...]:
    """Cyclic rotation of the 4 corner cells."""
    positions = [(0, 0), (0, 3), (3, 3), (3, 0)]
    grid = to_grid(state)
    return to_tuple(_cyclic_rotate(grid, positions))


LOCAL_GENERATORS = [center_rotation, outer_ring_rotation, corner_cycle]
LOCAL_NAMES = ["center_rotation", "outer_ring_rotation", "corner_cycle"]
