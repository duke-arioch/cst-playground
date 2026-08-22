# Closed Pauli-transfer recursion for the tube-channel RG

## From a quadratic block to coupling coordinates

The spatial block `Q(S)` is quadratic in the two-memory superoperator `S`.
Polarize it to the symmetric bilinear product

```text
b(S,T) = [Q(S+T)-Q(S)-Q(T)]/2,
Q(S)   = b(S,S).
```

Starting from the fixed-tree and `F`-recoupling microscopic channels, closure
under `b` terminates as

```text
2 -> 5 -> 6 -> 6 dimensions.
```

The bilinear closure residual is `3.471e-17`.  A random point in the closed
space reproduces direct blocking at `2.225e-16`.  Thus a finite exact numerical
multi-coupling recursion exists; the RG does not require the full
256-dimensional superoperator space.

## Six explicit PTM coordinates

An invertible, well-conditioned Pauli-transfer chart is

```text
x0 = PTM(XY <- YX)
x1 = PTM(II <- II)
x2 = PTM(XX <- YY)
x3 = PTM(IZ <- IZ)
x4 = PTM(XI <- YZ)
x5 = PTM(IY <- ZX).
```

The chart condition number is `1.818428`.  Its quadratic flow agrees with
direct channel blocking at `3.331e-16` and has only 11 nonzero terms out of 126.

Writing `q=sqrt(5)`, the coefficients are:

```text
x0' = (65-29q)/32 x1^2
    + (-25+11q)/32 x1 x3
    + (5-q)/4 x4 x5
    - (q-1)/4 x5^2

x1' = x1^2

x2' = (47q-105)/32 x1^2
    + (65-29q)/32 x1 x3
    + (3q-5)/4 x4^2
    + (5q-13)/4 x4 x5
    + (q-2)/2 x5^2

x3' = x1 x3
x4' = 0
x5' = 0.
```

The `Q(sqrt(5))` form matches the independently computed numerical structure
tensor at `3.331e-16`.  `fusion_tube_rg_symbolic.py` then proves the resulting
recursion's marginal/transient/fixed-line hierarchy exactly.  Direct symbolic
provenance of all eleven coefficients from tube-event multiplication remains a
separate proof task.

## Physical flow and exact marginal coupling

For normalized channels, `x1=1`.  Define

```text
kappa = x3 = PTM(IZ <- IZ).
```

Then

```text
kappa' = kappa.
```

So `kappa` is exactly marginal in this blocking scheme.  The other directions
have a simple hierarchy:

- `x4,x5` vanish after one block;
- old `x0,x2` do not appear on the right-hand side and are overwritten;
- after `x4=x5=0`, `x0,x2` become affine functions of `kappa` and remain fixed.

The physical microscopic line therefore reaches the one-dimensional fixed
line after exactly two blocks:

```text
x0*(kappa) = (65-29q)/32 + (-25+11q)/32 kappa
x1*        = 1
x2*(kappa) = (47q-105)/32 + (65-29q)/32 kappa
x3*        = kappa
x4*=x5*    = 0.
```

This analytically explains the two-block fixed family and the survival of
microscopic rate information found in `fusion_tube_rate_rg.py`.

## Microscopic rate to infrared coordinate

Across 17 independent microscopic values, the nominal quartic map collapses
to a linear golden-ratio identity:

```text
kappa(r_F) = 1 - (sqrt(5)-1) r_F
           = 1 - 2 r_F/phi.
```

Its verification residual is `2.665e-15`.  Consequently

```text
r_F in [0,1]  ->  kappa in [2-sqrt(5), 1].
```

For the equal-incidence benchmark `r_F=0.448333`, `kappa=0.445830`.

The correct RG statement is therefore not that the microscopic rate flows to
a preferred number.  It is that the rate is re-expressed as an exactly
marginal infrared response coefficient, while all other physical orbit
directions are killed or slaved.

## Relation to the retained charge

The infrared fixed algebra remains

```text
span{I, Z tensor I}.
```

`kappa` controls a downstream `IZ` response, whereas `ZI` is the exactly
conserved upstream charge.  Different `kappa` values therefore change
relaxation/response without changing which classical charge survives.  The
nonzero Choi negativity found previously shows that this fixed line still has
quantum transient modes.

## Symbolic and scheme certificates

The exact Fibonacci matrix

```text
F = [[1/phi, 1/sqrt(phi)], [1/sqrt(phi), -1/phi]]
```

gives symbolically

```text
PTM(Z <- Z under F) = 2-sqrt(5).
```

Together with the fixed-tree diagonal event, this proves
`kappa(r)=1-(sqrt(5)-1)r` without numerical fitting.  SymPy also verifies
symbolically that the recognized recursion kills `x4,x5`, overwrites old
`x0,x2`, preserves `kappa`, and is fixed after two blocks.

The blocking audit tests symmetric, forward-ordered, backward-ordered, and
middle-memory `Z=+1/-1` conditioned schemes.  Every channel remains CPTP.  All
five schemes preserve `ZI` as both state and observable and obey

```text
max |kappa'-kappa| <= 1.665e-15.
```

Thus the conserved upstream charge and marginal golden coordinate are robust
across the tested schemes.  Other infrared details are not: the final
slow/equal/fast channel spread is `0.238073` for all mixed-middle orders but
`0.363161/0.441769` for `Z=+1/-1` conditioning.

## Scope and next proof

The six-dimensional closure is established numerically for the explicit
symmetric-middle prescription.  Marginality and the retained charge survive
all tested schemes, but the complete fixed channel is scheme-dependent.  The
immediate proof tasks are:

1. derive all eleven `Q(sqrt(5))` coefficients directly from symbolic
   tube-event multiplication;
2. compute invariant-space closure dimensions for the alternative schemes;
3. prove charge-conditioned marginality analytically rather than numerically.

## Reproduce

```text
python working/fusion_tube_rg_coordinates.py
python working/fusion_tube_rg_symbolic.py
python working/fusion_tube_rg_scheme_audit.py
```
