# Overlapping decorated-diamond decoherence sewing

## Question

Does the parameter-free one-diamond decoherence kernel extend to one strongly
positive quantum measure on two overlapping diamonds?

Use three incomparable births `A,B,C`, whose global order space consists of
all six permutations. The two local cylinder charts are

```text
left:  relative order AB, interface (h0,h1)
right: relative order BC, interface (h1,h2),
```

with one global conserved interface `h in Z3^3`.

## Premortem

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | The full problem is a finite PSD extension with exact linear marginals. |
| Observable well-defined | CLEAN | The observables are the global decoherence functional and its two cylinder pullbacks. |
| Smuggled assumptions | FLAG | The sparse global decoration joint is an explicit modelling choice, so a pass proves existence rather than selection. |
| Physical vs algorithmic | CLEAN | The certificate uses exact matrices and no sampling or optimizer-dependent conclusion. |
| Effect size | CLEAN | Pullback, positivity and covariance residuals are reported directly. |
| Simplest alternative | CLEAN | Nonuniqueness is measured rather than interpreted as new dynamics. |
| Falsifiability | CLEAN | A negative eigenvalue or either incompatible local pullback would reject sewing. |

The flag changes the conclusion below: this is a compatibility theorem, not a
derivation of the global law.

## Why the naive product lift fails

For a six-order correlation matrix `C`, let `M_L` and `M_R` coarse-grain a
global permutation to its `AB` and `BC` relative-order bits. Pointwise local
lifting would require

```text
M_L C M_L^T = 3 B(z_L),
M_R C M_R^T = 3 B(z_R),
B(z) = [[1,z],[z,1]].
```

But both coarse matrices have the same sum of entries, namely `sum(C)`.
Consequently

```text
6(1+z_L) = 6(1+z_R),
```

so a pointwise lift exists only when `z_L=z_R`. Twelve of the 27 global
interfaces violate that equality. Independent tensor-style local kernels
therefore cannot be the global construction.

## Explicit fiber-product extension

Let `p_H` and `p_L` be the one-diamond probabilities on diagonal and
off-diagonal `Z3^2` labels. The following global diagonal has both required
pair marginals:

```text
pi(a,a,a) = p_H,
pi(h0,h1,h2) = p_L/2  if h0 != h1 and h2 != h1,
pi = 0 otherwise.
```

It has support on 15 of 27 interfaces, precisely where the two local overlap
values agree. On the six global orders use correlation blocks `C_+`, `C_-`
and `I_6` satisfying

```text
M_L C_+ M_L^T = M_R C_+ M_R^T = 3 B(1),
M_L C_- M_L^T = M_R C_- M_R^T = 3 B(-1/2).
```

The global block is `pi(h) C_h/6`, with `C_+` at `(0,0,0)`, `C_-` at
`(1,1,1),(2,2,2)`, and `I_6` elsewhere. All other interface blocks vanish.

## Results

The resulting `162 x 162` decoherence functional was audited at archive
scales `0.10,0.57,2.00`:

```text
maximum total gate residual        1.78e-15
maximum left pullback residual     2.78e-17
maximum right pullback residual    2.78e-17
minimum eigenvalue                -1.40e-17  (roundoff zero)
reflection residual                0
charge-conjugation residual        0
spectator marginal residual        0
```

The diagonal is exactly `pi(h)/6`, both local decorated-diamond kernels are
recovered, and normalization, strong positivity, shared-interface support,
left-right reflection, conjugation and disjoint-spectator independence pass.
The one-diamond interference is therefore genuinely composable across this
first overlap; it is not intrinsically confined to an isolated diamond.

## The important negative result: sewing does not select the extension

Even with the sparse joint held fixed, homogeneous six-order corrections that
leave both local pullbacks and every diagonal unchanged form a ten-dimensional
linear space. An explicit reflection-invariant perturbation of operator-norm
`0.1` gives a distinct valid correlation block with

```text
constraint residual       1.78e-15
minimum eigenvalue        0.49967.
```

At the classical-diagonal level, joints with the two fixed pair marginals form
a 12-dimensional transportation family before symmetry reduction. Thus local
positivity, conservation, reflection, conjugation and the two cylinder
pullbacks do not determine a unique global decoherence functional.

## Decision

The local architecture survives its first real composition gate:

```text
existence of a global positive extension     PASS
exact recovery of both local kernels         PASS
register-aware spectator consistency         PASS
unique parameter-free global law             FAIL
geometric backreaction                        NOT TESTED
```

This narrows the missing principle sharply. It is no longer local quantum
kinematics; it is global/projective selection among compatible decoherence
functionals. The next useful gate is a three-chart or three-diamond extension
that compares two successive sewing orders. Associativity/projective
consistency may reduce the ten-dimensional invisible sector; if it does not,
an additional global axiom such as a quantum causal Markov condition will be
unavoidable.

Reproduction:

```text
python working/overlapping_diamond_decoherence_sewing.py
```
