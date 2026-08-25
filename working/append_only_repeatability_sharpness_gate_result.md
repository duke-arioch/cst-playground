# Repeatability and sharpness gate

## Decision

There is a clean conditional selection theorem, but append-only durability
does **not** activate it.

For the complete Hesse-invariant family

\[
F(a,b)=aE_H+b(I-E_H),
\qquad 0\le a,b\le1,
\]

exact fresh quantum remeasurement forces a nontrivial selected effect to be
either (E_H) or (I-E_H).  Fixing trace three, equivalently choosing the
rank-three branch, uniquely selects (E_H).

However, rereading a durable appended outcome is perfectly repeatable for
every (a,b).  Therefore append-only memory does not itself imply the fresh
quantum remeasurement axiom and does not derive sharpness.

## The analytical repeatability theorem

Let \(\mathcal I_0,\mathcal I_1\) be a two-outcome instrument with selected
effect (F=\mathcal I_0^*(I)).  Exact outcome repeatability requires

\[
\mathcal I_0^*(F)=F,
\qquad
\mathcal I_1^*(I-F)=I-F.
\]

The first equation and complete positivity imply that the range of every
selected-outcome Kraus operator lies in the eigenvalue-one subspace of (F).
The second implies that every rejected-outcome Kraus range lies in the
eigenvalue-zero subspace.  If both outcomes are possible, (F) must therefore
possess both eigenvalues 1 and 0.

The spectrum of (F(a,b)) is just

\[
\{a\text{ with multiplicity }3,
  b\text{ with multiplicity }6\}.
\]

Consequently the only nontrivial exactly repeatable possibilities are

\[
(a,b)=(1,0)\quad\text{or}\quad(0,1).
\]

These are sufficient as well: their Lüders instruments are projective and
repeatable.  Imposing trace three removes the rank-six complement and leaves

\[
\boxed{F=E_H}.
\]

## Machine certificate

The gate exhausted an 11-by-11 rational section of the invariant effect cone,
121 effects in total, under the complete 216-element Hesse monomial group.

- CP normalization residual: (6.66\times10^{-16}).
- Hesse covariance residual: (5.57\times10^{-16}).
- Fresh Lüders remeasurement was repeatable only at the four corners
  ((0,0),(0,1),(1,0),(1,1)).
- Removing the two trivial one-outcome corners left exactly
  ((0,1)) and ((1,0)), matching the general spectral theorem.
- Among the six trace-three grid effects, only (E_H=(1,0)) was repeatable.

## Why durable memory does not select sharpness

For arbitrary (a,b), let

\[
K_0=\sqrt a,E_H+\sqrt b,(I-E_H),
\qquad
K_1=\sqrt{1-a},E_H+\sqrt{1-b},(I-E_H).
\]

Append the outcome to a classical register:

\[
\rho\longmapsto
K_0\rho K_0^\dagger\otimes|0\rangle\!\langle0|
+K_1\rho K_1^\dagger\otimes|1\rangle\!\langle1|.
\]

Every subsequent query of that register returns the recorded outcome exactly,
regardless of whether the original effect was sharp.  All 121 effects passed
this test; the worst probability-copy residual was
(4.44\times10^{-16}), and conflicting record outcomes had residual zero.

This is the natural database-log interpretation: the measurement event occurs
once and its result is appended.  Later reads query the record rather than
rerunning the physical event.  Stable provenance therefore explains durable
rereading without implying a projective underlying measurement.

## Nondisturbance does not rescue selection

The unread Lüders channel preserves coherences between the Hesse and
complement blocks by the factor

\[
c(a,b)=\sqrt{ab}+\sqrt{(1-a)(1-b)}.
\]

This equals one exactly when (a=b).  But then (F=aI): the outcome is a
state-independent coin and contains no Hesse information.  The gate found all
11 diagonal grid points and no informative nondisturbing point.  A representative
informative effect ((a,b)=(0.7,0.2)) disturbed a coherent probe by Frobenius
distance 0.0961.

The conclusion is instrument-independent if the total channel is required to
be exactly the identity.  The identity channel has rank-one Choi matrix; a sum
of positive instrument Choi matrices can equal it only when every operation is
a scalar multiple of the identity channel.  Hence every effect is scalar.
Exact information without disturbance is impossible here.

## Premortem ledger

| check | status | note |
|---|---|---|
| analytical test first | CLEAN | The spectral theorem precedes the finite grid certificate. |
| observable well-defined | CLEAN | Fresh remeasurement, record rereading, and state disturbance are distinct observables. |
| smuggled assumption | FLAG RESOLVED | Fresh quantum repeatability is explicitly an extra axiom, not inferred from append-only memory. |
| physical vs algorithmic | CLEAN | All conclusions are CP-map identities. |
| effect size | CLEAN | The classification is exact, not statistical. |
| simplest alternative | CLEAN | A stable public record fully explains durable rereading. |
| falsifiability | CLEAN | An unsharp two-sided repeatable effect in this family would refute the spectral theorem. |

## Consequence for the research program

The route

```text
symmetry + append-only durable memory -> sharp Hesse instrument
```

is closed.  The valid conditional statement is

```text
Hesse quantum lift + fresh quantum repeatability + trace three -> E_H
```

but the middle premise is additional physics.

The next useful move should therefore not be another attempt to extract
sharpness from record semantics.  A better target is the **growth kernel
itself**: classify the finite cone of local CP append kernels satisfying
incidence conservation, register-aware Bell causality, discrete covariance,
and boundary-neutral naturality.  Its dimension will tell us whether the
growth dynamics is uniquely determined, retains a small coupling family, or
requires one genuinely new principle.

