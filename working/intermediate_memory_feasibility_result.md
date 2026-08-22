# Intermediate-memory feasibility: `M7` and `M8`

## Result

For legal second-top growth, `M9 = M3 tensor M3` is the minimal
growth-compatible carrier in the diagonal-character/permutation class.

This is now stronger than the earlier statement that `M9` was merely the
smallest tested passing construction. Exact affine enumeration eliminates
`M7` and `M8`, and an operator-norm certificate eliminates both inequivalent
`M6` carriers.

## Exact carrier census

A covariant character carrier is a union of orbits of an affine lift of the
`S3 x S2` action on `Z3^4`. The generator relations were solved exhaustively:

```text
valid affine lifts       = 81
distinct orbit partitions = 81
```

There are only two orbit-size spectra:

```text
27 lifts: 3x1, 3x2, 4x6, 4x12
54 lifts: 3x3, 6x6, 3x12
```

Every invariant union of sizes five through nine was enumerated and its affine
rank computed exactly over `Z3`:

| Dimension | Invariant unions | Rank histogram | Inequivalent full-rank carriers |
|---:|---:|---|---:|
| 5 | 324 | `rank 2: 324` | 0 |
| 6 | 864 | `rank 2: 540, rank 3: 162, rank 4: 162` | 2 |
| 7 | 486 | `rank 2: 324, rank 3: 162` | 0 |
| 8 | 729 | `rank 2: 243, rank 3: 486` | 0 |
| 9 | 2133 | `rank 2: 189, rank 3: 1458, rank 4: 486` | 6 |

Thus neither seven nor eight characters can simultaneously be covariant and
see all four holonomy coordinates. This is an exact static obstruction, not a
failure of numerical fitting. The known off-diagonal `M6` and product `M9`
were both recovered as positive controls.

An important structural feature is that admissible dimensions are not
monotone. Adding one or two states to `M6` destroys covariance because complete
group orbits must be added. Ordinary Hilbert-space padding is therefore not a
legal character-memory extension.

## Exact `M6` inheritance obstruction

The census found two inequivalent full-rank `M6` carriers, so both had to be
checked. Write each character as `(a_i,b_i)`, where `a_i in Z3^2` is the old-top
part and `b_i in Z3^2` the newborn-top part. Marginalizing the newborn holonomy
in the phase-frame endpoint gives

```text
(F_u)_(ij) = (1/9) omega^((a_i-a_j).u) delta_(b_i,b_j).
```

Consequently, every equal-`b` fiber of size `m` contributes a rank-one block
with eigenvalue `m/9`. Both inequivalent `M6` carriers have largest newborn
fiber `m = 2`, so

```text
||F_u|| = 2/9.
```

The old theta endpoint effect has norm `1/3`. For every isometry `J`,

```text
||J* F_u J|| <= ||F_u|| = 2/9 < 1/3.
```

No `M3 -> M6` growth embedding can therefore reproduce the old theta POVM.
The certified operator-norm gap is `1/9`.

As a control, the complete three-complex-dimensional intertwiner space was
reconstructed separately for each carrier and globally optimized. Both give
the same numerical minima:

```text
best maximum entry residual = 0.05555555556 ~= 1/18
least-squares residual norm  = 0.40824829046 ~= 1/sqrt(6)
```

The analytic norm bound is the proof; these fits verify that both carrier
classes and their full equivariant embedding families were actually reached.

## Conclusion

Within the stated class:

- dimensions below five cannot have affine rank four;
- `M5` has no full-rank covariant carrier;
- the two possible `M6` carriers cannot inherit the stem POVM;
- `M7` and `M8` have no full-rank covariant carrier;
- the product `M9` is covariant and inherits the old POVM exactly.

Therefore `M9` is the minimal **functorial character memory** for this legal
growth step. Causal ancestry selects a tensor-product-sized carrier even though
the completed causet alone admits a smaller static representation.

This makes the CST lesson sharper: the memory assigned to a causet is not an
independent state space. It belongs to a compatible system over the stem order,
and exact retention of ancestral observables can force memory that static
symmetry would compress away.

## Remaining scope

This is not an absolute theorem over every quantum model. Non-character
carriers and abandoning causal equivariance remain outside the classification.
The result also does not select `lambda`.

The third-top classification answers this positively. Exact Fourier support,
not the fiber-norm bound alone, eliminates every carrier below `M27`; the
product `M3 tensor M3 tensor M3` inherits `M9` exactly. See
`third_top_functorial_memory_result.md`. The next target is an induction theorem
for arbitrary numbers of parallel legal tops.

Reproduce with:

```text
python working/intermediate_memory_feasibility.py
```
