# Blocking-scheme audit of the marginal tube coupling

## Schemes

The baseline spatial block eliminates the middle memory of `A--B--C` in
`I/2`, averages the `AB then BC` and `BC then AB` causal orders, and traces the
middle site.  The audit compares:

```text
symmetric order, middle I/2
forward order,   middle I/2
backward order,  middle I/2
symmetric order, middle Z=+1
symmetric order, middle Z=-1.
```

All resulting maps remain CPTP.  The baseline implementation agrees with the
independent RG code exactly to reported precision.

## Robust results

Every scheme preserves the upstream charge `ZI` in both Schrodinger and
Heisenberg fixed spaces.  Final residuals are below `1.1e-13` after repeated
blocks.

The infrared response coordinate

```text
kappa = PTM(IZ <- IZ)
```

is also invariant under one block for every microscopic `r` tested:

```text
scheme            max |kappa'-kappa|
symmetric I/2      1.332e-15
forward I/2        1.332e-15
backward I/2       1.332e-15
symmetric Z=+1     1.110e-15
symmetric Z=-1     1.665e-15.
```

Accordingly all schemes give the same slow/equal/fast values

```text
kappa = 0.658536 / 0.445830 / 0.204281.
```

Exact marginality is therefore not an artifact of causal-order averaging or
of using a maximally mixed eliminated memory.

## Scheme-dependent results

The remaining fixed channel is not universal.  With a mixed middle memory,
all three order prescriptions reach their fixed families after two blocks and
retain inter-law spread `0.238073`.  Conditioning the middle charge reaches a
fixed family after one block, but changes the spread to

```text
Z=+1   0.363161
Z=-1   0.441769.
```

Thus the robust infrared data are the conserved `ZI` charge and marginal
`kappa`; transient relaxation, the other generated couplings, and distances
between fixed channels depend on how discarded charge information is treated.

## Symbolic support

For mixed-middle blocking, TP and unitality isolate the relevant Pauli-transfer
path and explain why causal order cannot change `kappa`.  Independently,
`fusion_tube_rg_symbolic.py` derives

```text
PTM(Z <- Z under F) = 2-sqrt(5)
kappa(r) = 1-(sqrt(5)-1)r
```

exactly from the Fibonacci `F` matrix.  Charge-conditioned marginality is
currently a machine-precision result and still needs a symbolic proof.

## Reproduce

```text
python working/fusion_tube_rg_scheme_audit.py
python working/fusion_tube_rg_symbolic.py
```
