"""
core/encoding.py

Encoding and decoding utilities for converting between
file formats, tuples, and numpy grids.
"""

import numpy as np
from typing import List, Tuple


def load_states_from_file(filepath: str) -> List[Tuple[int, ...]]:
    """
    Load states from a whitespace-delimited text file.

    Each line contains space-separated integers representing
    a flattened grid (row-major order).

    Returns a list of tuples.
    """
    states = []
    with open(filepath, "r") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            vals = tuple(int(x) for x in line.split())
            if vals:
                states.append(vals)
    return states


def save_states_to_file(states: List[Tuple[int, ...]], filepath: str) -> None:
    """
    Persist a list of state tuples to a text file,
    one state per line.
    """
    with open(filepath, "w") as f:
        for s in states:
            f.write(" ".join(str(x) for x in s) + "\n")


def states_to_matrix(states: List[Tuple[int, ...]], n: int = 16) -> np.ndarray:
    """
    Convert a list of state tuples into a 2D numpy matrix
    of shape (num_states, n) for downstream analysis.
    """
    return np.array(states, dtype=int)
