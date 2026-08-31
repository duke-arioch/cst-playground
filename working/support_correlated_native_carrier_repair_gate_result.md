# Correlated native-carrier repair gate

## Result

The minimal independently postprocessed native-carrier defect has been
classified analytically, and it can be repaired exactly at the certified
`10 -> 9` transition by one strictly positive, permutation-covariant,
spectator-local stochastic kernel.

All 19 gates pass.

## Exact defect theorem

Let `P_+` and `P_-` project onto the normalized symmetric and antisymmetric
directions of a retained target-ray pair.  For common fine sharpness `E` and
coarse sharpness `e`, the independently repaired pair defect is exactly

\[
 \Delta C_n=d_+(n)P_+ + d_-(n)P_-,
\]

with zero coefficient on the orthogonal complement.  The native comparison
geometry obeys

\[
 \alpha_n^2=1-\frac1{(n+3)^2},\qquad
 \beta_{+,n}^2=1-\frac2{(n+2)(n+3)},\qquad
 \beta_{-,n}^2=1.
\]

Symbolic limits give

\[
 \lim_{n\to\infty}n^2d_+(n)=\frac{e^2(2E-1)}E,
 \qquad
 \lim_{n\to\infty}n^2d_-(n)=-\frac{3e^2}E.
\]

For `E=0.8`, `e=0.6`, the limits are `0.27` and `-1.35`, with asymptotic
Frobenius coefficient `1.37673527`.  Thus the inverse-square behavior is now
an analytic theorem for this minimal comparison map, not merely a numerical
fit.  Closed formulas reproduce the full matrices through `n=220` below
`8.1e-15`.

## Conditional correlated repair

For the actual positive ten-cap `eta=0.9` parent and native nine-cap
`eta=0.8672` law, both read at single strength `0.6`, the desired target pair
operator has the exact conditional-moment representation

\[
 C_{ij}^{\rm target}=c_0I+c_1\Phi(X_i+X_j)+c_2\Phi(C_{ij}),
\]

with

```text
(c0,c1,c2)=(0.0262320002, 0.0377267266, 0.4958964293).
```

The required conditional means and pair correlations have minimum classical
Frechet slack `0.112409`; the repair is not close to a pairwise positivity
boundary.

## The important false-positive control

Solving each input Hamming orbit independently gives a strictly positive
nine-bit kernel with the correct singles and pairs.  It nevertheless fails
spectator locality:

```text
retained bits    1       2       3        ...       8
spectator defect ~0      ~0      0.03052            0.26329
```

So global stochasticity, positivity, covariance, and pair agreement are not
enough.  This preliminary kernel is retained in the artifact as a negative
control rather than reported as the solution.

## Projective count kernel

For an input word of Hamming weight `m`, let `(k,l)` count output-plus signs on
the input-plus and input-minus positions.  A single joint linear program was
then imposed across all ten input weights.  In addition to normalization,
singles, and pairs, it identifies every conditional signed moment of order
three through nine having the same local input type.  This is precisely the
finite spectator-independence condition.

The resulting certificate has:

```text
variables                         270
equalities                        220
optimized common count-cell floor 0.00203370265
minimum word transition           1.61405e-5
equality residual                 5.44e-15
maximum spectator residual        7.88e-15
```

Applying all `512 x 512` transitions to the complete compressed quantum
parent gives:

- full-parent minimum eigenvalue `6.50e-5`;
- completeness residual `1.04e-14`;
- all-single descent residual `4.00e-15`;
- all-pair descent residual `3.50e-15`;
- permutation-covariance residual `8.33e-17`;
- 84 positive triple-context POVMs, minimum effect eigenvalue `0.01466`;
- triple marginal-square residual `3.33e-15`.

Because all conditional moments through order nine are shared by local input
type, every retained kernel marginal—not just the tested pairs and
triples—is independent of deleted spectators.

## Interpretation

The `O(n^-2)` independent defect is not a positivity or locality obstruction
at one finite carrier transition.  It is the amount of finite-population
correlation that an independent bit channel cannot supply.  A correlated but
fully classical output kernel supplies it without changing the quantum
carrier map or the one-cap law.

This is an exact finite `10 -> 9` observer-law descent.  It does **not** yet
give an all-depth functor: one compatible choice must still be made at every
successive carrier size, and the `10 -> 9 -> 8` composition square has not
been tested.  Nor has this stochastic observer correction been derived from
bare CST; it is a classified admissible bridge.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | The invariant-sector formula and symbolic limits precede the LP. |
| Observable well-defined | CLEAN | Operator coefficients and norms are invariant under the retained `S_n` action. |
| Smuggled assumptions | CLEAN | The minimal carrier map and correlated kernel are explicitly bridge data, not CST consequences. |
| Physical vs artifact | CLEAN | Full parent effects and a complete stochastic kernel are certified; no sampling or optimizer trajectory is interpreted. |
| Effect size | CLEAN | The defect is exactly inverse-square and the finite correction has reported positivity slack. |
| Simplest alternative | CLEAN | The exact Gram mismatch explains the defect without new quantum dynamics. |
| Falsifiability | CLEAN | Spectator dependence was tested and rejected once; recursive composition is the next named falsifier. |

Artifacts:

- `support_correlated_native_carrier_repair_gate.py`
- `support_correlated_native_carrier_repair_gate.json`
