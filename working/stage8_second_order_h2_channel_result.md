# The algebra-closed second-order channel passes its first gate

## Decision

The exact stage-8 obstruction to the one-mode linear factor can be absorbed by
the next element of the same archive observable's operator algebra:

```text
W_s = w_s [I + epsilon f_s H + epsilon^2 g_s H^2].
```

For the selected exact stage-8 representative of the persistent `f` line,
there are intrinsic, register-aware rational values of `g` satisfying every
unread-effect locality equation and every order-`epsilon^2` two-birth sewing
equation through stage 8.

This is a necessary-order pass, not yet a complete dynamics.

## Why the operator is `H^2`, not only its traceless part

At second order a product of three local factors contains

```text
Delta e1(g) K + Delta e2(f) H^2.
```

If `K=H^2-cI`, with nonzero `c` and independent `I,H^2`, operator equality
separately forces `Delta e1(g)=0` and `Delta e2(f)=0`. The new term therefore
cannot repair the old obstruction. The minimal algebraically closed choice is
`K=H^2`, or equivalently a scalar and traceless-quadratic pair whose
coefficients are tied so that they reconstruct `H^2`.

With that correction, order-two sewing is the linear inhomogeneous equation

```text
Delta e1(g) = -Delta e2(f).
```

Because first-order unread locality already gives `f_s=mean(f)`, second-order
unread locality reduces independently to `g_s=mean(g)`.

## Exact census

```text
intrinsic g classes                         15,934
unread-effect locality equations           58,911
order-two sewing equations                  72,881
combined exact equations                   131,792
nonzero Delta e2(f) sources                      5
coefficient rank, prime 1                  15,645
augmented rank, prime 1                    15,645
coefficient rank, prime 2                  15,645
augmented rank, prime 2                    15,645
exact rational pivot count                 15,645
exact solution-space dimension                289
audited residual violations                     0
maximum exact residual                          0
```

The free-zero rational representative is dense (`15,545` nonzero class
values, maximum absolute value `12`). That density is a warning about the
coordinate choice and about explanatory economy; it is not evidence for a
compact intrinsic law. The 289-dimensional solution space may contain much
sparser or more structured representatives.

## Interpretation

The stage-8 failure was not evidence that conserved archive backreaction must
end. It diagnosed missing closure of the response algebra: multiplying
first-order `H` responses inevitably produces `H^2`, but the old local factor
had no independent coefficient with which to sew that channel.

Adding precisely that generated channel places the exact constant obstruction
inside the causal-local response image. This is stronger than an arbitrary
parameter repair because the new operator is forced by multiplication of the
old one. The coefficient function `g`, however, is not yet derived by CST and
must not be presented as fundamental merely because a lookup solution exists.

## Higher-order follow-up

The full follow-up passes. Order three adds three independent constraints and
leaves 286 affine directions. An exact rational representative then satisfies
the unfitted orders four through six identically on all 72,881 comparisons.
See `stage8_h2_full_sewing_result.md`. The next gate is compact intrinsic
formula extraction before attempting stage-9 persistence.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Exact image membership was tested before a scan. |
| Observable well-defined | CLEAN | The observable is an operator sewing coefficient. |
| Smuggled assumptions | FLAGGED | `H^2` is algebraically motivated, but CST does not yet determine `g`. |
| Algorithm artifact | CLEAN | All equations and residuals are exact rational data. |
| Effect size | CLEAN | The source and its cancellation are exact, not statistical. |
| Simplest alternative | CLEAN | Traceless `H^2` alone was analytically excluded. |
| Falsifiability | CLEAN | Failure of source image membership would have rejected the repair. |
