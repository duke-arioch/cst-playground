# Bell causality for normalized upper-volume weights

## Verdict

The disjoint-spectator cancellation is real but does **not** extend to full Bell causality. Among **694941** precursor-pair comparisons through stage 7, the power family `f(r)=r^alpha` has **438347** Bell-ratio violations for every nonzero `alpha` (63.077%). The only universal power is `alpha=0`.

The disconnected-spectator control passes exactly: **0 / 33915** violations.

## First exact witness

At stage 2, parent mask `2` and precursors `0`, `1` reduce to union `1`. Their normalized-upper-volume ratio changes from `3/2` in the parent to `2` after spectator removal. The spectator is not a disconnected factor.

## General positive `f(h,r)` classification

Writing `x(h,r)=log f(h,r)`, every Bell comparison is the linear equation

```text
x(h_A,r_P(A))-x(h_B,r_P(B))
-x(h_A,r_U(A))+x(h_B,r_U(B)) = 0.
```

| horizon | variables | rank | nullity | shape-only dimension | excess | only shape survives |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 0 | 2 | 2 | 0 | True |
| 2 | 5 | 1 | 4 | 4 | 0 | True |
| 3 | 17 | 8 | 9 | 5 | 4 | False |
| 4 | 53 | 38 | 15 | 5 | 10 | False |
| 5 | 155 | 134 | 21 | 5 | 16 | False |
| 6 | 438 | 407 | 31 | 5 | 26 | False |
| 7 | 1245 | 1197 | 48 | 5 | 43 | False |

The two modular ranks agree at every reported horizon. Shape-only functions always solve the equations because newborn shape is unchanged by removal of Bell spectators. The excess directions above are exact finite-domain lookup freedoms; their dimension grows as new rational `r` values enter.

## Regular functional families

For `x(h,r)=log f(h,r)`, the following exact modular tests allow either one common polynomial in `r` plus arbitrary shape constants, or a different polynomial for each shape.

| degree | common nonconstant nullity | effective shape-specific nonconstant nullity |
|---:|---:|---:|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |

A zero entry means Bell causality eliminates every nonconstant coefficient in that family; arbitrary positive constants depending only on newborn shape remain. The isolated-birth shape is removed from the effective shape-specific count because it is observed only at `r=1`; changing its polynomial coefficients merely changes its constant shape weight.

## Interpretation

`r_P(I)` measures a genuine ideal-lattice branching property and is invariant under tensor-product/disconnected spectators. Full Bell causality is stronger: spectators may be causally attached to the union of the two precursors while belonging to neither precursor. Such spectators alter the two upper intervals asymmetrically.

The unrestricted finite lookup table retains exact non-shape null directions, so this is not an all-functions theorem. However, after quotienting the constant-r isolated shape, every common and shape-specific polynomial dependence through degree five is removed. No regular low-complexity `r` law has survived; the remaining solutions assign separately tuned values to the growing set of observed rationals.

Therefore upper volume remains a useful diagnostic of multiplicity memory, but the tested evidence does not support it as fundamental Bell-causal growth data. The earlier architecture remains: exact ideal-lattice information is kinematic state, while admissible growth weights should use Bell-local precursor data unless a non-lookup analytic solution is derived.
