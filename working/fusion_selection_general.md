# Local isolation of the Turaev--Viro event law

## Question

The exponent audit showed that full edge density is selected inside a
two-parameter power-law family.  Does this survive if the event amplitudes are
deformed arbitrarily, rather than by powers of quantum dimensions?

## Deformation class

Fix the verified full-density rank-one TV interface kernel.  For each newly
attached tetrahedron, replace its supported component by

```text
6j(closure) -> m_closure 6j(closure),
```

where the multipliers are arbitrary complex scalars.  Two spaces are tested:

1. one independent multiplier for every supported resolved Fibonacci
   closure: 15 variables, with no tetrahedral covariance assumed;
2. one multiplier for each tetrahedral-symmetry/tau-count class
   `0,3,4,5,6`: 5 variables.

Each elementary pullback equation

```text
T(m)^T w_after = alpha_move w_before
```

is linear in the multipliers and in its nonzero rate `alpha_move`.  The four
tested moves are `1 -> 3`, `2 -> 2`, and the independent vertex-swap and
pillow-return `3 -> 1` shells.

## Exact result

For the fully resolved law, the combined system has 165 equations in 19
unknowns (15 multipliers and four rates).  Its rank is 18 and its nullity is
one.  For the covariant law, the corresponding rank/nullity is `8/1` in nine
unknowns.

The unique null direction is

```text
m_closure = common constant
```

with the induced TV rate rescaling.  Therefore:

> **Fixed-kernel local-isolation theorem.**  Any closure-local Fibonacci
> tetrahedron law satisfying the four elementary full-density rank-one
> pullback equations is the Barrett--Westbury/TV law times one overall scalar,
> even before tetrahedral covariance is imposed.

This is an exact classification inside the stated deformation class, not a
linearization around TV: the pullback equations are already linear in the
arbitrary multipliers.

## Exact rank certificate

Write `t = sqrt(phi)`, so the coefficient field is contained in

```text
Q[t] / (t^4 - t^2 - 1).
```

The TV solution gives the characteristic-zero upper bounds `rank <= 18` and
`rank <= 8`.  Reduction at all four roots of the defining polynomial in each
of `F_101` and `F_181` gives ranks `18` and `8`.  A nonzero minor after good
reduction is nonzero in the number field, so these lower bounds meet the TV
upper bounds exactly.  All eight embeddings agree.

## Which move supplies the rigidity?

Exact move-by-move ranks at `F_101`, `t=15` are:

| move | resolved rank/nullity | covariant rank/nullity |
|---|---:|---:|
| `1 -> 3` | 5/11 | 3/3 |
| `2 -> 2` | 15/1 | 5/1 |
| vertex-swap `3 -> 1` | 15/1 | 5/1 |
| pillow-return `3 -> 1` | 15/1 | 5/1 |

A birth/bubble equation alone permits redistribution among resolved closure
outcomes.  Recoupling or erasure independently removes every such direction.
Thus the topological point is isolated by the relations that compare or erase
channels, not by growth alone.

## Physical implication

Exact matter dynamics cannot be obtained by merely reweighting local
tetrahedron label patterns while keeping the TV vacuum kernel and all
elementary consistency relations.  A matter sector must instead do at least
one of the following:

1. introduce framed defects, insertions, boundaries, or module-category data;
2. deform the interface kernel and transfer law jointly;
3. restrict/break some recoupling or erasure relations through causal
   structure; or
4. replace exact consistency by a controlled renormalized recursion.

The E3 defect/twist hierarchy demonstrates option 1.  The next selection
problem is therefore the joint-kernel or controlled-defect problem, not a
larger search over scalar tetrahedron weights.

## Scope

- The interface kernel is fixed to the full-density rank-one TV kernel.
- The deformation is closure-local and multiplicative on a single new
  tetrahedron.
- The four finite moves are necessary tests.  Since they already leave only
  TV, no nontrivial law in this class can satisfy a larger all-move system.
- General growing consistency remains abundant when the kernel itself is
  allowed to vary freely; this theorem does not contradict that result.

## Reproduction

```text
python working/fusion_selection_general.py
```
