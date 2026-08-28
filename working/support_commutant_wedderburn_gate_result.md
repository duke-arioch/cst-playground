# Wedderburn decomposition of the completed-carrier commutant

## Verdict

**The latent quantum algebra has no uniquely selected matrix block.**

The 60-dimensional covariant commutant decomposes as

```text
3 M_1(C) ⊕ 3 M_2(C) ⊕ M_3(C) ⊕ M_6(C)
```

Its center has dimension `8`, producing
`8` canonical central sectors.  The carrier and
commutant checks close exactly:

```text
sum(d_alpha m_alpha) = 72
sum(m_alpha^2)       = 60
```

Here `d_alpha` is the symmetry-irrep dimension and `m_alpha` is the multiplicity
on which the commutant acts as a full matrix algebra.

| central block | carrier rank `d m` | memory size `m` | symmetry size `d` | algebra dimension `m^2` | type |
|---:|---:|---:|---:|---:|---|
| 0 | 2 | 1 | 2 | 1 | classical |
| 1 | 2 | 1 | 2 | 1 | classical |
| 2 | 2 | 1 | 2 | 1 | classical |
| 3 | 36 | 6 | 6 | 36 | quantum |
| 4 | 4 | 2 | 2 | 4 | quantum |
| 5 | 18 | 3 | 6 | 9 | quantum |
| 6 | 4 | 2 | 2 | 4 | quantum |
| 7 | 4 | 2 | 2 | 4 | quantum |

## Selection test

There are `5` noncommutative blocks.  Their memory
matrix sizes are `[2, 2, 2, 3, 6]`.  The smallest quantum size is
`2`, but it occurs
`3` times.  Therefore neither the
center nor matrix size identifies a unique minimal qubit/qutrit-like memory.

The central projectors themselves are canonical functions of the certified
causal/associator representation, but choosing one quantum block—or choosing a
state/effect inside its `M_m` factor—remains extra data.  Random diagonalization
was used only to expose the blocks; changing the generic central element leaves
the integer multiset `(d_alpha,m_alpha)` unchanged.

## Consequence

This closes the last symmetry-only selection route.  The architecture supplies
several legitimate finite quantum memory factors, not one distinguished
factor.  A physical selection would need additional information that already
has meaning in CST—such as support locality, a specific coarse-graining fixed
point, or a boundary state—not another arbitrary basis convention.

The honest options are now:

1. accept quantum completed boundaries over a classical Markov bulk as the
   minimal derived model; or
2. introduce and clearly name a new selection principle that chooses a central
   sector and transfers history coherence into its multiplicity factor.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Sparse exact orbit multiplication fixes the center and integer block sizes. |
| Observable well-defined | CLEAN | Center ranks and Wedderburn multiplicities are basis-independent invariants. |
| Smuggled assumptions | FLAG | Calling any one block physical requires an additional selector. |
| Physical vs algorithmic | CLEAN | A second generic central element reproduces the same block multiset. |
| Effect size | CLEAN | Matrix sizes are exact finite integers, not small numerical signals. |
| Simplest alternative | FLAG | Repeated minimal sizes show that “the smallest block” is not a selector. |
| Falsifiability | CLEAN | A single uniquely characterized noncommutative block would have passed. |

The flagged interpretation is why no memory channel is installed here.

Reproduction:

```text
python working/support_commutant_wedderburn_gate.py
```
