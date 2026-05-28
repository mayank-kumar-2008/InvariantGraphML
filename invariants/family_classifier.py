"""
invariants/family_classifier.py

Classification of magic squares into invariant families.

A "family" is an equivalence class defined by a chosen invariant
signature. States that share a family label are structurally
similar in the sense measured by that invariant.

Families are NOT the same as orbits: a family may contain
states from multiple orbits if the invariant is coarser than
the generator system, or a single orbit may span multiple
families if the generators don't preserve the invariant.
"""

from typing import Tuple, Dict, List, Any
from invariants.geometry import geometry_signature
from invariants.pair_signature import pair_signature


def combined_signature(state: Tuple[int, ...]) -> Tuple:
    """
    Concatenate geometry and pair signatures into a single
    family descriptor.
    """
    geo = geometry_signature(state)
    pair = pair_signature(state)
    return (geo, pair)


def classify_states(
    states: List[Tuple[int, ...]],
    signature_fn=combined_signature
) -> Dict[Tuple, List[Tuple[int, ...]]]:
    """
    Group states by their invariant signature.

    Returns a dict mapping signature -> list of states.
    """
    families: Dict[Tuple, List] = {}
    for s in states:
        sig = signature_fn(s)
        families.setdefault(sig, []).append(s)
    return families


def state_to_family(
    states: List[Tuple[int, ...]],
    signature_fn=combined_signature
) -> Dict[Tuple[int, ...], Tuple]:
    """Return a dict mapping each state to its family signature."""
    return {s: signature_fn(s) for s in states}


def family_summary(families: Dict[Tuple, List]) -> Dict[str, Any]:
    """
    Summary statistics over the family partition.
    """
    sizes = sorted([len(v) for v in families.values()], reverse=True)
    return {
        "n_families": len(families),
        "largest_family": sizes[0] if sizes else 0,
        "smallest_family": sizes[-1] if sizes else 0,
        "mean_family_size": sum(sizes) / len(sizes) if sizes else 0.0,
        "family_sizes": sizes,
    }
