# CST-derived CP instrument: sewing gate

## Construction

On the one-edge incidence orbit `q in G=Z3 x Z3`, define

```text
K_phi |q> = sqrt(P_CST(phi|q)) |q+phi>,
```

where `P_CST` is obtained by normalizing the squared one-link event weights at
fixed `q`.

## Local gates

Everything local passes:

| Gate | Residual |
|---|---:|
| CPTP completeness | `2.22e-16` |
| CST Born probabilities | `1.11e-16` |
| incidence update `q -> q+phi` | `1.11e-16` |
| unread spectator marginal | `1.11e-16` |
| spectator-operation commutator | `5.56e-17` |
| disjoint-edge commutator | `0` |

The canonical system dimension is nine. The nonselective Choi rank, Kraus-span
rank, and mark-probability matrix rank are all nine. This demonstrates full
use of the construction, although it does not prove that every alternative
quantum realization needs a nine-dimensional system.

## First substantive sewing square

Start with one parent carrying charge `q`. Two incomparable children receive
marks `phi` and `psi`. General covariance requires the fine labeled history to
be independent of which child is born first.

The original unnormalized CST amplitudes obey

```text
w(phi|q) w(psi|q+phi)
  = w(psi|q) w(phi|q+psi)
```

to `5.55e-17`. The charge-dependent factors telescope exactly.

The locally normalized Kraus amplitudes do not:

```text
maximum amplitude defect       0.0850727
maximum probability defect     0.0587011
operator-square defect         nonzero.
```

A worst witness is

```text
q=(0,2), phi=(0,0), psi=(0,1)
left amplitude/probability     0.302469 / 0.0914876
right amplitude/probability    0.387542 / 0.150189.
```

## Cause

The one-link squared-amplitude normalizers are

```text
Z(0)=1.1619353,
Z(q)=1.9074661  for q != 0.
```

Their range is `0.745531`. Dividing by `sqrt(Z(q))` at every step inserts a
path-dependent factor: the two birth orders generally pass through different
intermediate charge orbits. CPTP normalization therefore destroys a cocycle
identity that the raw CST amplitude already possessed.

If the individual child marks are erased and only their total is retained,
the two public-total CP maps agree to `5.55e-17`. That is not an acceptable
repair: the decorated event log contains which child received which mark, so
the coarse total hides a genuine general-covariance defect.

## Decision

```text
one-edge CP instrument                       PASS
spectator/Bell locality                      PASS
disjoint supports                            PASS
raw CST shared-parent square                 PASS
locally normalized fine-history square       FAIL
total-mark-erased square                     PASS BUT TOO COARSE
coherent phase extension                     NOT REACHED
growth instrument accepted                   NO.
```

## Premortem lesson

The tested modelling choice was per-support conditional normalization. It was
not part of the original raw CST amplitude. The raw-amplitude control isolates
that normalization—and not incidence addition, locality, or phase choice—as
the source of failure. No phase decoration should be attempted before this
kinematic square is repaired.

## Corrected direction

The natural CP object associated with one particular growth event is
trace-nonincreasing, not independently trace preserving:

```text
L_phi |q> = c w(phi|q) |q+phi>,
sum_phi L_phi^dagger L_phi = c^2 diag Z(q) <= I.
```

A formal completion can add

```text
L_empty |q> = sqrt(1-c^2 Z(q)) |q>,
```

while successful marked paths retain the exact raw CST sewing identity. But
the meaning of `empty` and the constant `c` must come from the complete set of
competing legal births; inserting them by hand would add an external rejection
clock.

The next legitimate gate is therefore **global event completeness**: assemble
all legal birth supports and marks at the first two stages as one
trace-preserving instrument, while leaving each individual birth operation
subnormalized. Test whether CST/CSG Markov sums supply a parent-independent
completion and preserve the fine labeled covariance square. A failure would
locate the obstruction in stepwise Markov normalization itself.

Reproduction:

```text
python working/cst_derived_cp_instrument.py
```

