# Polarization retirement/sink channel gate

## Result: operational modularity passes; the coherent cap remains state data

The temporal-line context can be removed from the active read without deleting
it.  The exact retirement dilation is

```text
|L,z> -> |z>_accessible |L>_sink.
```

It is unitary as a tensor-factor reordering, and its inverse recovers the full
polarized state.

```text
Stinespring isometry residual                  0
global recovery residual                       0
global SL2 intertwining residual                0
accessible SL2 covariance residual       1.11e-16
line-resolved Q_f squares                     244
maximum Q_f channel-square residual             0
disjoint spectator marginal residual     1.11e-16
```

The accessible channel is ordinary partial trace over the retired line.  It is
CPTP, modular covariant, and compatible with every tested pointed-double
restriction.  The sink retains the complete four-valued record, saturating the
minimum dimension needed for reversible retirement.

## The coherent-cap control

The cap

```text
E=<u| tensor I,  |u>=(1/2) sum_L |L>
```

is a coisometry but not a deterministic channel:

```text
spectral trace-preservation defect              1
E probability on uniform line state             1
E probability on orthogonal line state          0
ordinary trace-out difference on those states   0
```

Thus trace-out forgets the relative line phase, whereas `E` measures it.  The
existing retirement flag is identity on the archive and assigns both inputs
the same probability.  It cannot secretly implement `E`.

The invariant projector and its complement do define a covariant two-outcome
measurement.  `E` is its trivial-irrep branch and becomes deterministic when
the boundary state is already the uniform line state.  Selecting that branch,
however, is a new completed-boundary measurement or cosmological-state
condition.

## Bell classification

For an unread temporal-line register, register-aware Bell locality requires

```text
F_retire = rho I_line tensor I_boundary.
```

The coherent effect `E^dagger E=|u><u| tensor I` changes the witness odds by
one and therefore cannot be used as the local retirement trigger.  It is
allowed only when temporal polarization is explicitly included in a completed
boundary read.

## Consequence

```text
global append-only state    retains causal polarization in sink
accessible infrared state   forgets it and has modular covariance
coherent TQFT cap            remains a boundary outcome/state
```

This is a stronger and cleaner result than either a full pass or full failure.
The model now has a derived operational route from causal structure to modular
infrared symmetry, while preserving the recurring laws-plus-one-state shape
for coherent cosmological evaluation.

The next gate is to add the covariant invariant/complement line measurement to
the existing completed-region decoherence functional.  Both outcomes must be
retained so that forgetting them recovers ordinary sink trace-out exactly.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical first | CLEAN | Four-line Kraus completeness and one phase witness decide the distinction. |
| Observable | CLEAN | Global isometry, reduced channel, recovery, and conditional cap are separate. |
| Extra assumption | CLEAN | Independent retirement of line context and any new measurement are explicit. |
| Algorithm artifact | CLEAN | Exact finite channels, all group elements, and every rank-two restriction. |
| Effect size | CLEAN | The coherent branch probability shift is exactly one. |
| Simple alternative | CLEAN | Partial trace is the deterministic baseline. |
| Falsifier | CLEAN | A deterministic CPTP `E`, failed recovery, or failed covariance would change the verdict. |

## Reproduction

```powershell
python working/support_polarization_retirement_sink_channel_gate.py
```

Machine-readable certificate:
`working/support_polarization_retirement_sink_channel_gate.json`.

