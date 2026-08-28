# Genuine overlapping support-cap derivability gate

## Verdict

**A genuine two-cap completion exists, but raw append-and-fold does not derive
an order-free observer instrument.**

The fold fixes each local sharp cap and their global invariant intersection.
Those data cannot be completed to a positive joint POVM with both sharp
marginals.  A chosen causal order gives a valid sequential instrument; an
order-free read requires a separately specified compatible unsharp
instrument.

This is not a failure of the quantum-geometry construction.  It locates the
remaining freedom: the append law determines comparisons of histories, while
the rule for jointly interrogating incompatible overlapping comparisons is
observer/boundary structure.

## The genuine glued causet

Start with the certified support causet: one root, three middle events, two
full-support tops and three pair-supported tops.  Glue two copies along

```text
root + middle triangle + F + P + Q + R
```

and give them distinct full-support tops `AL` and `AR`:

```text
left  = base + AL + F + P + Q + R
right = base + AR + F + P + Q + R
```

Both nine-event regions and their eight-event overlap are past closed.  Each
nine-event region is isomorphic to the original support object.  Conditional
on the common middle stem, the union has six mutually incomparable top births,
so its natural-order space has dimension `6! = 720`.

This corrects an important possible conflation.  The previous five-sector
calculation studied two overlapping **omit-one face questions inside a single
completion**.  The present calculation studies two **overlapping physical
support subcausets**.  Both calculations remain correct, but they are different
observables and need not have the same compatibility angle.

## Raw folds

Let `P_L` average the five top orders belonging to the left support copy while
retaining the position of `AR`.  Let `P_R` do the converse.  These are the
canonical DGC append-and-fold conditional expectations on the 720 natural
presentations.

Each has rank six.  Their normalized orbit-basis overlap matrix is

\[
 C={J_6-I_6\over5}.
\]

Its singular values are one once and `1/5` five times.  Hence the common
invariant subspace is one-dimensional—the uniform union fold—and the five
nontrivial principal cosines are

\[
 c={1\over5}.
\]

The exact incompatibility is therefore

\[
 \|[P_L,P_R]\|=c\sqrt{1-c^2}
 ={2\sqrt6\over25}=0.1959591794\ldots .
\]

The result includes all 720 orders and is invariant under a change of
presentation basis.

## Why the global fold does not supply a sharp joint POVM

The union fold supplies the natural sharp conjunction

\[
 G_{++}=P_{L\cup R},
\]

the rank-one projector onto the uniform 720-history ray.  Requiring exact
sharp local marginals then forces

\[
 \begin{aligned}
 G_{+-}&=P_L-P_{L\cup R},\\
 G_{-+}&=P_R-P_{L\cup R},\\
 G_{--}&=I-P_L-P_R+P_{L\cup R}.
 \end{aligned}
\]

Completeness and both marginals are exact, but

\[
 \lambda_{\min}(G_{--})=-{1\over5}.
\]

Thus the most direct “derive the joint read from the common completion”
proposal fails positivity exactly.  This is the standard sharp-joint theorem
in concrete append-history form: two sharp PVMs possess a joint POVM only when
they commute.

## What causal ordering does provide

The two Lüders sequences are valid complete instruments:

```text
left then right
right then left
```

The first cap's marginal is exact in its own ordering.  The unread first
measurement disturbs the second by operator norm

\[
 {2\sqrt6\over25}=0.1959591794\ldots .
\]

The two ordered joint effects differ by as much as `0.192`.  Averaging the two
orders respects their exchange symmetry but merely halves the marginal
disturbance to `0.0979795897`; it does not restore the original local sharp
marginals.  DGC symmetry between the two append orders therefore cannot by
itself turn sequential measurements into a context-independent joint read.

## Compatible order-free alternative

For the unbiased effects

\[
 A_L(\eta)={1-\eta\over2}I+\eta P_L,
 \qquad
 A_R(\eta)={1-\eta\over2}I+\eta P_R,
\]

the exact joint-measurability boundary is

\[
 \boxed{\eta_\ast={5\over1+2\sqrt6}
 =0.84760423599\ldots}.
\]

An explicit blockwise four-outcome POVM was constructed at and below this
threshold.  At `eta=eta_*`:

- minimum joint-effect eigenvalue: `-7.14e-16` (roundoff);
- completeness residual: `3.47e-18`;
- both marginal residuals: `4.16e-17`;
- maximum joint decoherence-kernel negativity over `tau=0,1/2,1`:
  `6.26e-19` (roundoff);
- unread CSG diagonal and kernel marginals are exact to below `7e-20`.

The order-free instrument can therefore retain `84.76%` of the sharp cap
signal.  Positivity does not force classicalization.  But choosing maximal
compatible sharpness—or any other `eta`—is an additional observer-resolution
principle.  The union fold itself does not select it.

## What has and has not been derived

Derived here:

1. an explicit pair of overlapping, past-closed support regions;
2. both canonical local DGC folds;
3. their global invariant intersection;
4. exact sharp incompatibility and sequential disturbance;
5. the full compatible unbiased sharpness interval.

Not derived:

1. a unique measurement order;
2. a unique order-free joint POVM;
3. the value of `eta`;
4. the complete enlarged decorated-region functor.

The last qualification matters.  The proof is exact on the natural-order
multiplicity sector, and any resolved-newborn factor that tensors trivially
does not change it.  The natural union carrier has three qutrit full-top axes
and three binary partial-top axes, hence candidate dimension
`3^3 2^3 = 216`.  Its incidence reachability and full associator covariance
have not yet been certified.  A nontrivial decoration/multiplicity coupling
could add structure, although a tensor-product decoration cannot remove the
sharp obstruction.

## Architectural consequence

The correct separation is now:

```text
bulk append law:
    determines legal histories, DGC weights, and raw comparison folds

global evaluation state:
    supplies tau

observer/boundary law:
    chooses causal order or a compatible finite-resolution joint instrument
```

The next useful gate is narrow: build and certify the candidate 216-state
decorated union carrier, then test whether its associator necessarily couples
decoration to cap order.  A tensor factor leaves this result unchanged.  Only
a forced nonfactorizing coupling could derive new observer information; if no
such coupling exists, the observer fork is a theorem rather than an unfinished
calculation.

