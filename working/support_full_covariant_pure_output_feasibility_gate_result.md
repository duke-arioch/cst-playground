# Full covariant-cone pure-output feasibility gate

## Verdict

**The remaining covariant pure-output loophole is closed for finite heat.**
This is not an SDP result or a scan of another small symmetry family.  The full
translation-covariant exact-sum channel cone reduces by finite Bochner theory
to nonnegative weights `w[k,l]` satisfying

```text
sum_k w[k,l] = 1/9  for every relative character l.
```

The finite-heat sector vectors cannot be character-aligned, and the output
purity of every channel in this entire cone is bounded above by
`0.922460661 < 1`.

Nothing is adopted into the programme.

## Why this covers the whole cone

The positive-definite difference kernel is

```text
g(u,v) = sum_(k,l) w[k,l] chi_k(u) chi_l(v).
```

Positivity is exactly `w>=0`; fixed-sum fiber orthogonality is exactly the
uniform `l` marginal above.  The cone is a product of nine 8-simplices with
`387,420,489` extreme points.  The earlier 81 linear record shears
were only a tiny structured subset.

Six generic interior points pass:

```text
column-marginal residual       4.163e-17
fiber-identity residual        2.220e-16
minimum Gram eigenvalue        5.320e-04
Gram/Bochner channel residual  1.878e-16
universal diagonal residual    1.223e-16
```

## Exact pure-output criterion

For each relative character `l`, let

```text
f_l(s) = sum_q c(s,q) chi_l(-q).
```

Every covariant channel output is a positive mixture of rays
`D_k f_l`.  Because every `l` column has weight `1/9`, a pure output exists iff
one `k(l)` can be chosen for every nonzero `f_l` so that all selected vectors
are collinear.

| relative character | norm | best shift to reference | collinearity distance |
|---|---:|---|---:|
| (0, 0) | 2.593317867 | (0, 0) | 0.000000000 |
| (0, 1) | 0.726173547 | (0, 1) | 0.732636162 |
| (0, 2) | 0.726173547 | (0, 1) | 0.732636162 |
| (1, 0) | 0.726173547 | (1, 0) | 0.732636162 |
| (1, 1) | 0.203341066 | (1, 2) | 0.964084086 |
| (1, 2) | 0.203341066 | (1, 1) | 0.964084086 |
| (2, 0) | 0.726173547 | (1, 0) | 0.732636162 |
| (2, 1) | 0.203341066 | (1, 1) | 0.964084086 |
| (2, 2) | 0.203341066 | (1, 2) | 0.964084086 |

All nine finite-heat vectors are nonzero.  Their normalized magnitude profiles
have rank `4`, already
ruling out collinearity even before phases are checked.  The smallest failing
non-reference alignment distance is
`0.732636162`—far above numerical tolerance.

The triangle/rearrangement inequality gives the cone-wide bound

```text
max_C tr[C(rho_heat)^2] <= 0.922460661.
```

The independent diagonal obstruction remains
`TV=0.064177967` against the heralded zero-branch state.

## Controls and meaning

For coherent Haar, eight nontrivial relative Fourier vectors vanish exactly.
Only one ray contributes, so the purity bound is one and the obstruction is
absent.  A generic complex input has
`9` nonzero sectors and also fails
alignment.  This distinguishes the special Haar exception from an artifact of
the heat state's reflection symmetry.

We may now strengthen the classification:

```text
finite heat + exact sum + CPTP + translation covariance
    => no pure coarse output for any allowed environment kernel

coherent Haar
    => exceptional boundary ray because nontrivial relative sectors vanish
```

This still does not select a unique mixed channel.  It closes the possibility
that an untested covariant record frame could turn finite heat into a pure
coarse state.  Coherent Haar must enter through state preparation/conditioning,
or through dynamics that relaxes one of exact sum, trace preservation, or
translation covariance.

Reproduce with:

```text
python working/support_full_covariant_pure_output_feasibility_gate.py
```
