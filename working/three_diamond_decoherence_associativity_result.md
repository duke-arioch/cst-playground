# Three-diamond decoherence associativity

## Question

Can the two-diamond decoherence functional be extended across three adjacent
decorated diamonds so that the two sewing orders agree and the shared middle
diamond is path independent?

Four incomparable births `A,B,C,D` have 24 global linear extensions. The
three one-diamond charts are `AB`, `BC`, and `CD`; the two overlapping
two-diamond windows are `ABC` and `BCD`. Their conserved interface charts are

```text
(h0,h1), (h1,h2), (h2,h3),  h in Z3^4.
```

## Premortem

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | This is a finite PSD-extension and exact-marginal problem. |
| Observable well-defined | CLEAN | Both two-window pullbacks and all three one-window pullbacks are explicit. |
| Smuggled assumptions | FLAG | The inherited two-diamond Gram representative is not unique, so this tests its extendibility rather than deriving it. |
| Physical vs algorithmic | CLEAN | The result uses exact linear constraints and eigenvalue certificates, not sampling. |
| Effect size | CLEAN | All residuals and the support spectrum are reported. |
| Simplest alternative | CLEAN | Surviving invisible directions are counted rather than interpreted dynamically. |
| Falsifiability | CLEAN | Incompatible sewing orders, a negative block, or a failed middle pullback would reject associativity. |

## Associative decoration joint

Let `p_H` and `p_L` be the one-diamond diagonal and off-diagonal interface
probabilities. Both classical sewing orders give the same `Z3^4` joint:

```text
pi(a,a,a,a) = p_H,
pi(h0,h1,h2,h3) = p_L/4  if every adjacent pair differs,
pi = 0 otherwise.
```

It has support on 27 of 81 interfaces. Equivalently,

```text
pi4 = pi3(h0,h1,h2) pi3(h1,h2,h3) / p(h1,h2),
```

which is identical whether evaluated left-first or right-first.

## The 24-order extension

Let `N_L` and `N_R` restrict a global four-event permutation to its `ABC`
and `BCD` suborders. For each overlap sector, a `24 x 24` correlation matrix
`C4` must satisfy

```text
N_L C4 N_L^T = 4 C3,
N_R C4 N_R^T = 4 C3,
diag(C4) = 1,
C4 >= 0.
```

All three sectors extend:

| Sector | Local spectrum issue | Global support | Constraint residual |
|---|---:|---:|---:|
| `z=1` | local nullity 2 | rank-21 support, 3 forced zeros | `8.88e-15` |
| `z=-1/2` | positive definite | rank 24 | `7.55e-15` |
| `z=0` | identity | rank 24 | `0` |

The initially slow `z=1` projection was not an obstruction. Its two
rank-deficient marginals analytically force a three-dimensional global kernel.
After restricting to the remaining 21-dimensional support, the solution is
strictly positive there, with minimum eigenvalue `0.97480`.

## Full projective audit

At archive scales `0.10,0.57,2.00`, the block-diagonal global decoherence
functional has `24 x 81 = 1944` fine histories. The audit gives

```text
two sewing orders residual                  0
maximum two-diamond pullback residual       1.04e-16
maximum one-diamond pullback residual       2.50e-16
maximum normalization residual              1.55e-15
minimum global block eigenvalue            -3.73e-18
maximum total gate residual                 8.88e-15
reflection residual                         2.78e-15
```

Both `ABC` and `BCD` reproduce the certified two-diamond functional. The
central `BC` diamond obtained through either window is identical and equals
the original one-diamond kernel. Strong positivity therefore survives the
first nontrivial associativity/projective-consistency test.

## Associativity does not select the law

The negative result is decisive. A previously exhibited nontrivial
two-diamond Gram perturbation also admits a positive 24-order extension:

```text
extension residual                  4.00e-15
minimum support eigenvalue          0.49927.
```

With the two prescribed `C3` marginals and unit diagonal held fixed, the
homogeneous symmetric `24 x 24` solution space has dimension `237`. An
explicit reflection-invariant perturbation of operator norm `0.1` remains
positive, with minimum eigenvalue `0.49759`.

Thus associativity validates the architecture but does not cure its global
freedom. Projective consistency is not the missing dynamical selector.

## Decision and next step

```text
associative three-diamond extension          PASS
both two-diamond windows recovered           PASS
shared-middle path independence              PASS
strong positivity                            PASS
selection of a unique global functional      FAIL
geometric backreaction                        NOT TESTED
```

The possibility space is now narrower conceptually. Local conservation,
positive quantum measure, covariance, spectator independence, overlap sewing,
and associativity are mutually compatible, but they leave a large conditional
correlation sector invisible to every proper local window.

The next principled gate is therefore a quantum causal-Markov condition, not
another sewing level. Formulate the normalized order Gram matrix as a state
and ask whether vanishing conditional mutual information across a causal
separator selects a unique maximum-entropy extension. That condition must be
derived from register-aware Bell causality or clearly declared as a new axiom.

Reproduction:

```text
python working/three_diamond_decoherence_associativity.py
```
