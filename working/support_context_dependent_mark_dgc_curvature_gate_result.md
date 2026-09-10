# Context-dependent mark-law DGC curvature gate

## Question

Can the actual charge-conditioned one-edge law `P(phi|q)` replace the iid
newborn type state in the symmetric D41 endpoint-kernel theorem without adding
new dynamics?  If not, can any fixed endpoint-only asymmetric kernel repair
the two-birth diamond?

For two spacelike births from one shared predecessor,

```text
A(q;phi,psi) = P(phi|q) P(psi|q+phi)
B(q;phi,psi) = P(psi|q) P(phi|q+psi).
```

This is an internal obstruction test only.  No compensator is admitted to the
programme by this gate.

## Result

**Direct join: FAIL.**  The conditional mark law is not two-birth flat.
Of 729 charge/mark triples, 144 have nonzero curvature at
tolerance 1e-10; among the 648 distinct-mark
triples, 144 are nonflat.  The maximum absolute log
curvature is 0.49568872871, with symmetric relative
path residual 0.485782531308.

The worst witness is

```text
q   = (0, 1)  [index 1]
phi = (2, 2)  [index 8]
psi = (0, 2)  [index 2]
A   = 0.00185188470884631
B   = 0.003040106691692474
B/A = 1.64162848647
```

The symmetric D41 factor cannot help: it occurs identically in both birth
orders and cancels from the equality.

## Strengthening control: the raw decorated transfer is flat

The failure is **not** curvature of the underlying decorated event amplitude.
Reconstructing the source weights before row normalization gives maximum
two-birth residuals

```text
complex amplitude: 5.551e-17
positive weight:   1.388e-17
```

The source has the multiplicative-potential form

```text
W(q,phi) = af(phi) cf(phi) cf(q+phi)/cf(q),
```

so the `cf` factors telescope and the two orders commute.  Writing
`P(phi|q)=|W(q,phi)|^2/Z(q)`, the measured curvature obeys

```text
log(A/B) = log[Z(q+psi)/Z(q+phi)]
```

to residual 1.499e-15.  Here the nine
row partitions have max/min ratio
1.64162848647, exactly the worst
path ratio.  The obstruction is therefore caused entirely by normalizing the
mark draw separately in each charge context.

Indeed this part is analytic at every depth.  For any sequence of marks,

```text
product_i W(q+s_(i-1),phi_i)
  = [product_i af(phi_i)cf(phi_i)] cf(q+sum_i phi_i)/cf(q),
```

which depends on the multiset and total of the marks, not their ordering.
This is all-depth permutation-flatness of the **raw mark factor**, not yet a
proof of normalization or DGC for the combined geometry-growth law.

**Any fixed endpoint-only repair: FAIL.**  Even allowing an asymmetric factor
`n(phi,psi)`, its required ratio `n(phi,psi)/n(psi,phi)=B/A` must be independent
of `q`.  It is context-dependent for 72 of
72 distinct ordered mark pairs.  The largest log-ratio spread
is 0.991377457421, a multiplicative range factor of
2.69494408758, for
`phi=(0, 2)`, `psi=(1, 2)`.

## Important control

A context-dependent local correction is algebraically possible.  The bounded
Barker-like choice

```text
n_q(phi,psi) = B/(A+B),   n_q(psi,phi) = A/(A+B)
```

equalizes this one diamond to residual 6.939e-18.  Its
values range from 0.378554367173 to
0.621445632827, with maximum displacement
0.121445632827 from one half.
This does **not** derive the correction: infinitely many local corrections
exist, and none has yet passed general normalization, register-aware Bell
causality, causet covariance, or all-depth path independence.

## What the gate establishes

The existing pieces do not compose by merely replacing the iid D41 type state
with the separately normalized incidence-mark state.  Nor can a fixed kernel
of the two birth marks alone make that factorization compose.  But the raw
decorated transfer already carries the needed flatness.  The live possibility
is consequently narrower and better motivated: normalize a **joint** append
law on geometry plus durable charge/archive state while preserving the source
coboundary, rather than inventing an independent endpoint compensator.

This is a finite shared-predecessor obstruction.  It rejects the direct and
fixed-endpoint joins; it does not reject every possible contextual joint law.

## Premortem ledger

- Analytic identity specified before evaluation: CLEAN.
- Full normalized two-path weights used: CLEAN.
- Symmetric, fixed asymmetric, and contextual rules separated: CLEAN.
- Exhaustive deterministic evaluation; no fit or seed: CLEAN.
- Curvature and ratio effect sizes reported: CLEAN.
- Raw source transfer and context-dependent counter-controls exhibited: CLEAN.
- Explicit pass conditions registered: CLEAN.
