# Higher-order jointly readable pair: kinematic pass, naive dynamical fail

## Question

The root `K2,2` diamond has only one next-birth cylinder that can read both
public completion records.  Completeness therefore forbids a centered qutrit
mode supported only on that cylinder.  Does a later CST parent supply at least
two inequivalent both-readable outcomes, after quotienting completion exchange
and newborn relabeling?

The read predicate was not approximated by set containment.  For each public
completion record it is the previously certified rule:

```text
read = old-cycle reconstruction from the restricted charge registers
       OR explicit access to that completion record.
```

## Exact census

The unordered-parent census through seven-event parents gives

| Parent stage | Parent classes | Classes with a joint-read pair | Maximum joint-read orbits | Maximum centered dimension |
|---:|---:|---:|---:|---:|
| 4 | 1 | 0 | 1 | 0 |
| 5 | 5 | 5 | 2 | 1 |
| 6 | 32 | 32 | 4 | 3 |
| 7 | 243 | 243 | 8 | 7 |

Thus the obstruction disappears immediately after one further event, and it
does so for every five-event parent—not just a specially chosen geometry.

There is a short structural proof.  Sequential growth makes the old four-event
archive a stem.  At every later parent `P`, both

```text
A = the full old archive,
P = the full current parent
```

are precursor ideals containing both completion records.  They are distinct
as soon as `|P|>4`, and their different cardinalities prevent any automorphism
from identifying them.  Hence the exchange-even joint-read coefficient space
has dimension at least one after one later birth.

## Concrete qutrit witness

For the earliest pair, let `H` be the traceless, exchange-even Hermitian mode
on the diamond Weyl line, normalized to operator norm one.  Starting from the
scalar CSG effects, use

```text
E_A = p_A I + epsilon H,
E_P = p_P I - epsilon H,
E_s = p_s I otherwise.
```

For all six positive scalar baselines the allowed positivity radius is
strictly nonzero.  On the uniform 14-outcome parent, the test
`epsilon=1/28` gives

```text
effect completeness residual                 3.33e-16
minimum effect eigenvalue                    3.57e-2
exchange residual of H                       0
selected-state expectation <H>              -1/2
maximum geometry-probability shift           1/56
strict tensor-spectator commutator            0.
```

So this is the first explicit local positive POVM in the current line that
lets the conserved diamond qutrit change a later CST growth distribution.
The earlier one-cylinder completeness obstruction was a depth-one
obstruction, not an all-depth no-go.

## The essential negative control

The obvious all-stage rule—positive response on the old stem, negative
response on the full parent, zero elsewhere—does **not** satisfy exact Bell
causality.

Take a six-event parent consisting of the archive plus two isolated later
events `x,y`.  Compare precursors

```text
A = old archive,
B = old archive + x,
```

and remove the common spectator `y`.  In the six-event parent the naive rule
assigns coefficients `(+1,0)` to `(A,B)`; in the reduced five-event parent it
assigns `(+1,-1)`.  The Bell cross-product residual is

```text
constant + linear * epsilon - epsilon^2.
```

The constant vanishes for every scalar CSG baseline, as it must.  The fixed
quadratic coefficient `-1` proves that the proposed nonzero response fails the
exact identity for every baseline, even in the two cases where its linearized
residual accidentally vanishes.

## Interpretation

This gate finds a genuine opening but also prevents us from overstating it:

```text
local kinematic backreaction capacity       YES, from stage 5 onward
positive exchange-even qutrit response      YES
naive archive-stem/full-parent dynamics     NO, Bell violation
fundamental all-stage growth law            NOT YET
```

The next problem is now sharply finite and algebraic: solve the Bell-family
equations for the coefficients on **all** exchange-even jointly readable
outcome orbits, then impose sequential sewing.  This is preferable to guessing
another response profile.  A nonzero solution would be the first credible
local decorated-CST backreaction law in the program; a zero solution would
upgrade the earlier inertness from a root accident to a Bell-causal no-go.
