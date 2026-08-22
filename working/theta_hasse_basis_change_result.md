# Theta Hasse basis-change and two-tube corner result

## Question

Does one Fibonacci tube-right qubit per homology generator define a physical
memory independently of the chosen cycle basis?  If not, what is the smallest
covariant replacement, and can it already be built from the tube degrees of
freedom rather than added by hand?

The test causet is the five-element theta network

```text
       4
     / | \
    1  2  3
     \ | /
       0
```

Its Hasse graph is `K_(2,3)`.  Over `Z3`, the unsigned incidence matrix has
rank four and `H1` has dimension two.  The three minimal cycles obey
`c13=c12+c23`, so the six permutations of the three causal branches generate
six distinct changes of homology basis, four containing genuine shear terms.

## Important convention correction

Homology cycles transform by `M`, while conserved holonomy reads transform by
the contragredient action `M^(-T)`.  Feeding `M` directly into the character
readout produces a false characteristic-three degeneracy.  All memory tests
below use `M^(-T)`.

## Exact classification

Diagonal character representations of `Z3^2` were exhaustively classified up
to dimension four.  Projective covariance means that every path permutation
may permute the character multiset after adding one common character, since
the latter contributes only a global phase.  Adjoint faithfulness requires the
character differences to span the full two-dimensional dual group.

The counts are:

| matrix size | faithful, path-covariant character multisets |
|---:|---:|
| 2 | 0 |
| 3 | 18 |
| 4 | 0 |

Thus `M3` is the minimal full matrix memory in this class.  A canonical path
qutrit uses the projective section

```text
(p0,p1,p2) = (c0+c1, c1, 0)
characters = ((1,1), (0,1), (0,0)).
```

It is faithful, all six path-basis changes have permutation intertwiners with
worst residual `6.74e-16`, and the joint phase/permutation commutant has
dimension one.  The generated protected algebra is therefore the full `M3`.

## What fails and what survives for two Fibonacci tubes

The factorized two-tube character square

```text
((1,1), (1,2), (2,1), (2,2))
```

implements only two of the six basis changes.  It fails precisely the four
permutations that mix the chosen generators by shears.  Therefore “one qubit
per named cycle” is not basis-independent.

However, `M2 tensor M2 = M4` contains two distinguished coordinate `M3`
corners that are faithful and covariant.  They are

```text
((1,1), (1,2), (2,2))   [exclude (2,1)]
((1,1), (2,1), (2,2))   [exclude (1,2)].
```

The first is exactly the canonical path-qutrit character triangle after adding
the common character `(1,1)`; the second is its conjugate.  The other two
rank-three coordinate corners fail.  Consequently the qutrit need not be a new
elementary label: two Fibonacci tube-right qubits can supply it if network
gluing imposes a correlated projection that removes one oppositely signed joint
weight.  An arbitrary rank-three projection is not sufficient.

## Positive backreaction control

On the resulting qutrit, the nine Weyl translates of the Hesse fiducial define
a SIC POVM.  Its effects sum to identity with residual `4.44e-16`, pairwise
projector overlaps equal `1/4` within `3.61e-16`, and all six path
permutations permute the nine outcomes within `3.72e-16`.  On the nine aligned
SIC states, the response probabilities are `1/3` on the matching outcome and
`1/12` otherwise, with total variation `2/9` and mutual information
`0.251629` bits.  The corresponding Lueder instrument is CP and normalized by
construction.

## Verdict and boundary of the claim

The theta network rejects basis-labelled independent cycle qubits, but it does
not reject the Fibonacci construction.  It selects a collective qutrit corner
inside two tube-right qubits and identifies the exact type of gluing constraint
required to reach it.

This is an exact finite-network existence and minimality result within the
tested character class.  It does not yet derive the rank-three projection from
Fibonacci recoupling, fix the trine strength `eta`, or prove arbitrary-causet
sequential-growth consistency.  The next decisive test is to construct the
two-tube gluing/conditional expectation from actual `F` and `R` data and ask
whether its image is one of the two covariant `M3` corners without inserting
the projector by hand.

