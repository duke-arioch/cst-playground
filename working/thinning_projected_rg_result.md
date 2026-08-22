# Projected uniform-thinning RG: finite-horizon result

## Question

After exact uniform thinning leaves the CSG family, project the complete
unlabeled induced-causet distribution back to the nearest CSG law. Linearize
this operation around low-density transitive percolation (TP), using

```text
delta_k = log(t_k) - k log(t_1).
```

Does a non-geometric perturbation grow under repeated coarse-graining, thereby
providing a freely adjustable classical backreaction channel?

## Controls and correction to the first calculation

All unlabeled causets through source size `N=7` were included. Hellinger
distance is the primary projection metric; Euclidean probability distance is
a control. Central differences used steps `0.02` and `0.04`. Normalization
errors are at most `1.1e-15`, all optimizations succeeded, and the largest
baseline projection TV distance is `0.002853`.

The natural tangent map is rectangular,

```text
J_N : (delta_2,...,delta_(N-1)) -> (delta'_2,...,delta'_(N-2)),
```

because thinning removes one source coupling. Holding the top source
coordinate fixed makes an artificial square map and can hide a source
direction. The calculation was therefore repeated with the full rectangular
maps before composing `7 -> 6 -> 5 -> 4 -> 3`.

An independent exact `4 -> 3` diagonal reconstruction gives

```text
J_perp(s) = 1 - (5/2)s + 6s^2 - (1877/108)s^3 + O(s^4),
delta'_2(TP) = (2/3)s - (31/18)s^2 + O(s^3).
```

Thus the transverse direction is weakly irrelevant at finite positive
density, becomes marginal as `s -> 0`, and TP itself is not invariant.

## Result

The largest singular norm of the first Hellinger step can slightly exceed one,
but this is non-normal transient amplification, not a relevant eigenmode. All
square-map spectral radii are below one, and the amplification disappears on
composition:

| `s` | Hellinger `7->6` | Hellinger `7->3` | Euclidean `7->3` | Hellinger-generated final `delta_2` |
|---:|---:|---:|---:|---:|
| 0.02 | 0.9892 | 0.8520 | 0.8424 | 0.0248 |
| 0.05 | 1.0258 | 0.6840 | 0.6600 | 0.0557 |
| 0.10 | 1.0585 | 0.4945 | 0.4546 | 0.0939 |

The leading input direction of the complete Hellinger cascade has respectively
`99.6%`, `97.7%`, and `89.8%` of its squared weight in

```text
delta_2 = log(t_2/t_1^2),
```

with the remainder mainly in `delta_3`. Higher coupling cumulants are rapidly
forgotten. The Euclidean control agrees on cumulative contraction and the
dominant coordinate, although its rare-sector high-order coordinates become
finite-difference unstable and should not be interpreted dynamically.

## Decision

No freely relevant non-geometric direction is observed in the finite
`N=7 -> 3` projected cascade. At the same time, TP is not an RG trajectory:
coarse-graining generates a nonzero low-order transverse displacement even
when the source lies exactly on TP.

The surviving classical possibility is therefore narrower than an arbitrary
archive-dependent deformation. It is a **driven, near-marginal running
trajectory**, concentrated in the pair cumulant `delta_2` with a smaller
three-body component, rather than a freely growing parameter.

For decorated CST this means that high-order archive information is not a
stable independent backreaction channel in this test. To influence the
effective growth law across scales, a conserved archive must coherently source
the low-order `delta_2/delta_3` channel at every scale. Merely possessing a
conserved sector is insufficient.

## Scope and next gate

This is a finite-horizon projected calculation, not a continuum theorem.
Because `J_perp(s) -> 1` in the sparse limit, it cannot decide an
`N -> infinity` flow with density such as `s_N ~ log(N)/N`. Nor does the
linear calculation establish a nonlinear fixed or running trajectory; solving
the local affine fixed-point equation sends several cells outside the tangent
regime.

The next minimal gate is therefore nonlinear: iterate Hellinger-projected
thinning in the reduced low-order coordinates, with a running sparse density,
and then test the resulting induced-causet interval profile. If the driven
trajectory returns effectively to TP or retains TP's interval-profile failure,
the remaining classical archive-backreaction route closes. If it repairs that
profile robustly, it supplies the first concrete effective growth law for the
decorated theory.

Machine-readable results are in `thinning_projected_rg.json`,
`thinning_projected_rg_full.json`, and
`thinning_projected_rg_analysis.json`.
