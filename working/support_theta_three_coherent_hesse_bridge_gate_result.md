# Theta-three coherent append / Hesse bridge

## Verdict

**The algebraic and coherent-Haar bridge is exact with no fitted map.  The
actual finite edge-heat preparation does not share that covariance: heat and
Hesse meet automatically only at the Haar fixed point.**

## Exact edge-ledger identification

Every earlier closed three-top history maps to the theta edge ledger

```text
(k0,k1,k2),  k0+k1+k2=0
    -> lower edges (k0,k1,k2)
    -> upper edges (-k0,-k1,-k2).
```

For `F3^2`, this is a bijection of all 81 states.  All incidence boundaries
vanish, every top-edge write is a fresh inverse copy, and all six middle
permutations transport identically.  The theta path read is exactly

```text
h0 = k0-k1,
```

the existing alternating Hesse quotient, with zero label mismatches.

## The coherent Haar state is literally the old state

Prepare the first two middle-edge labels coherently with Haar amplitude and
append the inverse aggregate on the third; the top then appends the three
fresh inverse edge records.  For every possible choice of last middle event,
the resulting state is

```text
|Psi> = (1/9) sum_(k0+k1+k2=0) |k0,k1,k2; -k0,-k1,-k2>.
```

Its residual against the old three-top state is
`0.000e+00` and its birth-order residual is
`0.000e+00`.  Transporting every publication partition
and the fixed Hesse effect reproduces the old table with residual
`0.000e+00`:

| publication | archive values | purity | fibre coherence | fold success | Hesse probability | interference |
|---|---:|---:|---:|---:|---:|---:|
| none | 1 | 1.000000 | 1.000000 | 1.000000 | 0.000000 | -0.037037 |
| final_only | 1 | 1.000000 | 1.000000 | 1.000000 | 0.000000 | -0.037037 |
| stage1_snapshot | 9 | 0.111111 | 0.000000 | 0.111111 | 0.000000 | -0.037037 |
| stage2_snapshot | 9 | 0.111111 | 0.000000 | 0.111111 | 0.000000 | -0.037037 |
| both_snapshots | 81 | 0.012346 | 0.000000 | 0.111111 | 0.037037 | 0.000000 |
| full_event_broadcast | 81 | 0.012346 | 0.000000 | 0.111111 | 0.037037 | 0.000000 |

This is a genuine representation-independence check, but not a new mechanism:
the theta process is the earlier coherent closer written on edge records.

## The finite heat law fails the junction

For the actual edge coupling,

```text
tau = 0.915042744229
p = [0.600333004455, 0.199833497773, 0.199833497773].
```

If the first two automorphic births use this iid coherent heat law and the
third is the deterministic inverse closer, the six order states disagree:

```text
maximum amplitude residual   0.087966
minimum pairwise fidelity    0.838986
maximum pure trace distance  0.401266
Hesse probability range      [0.000005, 0.000005]
Hesse interference range     [-0.037032, -0.037032].
```

The Hesse probability is nevertheless order-independent to the displayed
precision because the terminal effect is `S3` invariant.  That coarse read
cannot certify DGC: the underlying pure states remain separated by trace
distance `0.401266`.

For a strictly positive label law, equality of all closer choices forces that
law to be Haar.  Finite heat approaches this junction as `tau -> infinity`,
but it is not there at the microscopic coupling.

## The available rescue is a state, not the same law

The symmetric closed state

```text
amplitude(k0,k1,k2) proportional to
sqrt(mu(k0) mu(k1) mu(k2)),  with k0+k1+k2=0
```

is exactly `S3` invariant, residual `0.000e+00`.
But sequentially preparing it requires conditional/Doob factors derived from
the global closure distribution.  It is a correlated boundary-state choice,
not the homogeneous iid edge-birth kernel.  It retains Hesse interference
`-0.036766` with fold success
`0.562032`.

This leaves a sharp classification:

```text
coherent Haar + local closer       covariant; exact old Hesse table
finite iid heat + local closer     local per order; fails DGC across orders
correlated heat boundary state     covariant; additional state data
passive classical heat channel     covariant; no Hesse coherence.
```

Neutral spectator ratios pass `486` comparisons with residual
`1.776e-15`; the asymmetric control fires at
`1.805003`.

## Meaning

The new incidence arm and old quantum arm are now joined kinematically and at
the Haar state, but not at the current finite heat coupling.  The provenance
fibre and its publication/decoherence behavior are representation-independent.
What remains undetermined is the state-selection mechanism that would place
the universe at, or drive it toward, the coherent Haar junction.

Nothing is adopted into the programme.  The premortem prevents us from calling
ordinary probabilistic mixing toward Haar the required quantum mechanism:
classical convergence of probabilities does not guarantee survival of fibre
coherence.  The next useful gate is a coherent blocking/RG test asking whether
append composition drives the finite heat isometries toward the Haar closer
while retaining coherence and covariance, rather than merely dephasing to a
classical Haar distribution.

Reproduce with:

```text
python working/support_theta_three_coherent_hesse_bridge_gate.py
```
