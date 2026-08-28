# Evaluation state on the earliest quantum CST region

## Verdict

**Growth from nothing does not fix a state on the first noncommutative
past-closed regional algebra.**

The derived `A+F` algebra is

```text
2 M_1(C) + 2 M_2(C)
```

Its four blocks have canonical representation labels
`M1-d8, M1-d16, M2-d8, M2-d16`.  This removes arbitrary
eigenvector and block-ordering conventions from the comparison.

The decisive result is not merely that several informal vacuum recipes
differ.  The currently reachable, fully causal/associator-invariant
orbit-diagonal state simplex restricts to a regional family of real affine dimension
`1`.  Its central-weight
family has affine dimension
`1`.  Thus symmetry and
append kinematics leave observable regional state freedom even before any
coherent payload is admitted.

But the freedom is unexpectedly narrow.  All four size-6 orbit vertices have
one identical regional restriction, and all four size-12 vertices have
another.  The two classes have a direct relational meaning: size 6 occurs
exactly when the full-top triangle records agree, `A=F`; size 12 occurs when
`A!=F`.  The full-top swap stabilizes the aligned configurations and halves
their orbit.  Thus `x` is not an opaque fit parameter but

\[
 x=\Pr(A=F).
\]

Equivalently, if `x` is the total probability assigned to the size-6 orbits,
then

\[
 \rho_{A+F}(x)=x\rho_6+(1-x)\rho_{12},\qquad 0\le x\le1.
\]

The central weights in block order are exactly

\[
 \left(\frac{1-x}{6},\frac{1-x}{3},
 \frac{1+x}{6},\frac{1+x}{3}\right),
\]

up to residual `3.89e-16`.  Conditional
on either qubit sector, the memory spectrum is

\[
 \left(\frac{2x}{1+x},\frac{1-x}{1+x}\right).
\]

The two endpoint qubit states have trace distance
`1.000000` in both matrix
blocks: they are orthogonal.  Thus seven global parameters have collapsed to
one relational alignment probability—not to a unique vacuum.

This one-dimensional result is a reachability statement, not a covariance
theorem about all quantum states.  Allowing every positive density operator in
the full covariant commutant gives the complete `A+F` state-space
affine dimension `9`
(the expected `10-1=9`).  Existing preparation dynamics reaches only the
one-dimensional line inside that larger state space.

## Candidate constructions

The central weights are listed in the canonical block order above.

| construction | causal residual | associator residual | central weights |
|---|---:|---:|---|
| uniform resolved-label mixture | 0.00e+00 | 0.00e+00 | 0.111111, 0.222222, 0.222222, 0.444444 |
| coherent positive-cone vector | 0.00e+00 | 2.41e-02 | -0.000000, 0.000000, 1.000000, -0.000000 |
| bare neutral product label | 1.00e+00 | 0.00e+00 | 0.000000, 0.000000, 0.333333, 0.666667 |
| neutral causal twirl | 0.00e+00 | 0.00e+00 | 0.000000, 0.000000, 0.333333, 0.666667 |
| unequal invariant orbit mixture | 0.00e+00 | 0.00e+00 | 0.120370, 0.240741, 0.212963, 0.425926 |

The coherent cone and bare neutral product are useful diagnostics, but their
reported commutator residuals show whether they themselves qualify as
invariant states.  The `neutral causal twirl` and all orbit-simplex vertices
are fully invariant: they are diagonal (hence commute with every associator)
and uniform on causal group orbits.

The largest trace distance between the displayed candidate restrictions is
`0.910684`.  The largest
distance among fully invariant orbit-simplex vertices is
`1.000000`.  These
are order-one separations, not numerical ambiguity.

## What remains free

For the eight invariant orbit-simplex vertices, each canonical central weight
ranges as follows:

| regional block | minimum | maximum | span |
|---|---:|---:|---:|
| M1-d8 | 0.000000 | 0.166667 | 0.166667 |
| M1-d16 | 0.000000 | 0.333333 | 0.333333 |
| M2-d8 | 0.166667 | 0.333333 | 0.166667 |
| M2-d16 | 0.333333 | 0.666667 | 0.333333 |

At least one induced qubit block is non-maximally mixed at a reachable invariant
simplex vertex: `True`.
More strongly, the two invariant endpoint classes give orthogonal conditional
qubit states.  The existing laws therefore leave one linked degree of freedom
in sector weight and internal qubit polarization.  Since the transported `K_t` and cap
operators factor as identity on this carrier, they cannot remove this
freedom.

This is a classification result, not a choice of vacuum.  The constructive
cone completion supplies a *way to propose* an evaluation vector, while the
resolved-label mixture and neutral-label preparation supply other proposals.
Nothing in the tested CST growth/covariance architecture equates them or
selects one.  Calling the cone state derived would therefore insert the very
boundary condition the gate is testing.

The minimal honest architecture is consequently:

```text
derived append/growth law + derived regional observable algebra
                      + one positive global evaluation state
```

That last item is discrete Hartle--Hawking-like cosmological state data unless
a future cross-scale or gluing theorem fixes it.  On the currently reachable
diagonal family, `x` is its only coordinate visible to this region; it is not
a claim that the unrestricted global state has only one parameter.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | The finite invariant-state simplex is exhausted at its eight vertices. |
| Observable well-defined | CLEAN | States are compared only through their restrictions to the derived `A+F` algebra. |
| Smuggled assumptions | FLAG | “Grown from nothing” names several inequivalent preparation/evaluation rules. |
| Physical vs algorithmic | CLEAN | Block labels use invariant matrix size and representation multiplicity. |
| Effect size | CLEAN | Nonuniqueness is an affine dimension and order-one trace distance. |
| Simplest alternative | FLAG | One free boundary state explains the residual freedom without a new bulk coupling. |
| Falsifiability | CLEAN | Affine dimension zero for all invariant restrictions would have fixed the regional state. |

The FLAGS stop the construction before selecting a preferred evaluation
state or adding new bulk physics.

Reproduction:

```text
python working/support_AF_evaluation_state_gate.py
```
