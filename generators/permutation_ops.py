"""
generators/permutation_ops.py

Row and column swap operations on 4×4 grids.

Swapping rows/columns that belong to the same band
(rows 0-1, rows 2-3 for a 4x4) preserves magic square
constraints in some families. This is an empirical question
this toolkit is designed to measure.
"""

import numpy as np
from typing import Tuple
from core.state import to_grid, to_tuple


def swap_rows(state: Tuple[int, ...], i: int, j: int) -> Tuple[int, ...]:
    """Swap rows i and j (0-indexed)."""
    grid = to_grid(state).copy()
    grid[[i, j]] = grid[[j, i]]
    return to_tuple(grid)


def swap_cols(state: Tuple[int, ...], i: int, j: int) -> Tuple[int, ...]:
    """Swap columns i and j (0-indexed)."""
    grid = to_grid(state).copy()
    grid[:, [i, j]] = grid[:, [j, i]]
    return to_tuple(grid)


def swap_row_bands(state: Tuple[int, ...]) -> Tuple[int, ...]:
    """Swap the top half (rows 0-1) with the bottom half (rows 2-3)."""
    grid = to_grid(state).copy()
    grid = np.vstack([grid[2:], grid[:2]])
    return to_tuple(grid)


def swap_col_bands(state: Tuple[int, ...]) -> Tuple[int, ...]:
    """Swap the left half (cols 0-1) with the right half (cols 2-3)."""
    grid = to_grid(state).copy()
    grid = np.hstack([grid[:, 2:], grid[:, :2]])
    return to_tuple(grid)


# Canonical small swaps within bands
def swap_rows_01(state): return swap_rows(state, 0, 1)
def swap_rows_23(state): return swap_rows(state, 2, 3)
def swap_cols_01(state): return swap_cols(state, 0, 1)
def swap_cols_23(state): return swap_cols(state, 2, 3)


PERMUTATION_GENERATORS = [
    swap_rows_01, swap_rows_23,
    swap_cols_01, swap_cols_23,
    swap_row_bands, swap_col_bands,
]
PERMUTATION_NAMES = [
    "swap_rows_01", "swap_rows_23",
    "swap_cols_01", "swap_cols_23",
    "swap_row_bands", "swap_col_bands",
]
