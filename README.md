# InvariantGraphML

**Empirical analysis of invariant structures and orbit connectivity in constrained combinatorial state spaces under transformation generator systems.**

---

## Problem Statement

When a set of transformations acts on a constrained state space, it induces a graph structure: nodes are valid states, edges connect states related by a generator. A natural question arises: does the generator set induce a *transitive* action — that is, can any valid state be reached from any other via some composition of generators?

If not, the state space fragments into orbits. These orbits reveal genuine structural distinctions that the generator set cannot bridge. Understanding orbit structure is useful in combinatorics (enumeration), machine learning (defining canonical forms and data augmentation strategies), and group theory (characterizing the generator system's closure).

This toolkit makes this question empirically tractable for any discrete constrained system.

**Primary test domain:** 4×4 normal magic squares — grids of integers 1–16 where every row, column, and both main diagonals sum to 34. There are exactly 880 such squares (in the full space). This is a well-studied combinatorial object with rich symmetry, making it an ideal benchmark.

---

## Mathematical Formulation

### State Space

Let **S** be the set of valid configurations satisfying a constraint predicate **V: S → {True, False}**. For 4×4 magic squares:

```
S = { M ∈ Perm(1..16)^{4×4} | ∀ rows, cols, diagonals: sum = 34 }
|S| = 880  (full space)
```

### Generator Set

A generator set **G = {g₁, g₂, ..., gₖ}** is a collection of functions **gᵢ: S → S** (or more precisely, **gᵢ: grid → grid**, restricted to those that map valid states to valid states).

We distinguish:

- **D4 symmetries** (rotations and reflections): geometric symmetries of the square
- **Complement**: x → 17−x, the canonical algebraic symmetry of magic squares
- **Row/column permutations**: structural rearrangements within the grid
- **Composite generators**: compositions of the above

### Transition Graph

Define the directed graph **G = (S, E)** where:

```
(s, t) ∈ E  ⟺  ∃ g ∈ G : g(s) = t  and  t ∈ S
```

Symmetrizing yields an undirected graph whose connected components are exactly the **orbits** of the generator system.

### Key Question

*Does G act transitively on S?* Equivalently: is the transition graph connected?

If not, what is the orbit structure, and which invariants distinguish the orbits?

---

## Observed Results

On a dataset of 96 valid 4×4 magic squares under the full generator set (18 generators: D4 + complement + row/column band swaps + composites):

| Metric | Value |
|--------|-------|
| States (nodes) | 96 |
| Edges | 496 |
| Connected components (orbits) | **7** |
| Largest orbit | 24 states |
| Smallest orbit | 8 states |
| Connected (transitive)? | **No** |

### Ablation Study: Generator Set vs. Connectivity

| Generator Set | Components | Largest Component |
|---------------|-----------|------------------|
| D4 only | 12 | 8 |
| D4 + complement | 9 | 16 |
| D4 + complement + band swaps | 7 | 24 |
| Full set (+ composites) | 7 | 24 |

Adding the complement operation reduces fragmentation significantly (12 → 9 components). The permutation operations further reduce it (9 → 7). Composite generators do not help beyond permutations in this dataset — suggesting the invariants blocking connectivity are deeper than any single-step combination of these generators can bridge.

### Invariant Analysis

States were classified into **3 invariant families** using a combined signature of:
- Geometric structure (corner sums, center sums, quadrant sums)
- Complement pair distance distribution (sorted Manhattan distances between each x and 17−x)

Family transition analysis showed **100% within-family transitions**: every generator-induced edge connects states within the same invariant family. This means the 3 families are strict invariants under the entire generator system — the generators cannot cross family boundaries.

The 7 orbits are a *finer* partition than the 3 families: within each family, the generators still induce 2–3 separate orbits.

---

## Interpretation

### Connection to Group Actions

If the generators form a group that acts on the state space, connected components are exactly the group-theoretic orbits. In practice, the generators here do *not* form a closed group (the set is not closed under composition in general), so the analysis is more accurately described as studying the *reachability relation* under an arbitrary generator set rather than a strict group action.

The fragmentation reveals that no finite composition of D4, complement, and band swaps can reach all 880 magic squares from a single starting point within our 96-square sample.

### Connection to Representation Learning

This analysis is directly relevant to **equivariant machine learning**. If a model is trained on magic-square-like structured data with data augmentation using these generators, the augmentation scheme will only cover the orbit of the training examples. States in other orbits represent genuinely different structural configurations — augmentation cannot produce them.

The invariant signatures defined here (pair distances, geometric structure) correspond precisely to the kinds of structural features that an ideal invariant representation should capture. A model that correctly encodes these features would naturally assign the same representation to all states within an orbit, and different representations to states in different families.

### Connection to Graph Connectivity

The transition graph is a concrete instantiation of the **Cayley graph** concept (relaxed to a reachability graph when the generator set is not a group). Connectivity corresponds to transitivity; the number of components measures the degree of fragmentation. Algorithms for connected components (BFS/DFS) directly compute orbits.

---

## Repository Structure

```
InvariantGraphML/
│
├── core/
│   ├── state.py              # State abstraction and encoding utilities
│   ├── encoding.py           # File I/O for state datasets
│   └── validation.py         # Constraint validators (magic square + generic)
│
├── generators/
│   ├── d4.py                 # Dihedral group D4: rotations and reflections
│   ├── algebraic_ops.py      # Complement transformation (x → 17-x)
│   ├── permutation_ops.py    # Row and column swap operations
│   ├── composite_ops.py      # Composed (complement ∘ D4) generators
│   └── local_perturbations.py # Local cell-cycle perturbations
│
├── graph/
│   ├── builder.py            # Graph construction from states + generators
│   ├── connectivity.py       # Connectivity statistics
│   ├── components.py         # Component extraction and labeling
│   └── orbit_analysis.py     # Orbit statistics and representatives
│
├── invariants/
│   ├── geometry.py           # Geometric invariants (corner/center/quadrant sums)
│   ├── pair_signature.py     # Complement-pair positional invariant
│   ├── family_classifier.py  # State → family classification
│   └── invariant_metrics.py  # Distance metrics in invariant space
│
├── experiments/
│   ├── magic_square_4x4.py          # Full pipeline on magic square dataset
│   ├── generator_ablation_study.py  # Compare connectivity across generator sets
│   └── invariance_breaking_search.py # Test which generators reduce fragmentation
│
├── analysis/
│   ├── displacement_analysis.py     # Generator reach in value-space
│   ├── orbit_statistics.py          # Orbit size distributions and percentiles
│   └── family_transition_matrix.py  # Cross-family transition counts
│
├── visualization/
│   ├── orbit_histograms.py   # Orbit size frequency plots
│   └── graph_plots.py        # Component subgraph and CDF visualizations
│
├── data/
│   └── magic_4x4_states.txt  # Dataset: 96 valid 4×4 magic squares
│
├── main.py                   # Entry point: full pipeline
├── README.md
└── requirements.txt
```

---

## How to Run

### Requirements

```bash
pip install -r requirements.txt
```

Requires: `numpy`, `networkx`, `matplotlib`. No other dependencies.

### Full pipeline

```bash
python main.py
```

This will:
1. Load the magic square dataset from `data/magic_4x4_states.txt`
2. Build the transition graph under the full generator set
3. Compute and report connected components (orbits)
4. Run the generator ablation study
5. Compute displacement statistics per generator
6. Compute the family transition matrix
7. Save four visualization plots to `outputs/`

### Individual experiments

```bash
# Ablation study only
python experiments/generator_ablation_study.py

# Invariance-breaking search
python experiments/invariance_breaking_search.py

# Full pipeline with reporting
python experiments/magic_square_4x4.py

# Displacement analysis
python analysis/displacement_analysis.py

# Family transition matrix
python analysis/family_transition_matrix.py
```

---

## Example Output

```
============================================================
  InvariantGraphML — 4×4 Magic Square Analysis
============================================================

  Valid magic squares: 96

  --- Graph Connectivity ---
  States (nodes)       : 96
  Edges                : 496
  Components           : 7
  Connected            : False
  Largest component    : 24
  Mean component size  : 13.71

  --- Orbit Statistics ---
  Number of orbits     : 7
  Average orbit size   : 13.71

  Orbit size distribution:
       8 | ### 3
      16 | ### 3
      24 | # 1

  --- Invariant Families ---
  Number of families   : 3
  Largest family       : 48
  Mean family size     : 32.00

  Family Transition Matrix Summary
  Families          : 3
  Total transitions : 1184
  Within-family     : 1184 (100.0%)
  Cross-family      : 0 (0.0%)
```

The **100% within-family transition rate** is the key finding: the invariant signatures defined here are exact invariants under the full generator set. Generators cannot produce states that cross family boundaries.

---

## Extending to Other Domains

The architecture is domain-agnostic. To analyze a different constrained system:

1. **Implement a validator** in `core/validation.py` (or add a new function)
2. **Generate or load your state dataset** in the `data/` directory
3. **Define generators** appropriate to your domain in `generators/`
4. **Define invariant signatures** in `invariants/`
5. Run `main.py` with your generator set and data path

The graph construction, connectivity, orbit analysis, and visualization code requires no modification.

---

## Caveats and Limitations

- **Dataset size**: The included dataset covers 96 of the 880 total 4×4 magic squares, seeded from known Frénicle standard forms. Results may differ with the full 880-square space.
- **Generator completeness**: The generator set is not exhaustive. There exist valid magic square transformations not captured here (e.g., certain element transpositions).
- **Invariant completeness**: The invariant signatures defined are sufficient to distinguish the 3 observed families but may not be minimal or complete.
- **No formal proofs**: All results are empirical. Connecting these observations to formal group theory (e.g., identifying the actual symmetry group of the magic square space) requires additional analysis beyond the scope of this toolkit.

---

*Built as a research toolkit for studying generator systems, orbit connectivity, and structural invariants in discrete constrained spaces.*
