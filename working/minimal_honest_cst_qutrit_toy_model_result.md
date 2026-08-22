# Minimal honest decorated-CST/qutrit toy model

## Purpose

This consolidates the surviving results into one finite executable model.  It
does not force a failed backreaction mechanism into the construction and does
not call a passive quantum sector “quantum gravity.”

## State space

The local model consists of

```text
causal geometry       one CST diamond followed by one seven-ideal birth
decoration            conserved interface g in Z3 x Z3
history               two natural birth orders at fixed g
quantum carrier       the projective qutrit forced by the support cocycle.
```

The incidence-flow certificate supplies the kinematic conservation law:

```text
same-sign incidence moves closed at stage 4       121032 / 121032
naive neutral moves closed                               0 / 121032
single-vertex moves closed                               0 / 157184.
```

## Quantum history law

For order histories `o,o'` and final interface `g`, use the already-classified
decorated-diamond decoherence functional

```text
D[(o,g),(o',g')]
  = delta_(g,g') p_g/2 [[1,z(g)],[z(g)*,1]]_(o,o').
```

It is strongly positive and normalized.  Its off-diagonal terms pair only
histories with the same conserved interface.  Decoration-sector quantum to
classical measure ratios are

```text
2, 1, 1, 1, 1/2, 1, 1, 1, 1/2,
```

so the interference is order one and nonclassical.

## Next CST birth

Let `q_s` be any of the six tested positive scalar CSG laws on the seven root
ideals.  The combined history kernel is

```text
D_total[(s,alpha),(s',beta)]
  = delta_(s,s') q_s D[alpha,beta].
```

Equivalently, the future geometry effects on the qutrit are

```text
E_s = q_s I_3.
```

This is not assumed as a general principle.  It is the minimal coupling left
by the exchange-equivariant Weyl-support classification: the diamond modes are
Fourier-orthogonal to the available clock/shift cylinder reads.

## Qutrit sector

The selected overlap has a positive rank-two qutrit representative with
spectrum

```text
(0,1/2,1/2).
```

The two minimal completion-read algebras are complementary Weyl MASAs.  Their
clock and shift generators fail to commute and generate

```text
Alg(X,Z) = M3(C).
```

Both conjugate orientation sectors exist; reflection exchanges them.  No
orientation selector is inserted into this finite model.

## Full audit

All six diamond parameter cells were combined with all six scalar CSG
baselines:

```text
combined models tested                           36
maximum positivity/marginal/spectator residual   2.22e-16
minimum nonclassical sector-ratio shift           1.0
qutrit generated-algebra dimension                9
maximum qutrit-induced geometry shift             5.55e-17.
```

Every combined kernel is strongly positive and normalized.  Pulling back over
the future birth recovers the diamond kernel exactly; marginalizing the
diamond histories recovers `q_s`; adding and removing a diagonal spectator
does nothing.

## What the model establishes

```text
causal sequential growth                         YES
conserved nontrivial decoration                   YES
strongly positive quantum history measure        YES
order-one decorated interference                 YES
noncommutative qutrit observable algebra         YES
register-aware spectator locality                YES
quantum modification of next geometry law        NO
full quantum gravity                             NO.
```

The accurate name is:

> a passive topological qutrit sector over conserved decorated CST.

It escapes the classical S&S assumptions on the decorated history algebra:
the state is not merely an undecorated Markov probability and it possesses
same-interface interference.  But its quantum sector does not yet gravitate.
The present model is therefore a controlled waypoint from CST toward QG, not
the endpoint.

## Which backreaction route is now justified?

The next principled route is **higher-order causal geometry**, before imposing
a cosmological boundary state.  Completeness has told us exactly what to look
for: one both-readable cylinder cannot carry a joint diamond mode, because its
coefficient has nothing local to cancel against.  The minimal new geometry is
therefore a parent with at least two distinct both-readable outcomes.  They
could carry opposite diagonal-mode coefficients while preserving
completeness.

This is a finite, falsifiable census question already determined by CST.  If
no such paired joint channel appears—or if exchange symmetry again projects
it out—then the local route is exhausted and a boundary state/effect should be
accepted as genuine cosmological input rather than disguised as bulk law.

Machine artifact:
`minimal_honest_cst_qutrit_toy_model.json`.

