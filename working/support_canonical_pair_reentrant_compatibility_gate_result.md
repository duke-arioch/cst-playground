# Canonical pair-law re-entrant compatibility gate

## Verdict

**THE DECLARED CANONICAL PAIR LAWS DO NOT FORM A MONOTONE RESOLUTION FAMILY.**

On the complete `S10` Hamming-orbit carrier, explicit positive global parents
exist at both

\[
 \eta=0.5\quad\hbox{and}\quad\eta=0.9,
\]

while a strictly positive balanced PSD dual excludes a global parent at

\[
 \eta=0.8.
\]

Thus global compatibility is re-entrant as `eta` varies. Increasing `eta`
does not simply remove noise along one nested family.

## Complete symmetry reduction

An `Sn`-covariant binary parent has one seed for each Hamming weight. Every
interior seed has a symmetric `2 x 2` trivial block and two scalar standard
blocks; endpoint degeneracies reduce the dimension. Completeness, every
single marginal, and every canonical pair marginal reduce to one linear
moment system. At `n=10` it has

```text
seed variables        47
equality rank          11
free nullity           36
Hamming PSD seeds      11
```

This is the complete real covariant parent family, not a selected higher-
correlation ansatz.

## Positive low and high controls

The reduced moment problem gives

```text
eta       scaled minimum seed eigenvalue     moment residual
0.5             2.155369e-2                    1.33e-15
0.9             5.107141e-3                    4.55e-15
```

Both values are therefore constructively feasible. The exact pair ceiling at
`n=10` is `0.926050203642`, so the high point is not outside the pairwise
legal region.

## Forbidden middle certificate

At `eta=0.8`, common-margin optimization gives scaled optimum
`-0.0163316609`. That numerical sign is independently certified by a balanced
PSD Farkas witness:

```text
dual objective                  -0.0162584768
parameter-balance residual       1.08e-17
trace-normalization residual     1.11e-16
minimum dual eigenvalue          8.76e-8
minimum eigenray weight          7.56e-9
```

The witness is strictly positive, exactly balanced at machine precision, and
has a large negative objective. It excludes every completion of the canonical
single and pair moments at that point.

## Why re-entry occurs

Blur the positive `eta=0.9` parent by independently flipping every output so
that each single marginal has strength `0.8`. With

\[
 r={0.8\over0.9},
\]

the blurred pair operator is `r^2 C(0.9)`. Its component orthogonal to the
two-ray span agrees with `C(0.8)`, because both equal `eta^2`. The span
coefficient does not agree:

\[
 C_{\rm blur}(0.8)-C_{\rm canonical}(0.8)
 =0.0811723018\,P_{\mathrm{span}(r_i,r_j)}.
\]

The operator identity residual is `6.65e-17`; its largest matrix entry is
`0.0791002`. The cause is exact: classical blurring scales pair correlations
quadratically, whereas the canonical span coefficient was independently
reselected to scale linearly in `eta`.

## Consequence for the programme

The finite `S4` and `S5` compatibility boundaries remain valid at their fixed
carriers. What fails is the interpretation of the whole pointwise family as
one ordered resolution/noise law. The apparent five-cap saturation cannot be
extrapolated as an all-depth limit of `eta` without first replacing the pair
law by a family closed under classical coarse-graining.

This is useful narrowing. The all-depth observer law should be built in the
opposite order:

1. construct or select a high-resolution global parent;
2. define lower resolutions by stochastic postprocessing of that parent;
3. only then study context enlargement and its limiting resolution.

That change guarantees monotonic compatibility by construction and prevents
independent pairwise maximization from silently changing the law as `eta`
changes.

## Premortem audit

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | Orbit seeds and moment rank are derived before optimization; the blur mismatch is an exact operator identity. |
| Observable well-defined | CLEAN | Feasibility means one positive `S10` parent with the declared single and pair marginals. |
| Smuggled assumptions | FOUND AND PRICED | Pointwise canonical pair optimality had been treated as a resolution family; this gate proves it is not nested. |
| Physical vs artifact | CLEAN | Positive controls flank a strictly PSD balanced dual obstruction. |
| Effect size | CLEAN | The forbidden-middle dual objective is `-1.63e-2`, not a boundary-scale numerical fluctuation. |
| Simplest alternative | CLEAN | Independent classical blurring explains the failure exactly. |
| Falsifiability | CLEAN | A positive parent at `eta=0.8`, failure of dual PSD/balance, or equality of the blurred and canonical pair laws refutes the theorem. |

## Reproduction

```text
python working/support_canonical_pair_reentrant_compatibility_gate.py
```

All 12 machine gates pass.
