# Overlapping completed-cap composition gate

## Question

Does the endpoint-crossing instrument remain a composable physical read when
two completed caps overlap inside the five-sector raw comparison tower?

The test must separate three operational situations:

1. repeated reading of the same cap;
2. disjoint caps, for which spacelike order independence is required; and
3. genuinely overlapping caps, which may either be ordered quantum
   measurements or order-free descriptions of one boundary.

The third distinction is essential.  Measurement disturbance is allowed in an
ordered experiment.  It is not allowed if two caps are merely alternative
refoliations or coarse-grainings of the same order-free boundary question.

## Construction

Use the five raw branch sectors `A,F,P,Q,R`.  The cap omitting sector `x` is the
normalized ray

\[
 |u_x\rangle={1\over2}\sum_{z\ne x}|z\rangle,
 \qquad P_x=|u_x\rangle\langle u_x|.
\]

Every pair of distinct caps shares three sectors, and therefore

\[
 |\langle u_x|u_y\rangle|={3\over4}.
\]

The sharp binary cap question is the PVM `(P_x,I-P_x)`.  Joint outcome
decoherence kernels are evaluated against the same pre-cap state

\[
 K_\tau^{(5)}=(1-\tau){I\over5}
                 +\tau|\Omega_5\rangle\langle\Omega_5|.
\]

This does **not** assume that a measurement leaves `tau` unchanged.  Cylinder
durability concerns unmeasured restriction; an actual measurement may disturb
the state.

## Sharp result

The ten pairs are symmetry-equivalent.  For every distinct pair,

\[
 \|[P_x,P_y]\|={3\sqrt7\over16}=0.4960783708\ldots .
\]

Consequently no order-independent joint POVM can have both sharp cap PVMs as
its marginals: two sharp binary observables are jointly measurable exactly
when their projectors commute.

The direct finite checks agree:

- repeated reading of one cap is exactly nondemolition;
- reading one overlapping cap first disturbs the other marginal by operator
  norm `0.4960783708`;
- the natural direct projector on the three common sectors differs from the
  staged sharp effect `P_x P_y P_x` by operator norm `0.6528888747`;
- disjoint tensor-factor caps commute and pull back exactly.

Thus the sharp construction passes same-cap and disjoint composition but fails
order-free overlapping composition.  This is an order-one obstruction, not a
floating-point or small-effect issue.

## Compatible unsharp construction

Now replace each sharp question by the unbiased effect

\[
 A_x(\eta)={1-\eta\over2}I+\eta P_x,
 \qquad 0\le\eta\le1.
\]

For two rank-one rays with overlap `c`, the two effects are jointly measurable
iff

\[
 \eta\left(c+\sqrt{1-c^2}\right)\le1.
\]

Here this gives the exact threshold

\[
 \eta_\ast={4\over3+\sqrt7}=0.7084973779\ldots .
\]

An explicit four-outcome POVM was constructed for every
`0 <= eta <= eta_*`.  For all ten cap pairs, five `tau` values, and four joint
outcomes:

- minimum joint-effect eigenvalue: `-2.35e-16` (roundoff);
- joint completeness residual: at most `2.22e-16`;
- cap-marginal residual: at most `5.56e-17`;
- unread CSG-diagonal residual: at most `5.56e-17`;
- joint-kernel negativity: at most `1.11e-17` (roundoff).

The endpoint-crossing interference in either marginal is multiplied by
`eta`.  At maximal compatible sharpness and `tau=1`, its probability
contribution is still

\[
 {3\eta_\ast\over8}=0.2656865167\ldots,
\]

or about `70.85%` of the sharp signal.  Compatibility therefore does not
require washing out the quantum-geometric effect.

## General overlap law

The calculation extends immediately.  In an `n`-sector tower, two normalized
omit-one-sector cap rays have

\[
 c_n={n-2\over n-1}.
\]

Their unbiased compatibility threshold is consequently

\[
 \boxed{\eta_\ast(n)
 ={n-1\over n-2+\sqrt{2n-3}}}.
\]

This is a direct quantitative connection between causal-overlap combinatorics
and quantum measurement compatibility.  It is a derived kinematic law for
this cap family, not yet a derivation of which `eta` Nature chooses.

## Verdict

**Mixed, but productive.**  The single-cap quantum geometry is not a special
noncomposable accident.  It composes exactly on disjoint regions, repeats
sharply on the same region, and admits positive compatible joint reads on
overlapping regions with a substantial retained signal.

What fails is the stronger claim that every overlapping completed cap can be
read both sharply and without an order.  The architecture must choose between:

1. **ordered/contextual caps:** retain sharp Lüders instruments and interpret
   overlap disturbance as ordinary quantum causal ordering; or
2. **order-free compatible caps:** introduce a finite-resolution joint
   instrument with `eta <= eta_*`.

The existing CST, covariance, and positivity axioms do not select that choice
or a unique `eta`.  Installing the unsharp instrument as fundamental now would
therefore be a new observer-resolution postulate.

## Next gate

Do not fit `eta`.  First test whether the raw append-and-fold maps themselves
induce a canonical joint cap effect on a genuine two-cap completion.  If they
do, compare the induced marginals with the compatible family above; this could
derive both the contextual/order-free choice and `eta`.  If they do not, the
remaining freedom is correctly classified as boundary-observer structure
rather than bulk growth dynamics.

