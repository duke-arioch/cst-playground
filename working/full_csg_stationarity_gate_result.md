# Full positive-CSG stationarity gate

## Question

Can the complete positive classical-sequential-growth sequence

```text
lambda(varpi,m)=sum_{k=m}^varpi C(varpi-m,k-m)t_k,
t_0=1, t_k>0
```

stabilize the entire first-birth decorated cylinder law? The law has three
outcomes—unlinked, neutral linked, and nonneutral linked—and therefore two
independent ratios. Stabilizing only the total linked probability was retained
as a control, not accepted as a solution.

## Result

No. The full target is analytically impossible already from horizon two to
horizon three for every strictly positive CSG sequence.

Let `N` and `X` denote the neutral and nonneutral linked weights. Equality of
their horizon-two and horizon-three ratios is equivalent to

```text
sum_s lambda_s (C_N,s X_2 - C_X,s N_2) = 0.
```

The exact contraction gives the following coefficients (the first entry is
roundoff zero):

```text
s=(0,0)    +2.78e-17
s=(1,1)    -0.12072774463571767
s=(2,2)     0
s=(2,1)    -0.12072774463571762.
```

Consequently the condition is

```text
-0.1207277446 [lambda(1,1)+lambda(2,1)] = 0
 = -0.1207277446 (2 t_1+t_2) = 0.
```

It has no solution with `t_1,t_2>0`. The only nonnegative solution is the
degenerate no-link boundary `t_1=t_2=0`.

The multi-start positive optimization independently finds the same boundary:

```text
maximum horizon   equations/unknowns   best max log-ratio residual
3                 2/2                  2.23556e-4
4                 4/3                  8.72951e-4
5                 6/4                  2.70154e-3
```

In every case all fitted couplings hit the imposed lower bound `10^-4`; the
fit approaches the edgeless limit rather than an interior stationary law.

## Controls

- The sufficient-statistic contraction agrees with the original dense
  transfer calculation on `t_k=0.8^k` to `4.16e-16`.
- The coarse total unlinked/linked stationarity equations can be solved at
  horizons three, four, and five to at worst `6.70e-13`. Thus the optimizer
  and the geometry freedom can hide the drift if decoration composition is
  discarded.
- Exact fine decorated sewing remains intact. The failure is not a path-
  covariance failure.
- The horizon-five coarse control did not yield a nontrivial representative in
  the 24 declared restarts, but that fact is not needed for the no-go.

## Interpretation

This closes the last geometry-only normalization rescue of the present raw
decoration amplitude. General CSG weights depend only on precursor geometry;
they cannot counter the different future multiplicities of neutral and
nonneutral decorations. The obstruction is visible before the later
overdetermination even matters.

This does **not** damage the decorated kinematic carrier, incidence
conservation, fine sewing, Bell locality, or the escape from the Sorkin-Surya
no-go. It separates two questions cleanly:

```text
kinematics / interference carrier       survives
current raw amplitude as full dynamics  rejected
geometry-only CSG correction            rejected
cosmological state or changed decoration dynamics  required
```

A horizon-six holdout is therefore not licensed. The next useful move is not
another CSG fit. It is to classify the smallest admissible charge-sensitive
local deformation of the decoration amplitude, or else state explicitly a
cosmological boundary/state principle and test whether it selects a nontrivial
continuum-like sector.

## Premortem effect

The premortem forced the test to use both independent cylinder ratios and to
retain total-only fitting merely as a falsifying control. Without that gate,
the machine-precision coarse fits would have looked like success while hiding
the exact decoration obstruction.
