# Exact determinantal gate: premise falsified

> **Further superseded.** Natural-label covariance subsequently showed that
> this rank-nine PSD question constrains a gauge-dependent serialization bond,
> not invariant causal-cut memory. The exact affine correction below remains
> mathematically valid, but the SOS/PSD continuation is no longer the preferred
> physical gate.

## Outcome

Exact determinantal elimination cannot establish the constructive `M9` no-go,
because constructive rank-nine affine completions actually exist.

## Exact rational reduction

All unit-diagonal, overlap-window, local constructive, reflection, and
positivity-forced-kernel equations were built with integer coefficients. A
rank-revealing QR selected an independent subsystem; its solution was
rationally reconstructed and then verified against all 722 original equations
over `Q` exactly.

```text
symmetric C4 variables                 300
exact affine rank                      199
exact affine dimension                 101
forced kernel rank                       3
particular denominator LCM             945
null-basis denominator LCM            1890.
```

Transpose symmetry block-diagonalizes the canonical unfolding:

```text
symmetric parity block                21 x 10
antisymmetric parity block            15 x 6.
```

The symmetric block sees all 101 affine directions; the antisymmetric block
sees 65.

## Correct determinantal count

The earlier full-ambient codimension `(36-r)(16-r)` is inapplicable. In the
parity-restricted space the minimum codimensions are

| Total rank | Minimum codimension | Minimizing split | Expected intersection dimension |
|---:|---:|---:|---:|
| 9 | 94 | `7+2` | 7 |
| 10 | 78 | `7+3` | 23 |
| 11 | 62 | `8+3` | 39 |
| 12 | 48 | `8+4` | 53 |

The previously searched `6+3` rank-nine stratum has codimension 96 and
expected dimension five.

## Constructive counterexamples to affine obstruction

Equality-only polishing supplies explicit machine-precision rank-nine points:

| Split | Equality residual | MPO ranks | Minimum eigenvalue |
|---:|---:|---:|---:|
| `6+3` | `8.88e-16` | `[4,9]` | `-0.0579` |
| `7+2` | `2.00e-15` | `[4,9]` | `-0.0523` |

They are not physical because they are nonpositive, but they prove that the
affine space meets the determinantal variety. A Gröbner calculation seeking
the unit ideal would therefore be solving a false premise.

## Positivity census

All parity allocations of total bond nine were searched with PSD penalties:

| Split | Gate residual | Minimum eigenvalue | Pass |
|---:|---:|---:|---:|
| `3+6` | `2.40e-4` | `-8.47e-5` | no |
| `4+5` | `7.23e-4` | `-2.71e-4` | no |
| `5+4` | `1.51e-4` | `-4.63e-5` | no |
| `6+3` | `1.66e-4` | `-6.08e-5` | no |
| `7+2` | `3.01e-4` | `-1.10e-4` | no |
| `8+1` | `3.13e-4` | `-1.08e-4` | no |
| `9+0` | `3.59e-4` | `-1.09e-4` | no |

This is a complete parity census but only a one-start numerical search outside
the already studied `6+3` split. It is evidence, not a no-go.

Six exact affine `6+3` samples have minimum eigenvalues from `-0.0463` to
`-0.0795`. Every principal minor through order six is positive in every
sample. Thus their failure of PSD is a collective high-dimensional defect,
not an entrywise or low-order correlation violation.

## Decision

```text
affine rank-nine constructive completion         EXISTS
positive rank-nine constructive completion       NOT FOUND
affine/determinantal M9 obstruction               FALSE
PSD-semialgebraic M9 obstruction                  OPEN
```

The next exact tool must include inequalities: an SOS/Positivstellensatz or
interval-global certificate on the rank-nine variety. Pure determinantal
elimination is now closed for a positive reason—it found the premise false.
