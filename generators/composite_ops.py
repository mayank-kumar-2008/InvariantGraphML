"""
generators/composite_ops.py

Composed transformations: combinations of primitive generators.

Composing operations from different families (D4, algebraic)
may yield generators with different orbit-connectivity properties
than either alone.
"""

from typing import Tuple
from generators.d4 import rot90, rot180, flip_h, flip_v
from generators.algebraic_ops import complement


def complement_rot90(state: Tuple[int, ...]) -> Tuple[int, ...]:
    """Apply complement, then rotate 90°."""
    return rot90(complement(state))


def complement_rot180(state: Tuple[int, ...]) -> Tuple[int, ...]:
    """Apply complement, then rotate 180°."""
    return rot180(complement(state))


def complement_flip_h(state: Tuple[int, ...]) -> Tuple[int, ...]:
    """Apply complement, then flip horizontally."""
    return flip_h(complement(state))


def complement_flip_v(state: Tuple[int, ...]) -> Tuple[int, ...]:
    """Apply complement, then flip vertically."""
    return flip_v(complement(state))


COMPOSITE_GENERATORS = [
    complement_rot90,
    complement_rot180,
    complement_flip_h,
    complement_flip_v,
]
COMPOSITE_NAMES = [
    "complement_rot90",
    "complement_rot180",
    "complement_flip_h",
    "complement_flip_v",
]
