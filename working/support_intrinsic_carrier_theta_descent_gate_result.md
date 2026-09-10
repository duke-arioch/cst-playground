# Intrinsic 24-carrier theta descent gate result

## Verdict

**PASS local observer recovery, FAIL literal M4 continuity: the section-free Haar marginal of the intrinsic 24-state phase frame is an internally covariant bundle of eight exact old-M3 qutrit observers.  Two overlapping theta charts sew into four six-state projective-decoration-axis sectors. No causal-equivariant linear section exists, and no scalar internal read contains the old four-path M4 character simplex.**

## Exact local comparison

The independently intrinsic full-`F3^2` theta character problem has joint
group order `288`, orbit sizes `1, 8, 24, 48`, linear spans `0, 2, 4, 4`, and

```text
dim Z^1 = 4,
dim B^1 = 4,
dim H^1 = 0.
```

The size-eight orbit spans the unique proper nonzero invariant subspace `T`,
of dimension two.  A carrier with translation stabilizer `T` is a union of
nine-point `T`-cosets and needs at least three quotient points to span the
remaining two dimensions, hence has size at least 27.  With zero translation
stabilizer, vanishing `H^1` translates projective covariance to literal
covariance, whose minimum faithful orbit has size 24.  Thus the proper faithful
projective minimum is also 24.  But restricting the
global carrier through a linear section is not canonical.  For every one of
the four theta subgraphs, the nine sections split exactly as

| distinct projected characters | number of sections |
|---:|---:|
| 16 | 3 |
| 17 | 3 |
| 24 | 3 |

Only the last three can be coordinate-matched to the local intrinsic orbit,
and **none of the nine sections is equivariant under the theta's causal
`S3`**.  Existence of a favorable section is therefore not natural descent.

## Canonical Haar descent

Summing the 729 global phase effects over the nine holonomies invisible to a
theta chart is section-free.  On every chart the resulting 81-outcome POVM:

- is normalized to residual below `2.331e-15`;
- partitions the carrier into eight blocks of rank three;
- has nine distinct qutrit effects on each block, each repeated exactly nine
  times before identical-effect coarse graining;
- and generates `dim = 72 = 8 x 3^2`, namely
  `M3 direct-sum ... direct-sum M3` over the eight nonzero decoration
  covectors.

Every block is affine/coordinate equivalent to the previously certified old
theta-qutrit character simplex.  Internal `GL(2,3)` permutes the eight blocks;
no decoration direction is preferred.  This is exact recovery of the old
**local observer algebra**, not unitary equality with the irreducible local
24-character orbit.

## Sewing two overlapping theta charts

For the established charts on branches `012` and `123`, the two eight-block
partitions have intersection entries

```text
0 repeated 48 times,
1 repeated 8 times,
2 repeated 8 times.
```

The bipartite overlap graph has four connected components.  Each contains six
carrier states and is indexed by one projective decoration direction
`[u] in P1(F3)`.  Consequently the two local algebras jointly generate

```text
M6 direct-sum M6 direct-sum M6 direct-sum M6,
dimension = 144.
```

The same census holds for all six pairs of theta subgraphs.  Adding the third
and fourth charts does not merge the projective sectors: the complete
four-chart cover still generates `M6^4`, dimension
`144`.  The projective-axis center is therefore a
stable cover invariant on this finite carrier, not a selected-pair artifact.

Further marginalization from either theta chart to their shared cycle agrees
with direct global marginalization to residual `5.888e-17`.  The
overlap is therefore Fubini/refoliation natural even though no linear section
is natural.

## What does not survive

After every one of the eight nonzero scalar internal reads, the 24 weights
restrict to seven scalar characters with multiplicities `6,3,3,3,3,3,3`.
No translate contains the old four-path `M4` simplex; the maximum overlap is
only `3/4`.

So the 24-state construction preserves the old operational M3 observers but
does **not** preserve their old M4 sewing scaffold.  Requiring that literal
global frame remains the distinct 241-state continuity problem.  If the
physical continuity criterion is instead local readable algebra plus natural
overlap descent, the 24-state carrier passes.

## Programme status

- `D56 derived_contract`: the theta restriction sequence is nonsplit under
  causal `S3`, and literal old-M4 character continuity fails.
- `C59 conditional_extension`: conditional on C58's uniform phase frame,
  canonical Haar marginalization recovers eight covariant copies of the old
  M3 observer and sews two charts into four projective-axis M6 sectors.
- Nothing here selects publication, geometry response, or a growth law.

## Premortem

All checks are clean, with the explicit finite-support limitation.  The gate
enumerates all sections rather than choosing one, distinguishes character
restriction from operator marginalization, and treats exact repeated effects
as the only licensed coarse graining.
