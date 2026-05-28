"""
core/state.py

State abstraction for constrained combinatorial systems.
Provides encoding utilities and a generic State wrapper.
"""

import numpy as np
from typing import Tuple, Union


def to_tuple(grid: np.ndarray) -> Tuple[int, ...]:
    """Flatten a 2D numpy grid into a 1D hashable tuple."""
    return tuple(grid.flatten().tolist())


def to_grid(state: Tuple[int, ...], shape: Tuple[int, int] = (4, 4)) -> np.ndarray:
    """Reconstruct a numpy grid from a flattened tuple."""
    return np.array(state, dtype=int).reshape(shape)


def grid_copy(grid: np.ndarray) -> np.ndarray:
    """Return a fresh copy of a grid."""
    return grid.copy()


class State:
    """
    Generic wrapper around a discrete constrained state.

    Internally stores as a numpy grid; exposes a hashable tuple key
    for graph construction and set membership.
    """

    def __init__(self, data: Union[np.ndarray, Tuple[int, ...]],
                 shape: Tuple[int, int] = (4, 4)):
        if isinstance(data, np.ndarray):
            self.grid = data.astype(int)
            self.key = to_tuple(self.grid)
        else:
            self.key = tuple(int(x) for x in data)
            self.grid = to_grid(self.key, shape)
        self.shape = shape

    def __hash__(self):
        return hash(self.key)

    def __eq__(self, other):
        return self.key == other.key

    def __repr__(self):
        return f"State({self.key})"
