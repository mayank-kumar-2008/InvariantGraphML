"""
core/validation.py

Constraint validators for discrete state spaces.

The primary validator checks 4x4 normal magic square constraints:
  - Entries are a permutation of 1..16
  - All rows, columns, and main diagonals sum to 34

The design allows other constraint systems to follow the same interface:
a function that takes a tuple/grid and returns bool.
"""

import numpy as np
from typing import Tuple, Union


MAGIC_SUM_4 = 34
MAGIC_N = 4
MAGIC_SYMBOLS = set(range(1, 17))


def is_valid_magic_4x4(state: Union[Tuple[int, ...], np.ndarray]) -> bool:
    """
    Return True iff state is a valid 4x4 normal magic square.

    Checks:
      1. Exactly 16 entries.
      2. Entries are a permutation of 1..16.
      3. All 4 rows sum to 34.
      4. All 4 columns sum to 34.
      5. Both main diagonals sum to 34.
    """
    if isinstance(state, np.ndarray):
        flat = state.flatten().tolist()
    else:
        flat = list(state)

    if len(flat) != 16:
        return False

    if set(flat) != MAGIC_SYMBOLS:
        return False

    grid = np.array(flat, dtype=int).reshape(4, 4)

    if not np.all(grid.sum(axis=1) == MAGIC_SUM_4):
        return False

    if not np.all(grid.sum(axis=0) == MAGIC_SUM_4):
        return False

    if grid.trace() != MAGIC_SUM_4:
        return False

    if np.fliplr(grid).trace() != MAGIC_SUM_4:
        return False

    return True


def filter_valid(states, validator=is_valid_magic_4x4):
    """Filter a list of state tuples using the given validator."""
    return [s for s in states if validator(s)]
