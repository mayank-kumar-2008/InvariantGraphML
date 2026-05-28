"""
generators/d4.py

The dihedral group D4: rotations and reflections of a 2D square grid.

Each function takes a state tuple (row-major, 4x4) and returns
a transformed state tuple. All transformations are deterministic
and closed within the set of permutations of the grid.

Note: these transformations are NOT guaranteed to preserve magic
square constraints — that is an empirical question this toolkit
is designed to explore.
"""

import numpy as np
from typing import Tuple
from core.state import to_grid, to_tuple


def _apply(fn, state: Tuple[int, ...]) -> Tuple[int, ...]:
    grid = to_grid(state)
    return to_tuple(fn(grid))


def rot90(state: Tuple[int, ...]) -> Tuple[int, ...]:
    """Rotate 90° counter-clockwise."""
    return _apply(lambda g: np.rot90(g, k=1), state)


def rot180(state: Tuple[int, ...]) -> Tuple[int, ...]:
    """Rotate 180°."""
    return _apply(lambda g: np.rot90(g, k=2), state)


def rot270(state: Tuple[int, ...]) -> Tuple[int, ...]:
    """Rotate 270° counter-clockwise (= 90° clockwise)."""
    return _apply(lambda g: np.rot90(g, k=3), state)


def flip_h(state: Tuple[int, ...]) -> Tuple[int, ...]:
    """Reflect across the horizontal axis (flip rows)."""
    return _apply(np.flipud, state)


def flip_v(state: Tuple[int, ...]) -> Tuple[int, ...]:
    """Reflect across the vertical axis (flip columns)."""
    return _apply(np.fliplr, state)


def flip_diag(state: Tuple[int, ...]) -> Tuple[int, ...]:
    """Reflect across the main diagonal (transpose)."""
    return _apply(lambda g: g.T, state)


def flip_antidiag(state: Tuple[int, ...]) -> Tuple[int, ...]:
    """Reflect across the anti-diagonal."""
    return _apply(lambda g: np.rot90(g.T, k=2), state)


D4_GENERATORS = [rot90, rot180, rot270, flip_h, flip_v, flip_diag, flip_antidiag]
D4_NAMES = ["rot90", "rot180", "rot270", "flip_h", "flip_v", "flip_diag", "flip_antidiag"]
