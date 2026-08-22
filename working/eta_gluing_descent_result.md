# Eta descent and collective qutrit backreaction

## Why the fusion-side metric equation was not imported literally

The suggested consistency equation

```text
T^T M_a Z_a = M_b Z_b
```

is meaningful on the fusion side because the Turaev-Viro boundary metric `M`
and full-density state `Z` are independently defined.  No corresponding
nontrivial CST metric/density has yet been derived on the new `M3 + C` carrier.
Choosing them to test `eta` would therefore be capable of choosing the answer.

The natural Hilbert-Schmidt version was still audited.  Trace preservation,
unitality and the invariant identity density hold for all 101 sampled values of
`eta`.  It has rank zero as a selector.  This agrees with the earlier finding
that unitality cannot fix a recoupling rate.

## Does the old two-trine family descend?

The original local model puts the same trine sharpness `eta` on each of two
cycle qubits.  Its nine product outcomes and product Lueder channel were tested
against the theta gluing expectation on a 101-point scan.

The strong full-basis descent condition passes only at `eta=0`.  For example:

| eta | off-range leakage | centrality defect | qutrit-to-central probability | coarse-channel theta defect |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 |
| 0.25 | 0.03125 | 0.01255 | 0.01050 | 0.04348 |
| 0.50 | 0.12500 | 0.04737 | 0.04316 | 0.16410 |
| 0.75 | 0.28125 | 0.09142 | 0.10330 | 0.31670 |
| 1 | 0.50000 | `2.9e-16` | 0.25000 | `9.5e-16` |

At the level of outcome weights rather than post-measurement dynamics, full
theta covariance occurs only at the endpoints `eta=0,1`.  The intermediate
product family therefore does not define a basis-independent interaction on
the theta network.

## The extremal endpoint is three MUBs, not the Hesse SIC

At `eta=1`, restricting the nine product-trine effects to the `M3` support gives
nine rank-one effects of trace `1/3`.  Their normalized projectors have:

```text
9 pair overlaps equal to 0,
27 pair overlaps equal to 1/3.
```

They are exactly three mutually unbiased qutrit bases.  Their operator-span
rank is seven, not nine.  Thus they are a positive normalized theta-covariant
POVM, but not the informationally complete Hesse SIC used in the earlier
existence test.  The two missing operator directions in the Hesse construction
were additional model structure.

## Minimal collective repair

Let `E_j*` be the derived three-MUB endpoint.  The smallest covariant
interpolation is the explicitly acknowledged modelling choice

```text
E_j(lambda) = (1-lambda) I/9 + lambda E_j*,  0 <= lambda <= 1.
```

Using the positive square roots as collective qutrit Kraus operators gives a
CPTP, unital, theta-covariant instrument for every `lambda`.  Selected values
are:

| lambda | total-variation response | mutual information | qutrit Bell negativity |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 1 |
| 0.25 | 0.055556 | 0.028321 bits | 0.957107 |
| 0.50 | 0.111111 | 0.111111 bits | 0.833333 |
| 0.75 | 0.166667 | 0.256091 bits | 0.610380 |
| 1 | 0.222222 | 0.528321 bits | 0 |

All 99 interior grid points have both nonzero response and retained
entanglement.  The response is exactly `2 lambda / 9`; `lambda=0` is trivial
and the rank-one endpoint `lambda=1` is entanglement-breaking.

The old product family meets this collective line only at its endpoints.  Its
exact orthogonal decomposition is

```text
best collective lambda = eta(eta+2)/3,
relative shear-breaking norm = (sqrt(2)/3) eta(1-eta).
```

The second term explains why every intermediate local product instrument fails
theta covariance.

## Verdict

The original qubit formula

```text
response = eta/3,
negativity = sqrt(1-eta^2)/2
```

is a correct one-cycle result but does not survive basis-changing cycle
networks.  Its network replacement must act collectively on the glued qutrit.
The derived three-MUB endpoint supplies a categorical/CST anchor, and its
collective unsharp family restores a broad quantum-backreaction window.

The strength `lambda` remains free.  Neither symmetry nor the natural invariant
metric fixes it.  Selecting it now requires genuinely new information: an
independently derived CST boundary density/metric, or a larger-network sewing
condition that is sensitive to `lambda`.

