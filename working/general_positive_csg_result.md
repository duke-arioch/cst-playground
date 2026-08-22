# Positive classical CSG interval-locality gate

## Purpose

The minimal archive-moment deformation was Bell-legal but interval-ineffective.
This gate asks whether a broader, genuinely non-geometric positive CSG coupling
can repair the four-dimensional interval profile before attempting to derive
such a coupling from the conserved incidence sector.

## Exact sampler identity

For arbitrary nonnegative CSG couplings `t_k`, choose a raw subset `B` of the
`n` existing elements with weight

```text
P(B) proportional to t_|B|,
```

then use the causal down-set of `B` as the newborn precursor. An ideal with
cardinality `varpi` and `m` maximal elements has exactly

```text
binom(varpi-m,k-m)
```

raw `k`-subsets whose down-set is that ideal. Summing their weights gives the
CSG transition weight

```text
lambda(varpi,m)=sum_(k=m)^varpi binom(varpi-m,k-m)t_k.
```

Thus every positive CSG law can be sampled without enumerating ideals: first
choose `K` with weight `binom(n,K)t_K`, then choose a uniform `K`-subset and
take its down-set. Exact rational enumeration on the four-element diamond
checked all six ideals and all sixteen raw subsets with zero mismatch; both
normalizations equal `4108/765`.

This identity also exposes the restriction of classical CSG. The couplings may
change the distribution of the raw subset size `K`, but conditional on `K`
they cannot prefer one covariantly unlabeled subset over another.

## Diagnostic coupling families

The tested positive family was

```text
t_k=s^k exp[-u2 binom(k,2)-u3 binom(k,3)].
```

The scale `s` was separately tuned in every cell to the four-dimensional
Myrheim ordering fraction. The parameters `u2,u3` are diagnostic geometry
choices, not consequences of the archive.

Two complementary slices were screened at `N=512`:

1. `u2,u3 >= 0`, suppressing multiple raw seeds and producing under-dispersed
   precursor seeding;
2. `u2 < 0,u3 > 0`, providing mild multi-seed attraction stabilized by a cubic
   penalty and producing over-dispersed seeding.

The repulsive training winner `(u2,u3)=(0.05,0.03)` reduced mean interval TV
from `0.12984` to `0.11999`, but the improvement occurred only at observation
size 40. At size 80 it was slightly worse than TP. Its total gain `0.00984`
was below the `0.01517` reference-noise scale, so it was not nominated.

The attractive slice produced a more interesting training cell at
`(-0.20,0.05)`: interval-TV gains were `0.00735` at size 40 and `0.03423` at
size 80. It still failed the prespecified gate because the size-40 gain was
below that scale's `0.0207` split-reference noise, and the TP training ensemble
had an ordering-fraction imbalance. This cell and a separated secondary cell
were therefore sent to a held-out falsification test rather than promoted.

## Held-out `N=1024` result

The larger-`N`, independent-seed validation retuned every model to the same
ordering target and used 22 fine causets with six thinnings at sizes 40 and 80.

```text
TP:        interval TV = 0.0400 / 0.0859
primary:   interval TV = 0.0469 / 0.0806
secondary: interval TV = 0.0394 / 0.0848
```

The primary cell worsened size 40 by `0.00684`, improved size 80 by only
`0.00531`, and missed the fine-ordering tolerance. The matched secondary cell
improved by only `0.00062/0.00114`, far below noise. Neither validated.

## Conclusion and scope

Smooth two-parameter positive CSG deformations that alter both the mean and
dispersion of raw precursor seeding do not reproducibly repair the TP interval
profile. The attractive training signal was a finite-size/model-selection
effect.

This is evidence for a structural classical-CSG obstruction, not a proof
against every nonnegative sequence `t_k`. The exact subset identity says what
would have to beat the result: a more intricate but still stage-consistent
distribution of `K`. It also shows what no classical CSG coupling can do:
select among same-size raw subsets using local configuration information.

The next useful step is analytical rather than another parameter grid. Seek a
bound, or a finite exact optimization, relating ordering fraction to empty-
interval abundance for exchangeable uniform-subset births. If the Minkowski
point lies outside that allowed region, classical CSG is ruled out for the
required locality diagnostic. If it lies inside, the optimizing `K`
distributions provide explicit target coupling ratios for a final controlled
search and, only then, for an incidence-sector derivation.

## Reproducibility

- `general_positive_csg_search.py/json`: exact sampler and repulsive scan.
- `general_positive_csg_attractive_search.py/json`: attractive/stabilized scan.
- `general_positive_csg_validation.py/json`: held-out larger-`N` validation.

