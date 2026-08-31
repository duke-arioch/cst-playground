# Polarization-forgetting modular-descent gate

## Result: conditional emergent modular descent passes

After Fourier transforming the charge ledger to a second torus holonomy, the
pointed-double restriction map becomes

```text
Q_f |x,l> = 3^(-dim ker f) |f(x),f(l)>.
```

This is normalized double pushforward.  It composes and commutes with the full
finite mapping-class group:

```text
SL(2,3) elements                                  24
surjective restrictions through rank two          61
SL2/Q intertwining squares                      1,464
Q -> double-pushforward residual             4.44e-16
SL2/Q intertwining residual                   3.33e-16
Q composition residual                        4.44e-16
```

This upgrades the earlier result from modular compression to exact modular
naturality.  In the fixed Fourier convention,

```text
S <-> [[0,-1],[1,0]]
T <-> [[1,0],[-1,1]],
```

and these two matrices generate all of `SL(2,3)`.

## Polarization contraction

The four temporal lines carry a transitive `SL(2,3)` action.  Its positive
invariant vector is uniquely

```text
|u> = (1/2) sum_L |L>.
```

The coisometry

```text
E = <u| tensor I
```

contracts the temporal-line context and leaves the two holonomies.  It obeys
every symmetry and restriction square:

```text
forgetful SL2 naturality residual               0
forgetful Q-square residual                     0
J minus identity after line-only forgetting     1
```

Thus modular `S` remains nontrivial after forgetting only which line was
temporal.  The control behaves differently: if the complete simultaneous
mapping-class action is gauged, projected `J` equals the identity to
`6.94e-18`.  Full gauging therefore destroys the physical modular action and
is not the desired construction.

## Interpretation

The prior no-go remains true: `J` fixes none of the four temporal lines, so it
is not an invertible causal evolution of a fixed timelike boundary.

What now passes is the middle construction:

```text
retain temporal polarization       causal, but S forbidden
contract only polarization context S nontrivial and Q_f natural
gauge all mapping-class data        S becomes trivial
```

The price is precise. `E` is noninvertible; it is a cap, evaluation state, or
coarse-graining map, not unitary deletion of a durable causal record.
`SL(2,3)` covariance and positivity uniquely determine its uniform amplitudes
once the contraction is admitted, but current CST dynamics has not derived
why the temporal-line record becomes inaccessible.

This is therefore a real conditional bridge rather than an imported modular
matrix: the modular group, its action, and its compatibility with every
`Q_f` are derived algebraically.  The only remaining condition is the physical
retirement/evaluation of causal polarization.

## Next gate

Pass the explicit line register through the existing quantum retirement/sink
instrument.  If a Stinespring-unitary, spectator-local retirement produces the
same accessible contraction, modular covariance is an emergent infrared
symmetry.  If durable-record unitarity forbids it, the uniform contraction is
a discrete Hartle--Hawking/topological boundary condition.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical first | CLEAN | Rank-one four-line data and all maps through rank two decide the gate. |
| Observable | CLEAN | Coisometry, composition, intertwining, and nontriviality are separate identities. |
| Extra assumption | CLEAN | The contraction is explicitly priced as boundary evaluation/coarse-graining. |
| Algorithm artifact | CLEAN | All 24 group elements, four lines, and 61 maps are exhausted. |
| Effect size | CLEAN | Exact finite identities. |
| Simple alternative | CLEAN | Retaining the line and gauging the full group are explicit controls. |
| Falsifier | CLEAN | Any failed restriction square or trivial descended `J` would reject the construction. |

## Reproduction

```powershell
python working/support_polarization_forgetting_modular_descent_gate.py
```

Machine-readable certificate:
`working/support_polarization_forgetting_modular_descent_gate.json`.

