# Recursive resolution obstruction and inherited-law escape

## Result

The finite changing-carrier functor extends cleanly through

\[
10\longrightarrow9\longrightarrow8\longrightarrow7,
\]

but the attempt to preserve a nonzero all-depth resolution while re-anchoring
every carrier to its independently canonical native pair law fails
analytically.  The obstruction disappears if lower laws are defined by
functorial inheritance instead.

All 14 gates pass.

## Finite `8 -> 7` control

The inherited eight-cap parent at single strength `0.4` descends to a
seven-cap law at `eta=0.2666666667`.  The new correlated kernel has:

```text
Frechet slack                 0.122308606
common count-cell floor       0.004586573
hierarchy residual            4.66e-15
maximum spectator residual    1.78e-15
```

The seven-cap output parent has minimum effect eigenvalue `0.00202114`, and
its completeness, single, and pair residuals are below `7.4e-15`.

The complete three-step parent agrees with its direct `10 -> 7` composite to
`1.84e-16`.  A new deletion-order path—deleting original cap 7 before cap 8
after the first step—agrees to `3.47e-17`.  Thus the finite functor segment
continues to compose and refoliate correctly.

## Why the old schedule cannot become all-depth

Fix source single strength `s` and canonical native reference strength `h`.
Require the target `n`-carrier pair law to be a blurred copy of its own native
reference law, rather than simply inheriting the source pair law.

In the conditional pair channel, every target coefficient scales as `r_n^2`.
The active positivity constraint is the elementary classical bound

\[
 z_{++}\leq1.
\]

If

\[
 r_n=1-\frac{k}{n}+o(n^{-1}),
\]

then direct expansion gives

\[
 n(z_{++}-1)\longrightarrow
 -2k+(1+s)\left(1+\frac{s}{h}\right).
\]

Therefore

\[
 k\geq k_{\rm crit}
 =\frac{(1+s)(h+s)}{2h}>0.
\]

For the scan values `s=0.4`, `h=0.8672`,

\[
 k_{\rm crit}=1.022878229.
\]

At `n=10000`, the exact ratio ceiling gives
`n(1-r_n)=1.022504074`.  The product of maximal ratios from `n=5` through
`10000` is already `0.000641116`, with fitted decay exponent `-1.01879`.
Thus

\[
 \prod_n r_n=0.
\]

The full projective count LP remains feasible just below the pairwise ceiling
through `n=15`; its higher moments do not impose the inverse-linear loss.  The
obstruction is already the two-output classical correlation bound.

## What assumption caused it

The vanishing result is not caused by the changing carrier itself.  The
carrier mismatch is only `O(n^-2)`.  The stronger `O(n^-1)` cost comes from
requiring every carrier to be re-identified with an independently prescribed
canonical native pair law.

That is an additional cross-scale stationarity condition.  It is not required
by projective descent, positivity, covariance, spectator locality, or CST.

## Functorial-inheritance escape

Instead define every lower pair and higher law to be the actual image of the
higher-carrier parent.  No native re-anchoring correction is then required.
Choose the independent binary channel ratio

\[
 r_n=1-\frac{2}{(n+3)^2}.
\]

Writing `delta=(n+3)^-2`, its exact gap below the single-marginal stochastic
ceiling is

\[
 \frac{(1-s)\delta+2s\delta^2}{1+s\delta}\geq0
 \qquad (0\leq s\leq1).
\]

Independent bit channels are automatically positive, covariant,
spectator-local, and composable.  Their infinite resolution factor is

\[
 \prod_{n=3}^{\infty}\left(1-\frac{2}{(n+3)^2}\right)
 =\frac{\Gamma(6)^2}{\Gamma(6-\sqrt2)\Gamma(6+\sqrt2)}
 =0.6930217034>0.
\]

So the stochastic observer-law layer admits a parameter-free-shaped,
summable-loss all-depth schedule once native re-anchoring is dropped.

## Scope

Two statements must remain separate:

1. **Derived obstruction:** canonical native re-anchoring has a nonsummable
   `1/n` cost and zero limiting sharpness.
2. **Conditional escape:** inherited laws with the displayed independent-bit
   schedule preserve nonzero limiting sharpness.

The escape does not yet construct positive fine parent POVMs at unbounded
carrier size.  It says that if such a compatible fine-parent tower exists,
the classical stochastic descent layer no longer destroys its resolution.

This shifts O2 again.  The next load-bearing problem is the positive all-`n`
fine-parent tower, not another correction to the descent kernels.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | The single ceiling and `z_pp` asymptotic precede the large scan. |
| Observable well-defined | CLEAN | The ratio ceiling belongs to a named native-reference law; it is not called universal. |
| Smuggled assumptions | CLEAN | Native re-anchoring and inherited descent are displayed as different cross-scale choices. |
| Physical vs artifact | CLEAN | The active bound is classical `z_pp<=1`, independently reproduced by the full LP. |
| Effect size | CLEAN | `1/n`, `1/n^2`, finite products, and positivity margins are all quantified. |
| Simplest alternative | CLEAN | The obstruction is traced to re-anchoring, not attributed to quantum gravity. |
| Falsifiability | CLEAN | A summable native-reference ceiling or failure of the inherited stochastic inequality would reject the conclusions. |

Artifacts:

- `support_recursive_resolution_obstruction_gate.py`
- `support_recursive_resolution_obstruction_gate.json`
