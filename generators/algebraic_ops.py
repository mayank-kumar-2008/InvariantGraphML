"""
generators/algebraic_ops.py

Algebraic transformations on grid states.

The complement operation is the canonical algebraic symmetry of
normal magic squares: replacing x with (n²+1 - x) maps any
magic square to another.

For a 4×4 magic square: complement(x) = 17 - x.
"""

from typing import Tuple


def complement(state: Tuple[int, ...], n: int = 4) -> Tuple[int, ...]:
    """
    Apply the complement transformation: x → (n² + 1 - x).

    For n=4 (4×4 magic squares): x → 17 - x.
    This is known to map valid magic squares to valid magic squares.
    """
    magic_const = n * n + 1
    return tuple(magic_const - x for x in state)


ALGEBRAIC_GENERATORS = [complement]
ALGEBRAIC_NAMES = ["complement"]
