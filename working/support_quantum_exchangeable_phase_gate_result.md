# Quantum-exchangeable collective-phase gate

## Verdict

**The coherent extension tower exists, but it enlarges rather than closes the
cosmological state freedom.**

The actual 36-element causal action on the three top qutrits is exactly the
canonical `S3_label x S3_top` action, not merely an isomorphic group with a
matching dimension.  Its commutant is the certified

```text
4 C + 3 M3(C)
```

algebra.  Repeating the full top gives commutant dimensions

```text
n=1: 2,  n=2: 10,  n=3: 31,  n=4: 90.
```

Every partial trace `A_(n+1) -> A_n` closes; the worst basis residual is
`2.220e-16`.  An explicit generic coherent
phase extends from one through four tops with consistency residual
`1.388e-17`.  Quantum de Finetti is
therefore licensed on this repeated-top branch.

## Phase classification

Every infinite exchangeable qutrit sequence has

\[
 \rho_n=\int \sigma^{\otimes n}\,d\mu(\sigma).
\]

Simultaneous causal-label covariance makes `mu` invariant under
`sigma -> P_g sigma P_g^*`.  The extreme invariant sequences are uniform
measures on one finite `S3` orbit of a density matrix `sigma`:

\[
 \Omega_\sigma^{(n)}={1\over6}\sum_{g\in S_3}
 (P_g\sigma P_g^*)^{\otimes n}.
\]

Consequently the coherent extremal phase space is

```text
D_3 / S3,  real dimension 8,
```

not the two-dimensional classical space `Delta_2/S3`.  Taking the diagonal
of `sigma` gives the previous classical phase; the generic coherent fibre has
six additional real coordinates.

Gauge-invariant block observables cluster in every orbit phase.  A named-frame
observable instead has a persistent connected correlator equal to its
variance around the label orbit.  The generic witness gives

```text
Var_orbit(P0)  = 0.009663677
Var_orbit(X01) = 0.012370000
```

while the invariant `P_trivial` read has variance
`3.081e-33`.  Thus physical tail clustering still classifies
extreme orbit phases without selecting one.

## The coherent family hidden behind U3

Requiring even the *raw* label frame to cluster forces `sigma` to commute
with all `S3` label permutations.  It does **not** force `sigma=I/3`.  The
complete fixed family is

\[
 \sigma_s=sP_+ + {1-s\over2}P_\perp,\qquad 0\le s\le1,
\]

with eigenvalues `s,(1-s)/2,(1-s)/2`, diagonal entries `1/3`, and off-diagonal
entries `(3s-1)/6`.  Every member therefore has precisely the same classical
equality shadow

```text
U3 = (x,z) = (1/3,1/9).
```

But they are physically distinct under the invariant projector `P_+`, whose
expectation is `s`:

| state | `s` | purity | entropy (nats) | off diagonal |
|---|---:|---:|---:|---:|
| standard-sector mixed | 0 | 1/2 | log 2 | -1/6 |
| maximally mixed | 1/3 | 1/3 | log 3 | 0 |
| coherent uniform | 1 | 1 | 0 | 1/3 |

The earlier `I/27` independent-uniform state is the `s=1/3` product phase.
The earlier coherent uniform vector is the `s=1` product phase.  Their
three-top trace distance is
`0.962963`, despite their
identical `(x,z)` data.

## What infinite extendibility accomplishes

Ninety-seven deterministic positive controls from infinite product-orbit
phases span affine rank `30` inside the 30-dimensional
three-top covariant state space.  Infinite extendibility can still impose
nonlinear separability/positivity restrictions, but it supplies no affine
state-coordinate contraction at three tops.

So the state-selection hierarchy is now exact:

```text
exchangeability + causal covariance   -> D3/S3 extremal phases (8D)
physical invariant tail clustering    -> one orbit phase, still 8D
classical U3 equality data             -> coherent fibre (6D)
unbroken raw label frame               -> sigma_s family (1D)
maximum entropy                        -> s=1/3, new state premise
purity/coherent vacuum                 -> s=1,   new state premise.
```

No current append, cap, covariance, or clustering law chooses between the
last two familiar states.  The old claim that `U3` names a quantum state must
therefore be softened: it names a classical equality shadow.

Scope: this theorem concerns the repeatable full-top qutrit tower over the
fixed causal base.  Its tail notion is exchangeable ergodicity, not a
large-spacetime-distance cluster limit, and it does not create bulk quantum
backreaction.

No new state axiom was installed.
