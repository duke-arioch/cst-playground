# Exact three-cap contextuality threshold

## Verdict

**EXACT FINITE-SUPPORT THEOREM.** For the canonical two-cap correlation law,
the largest strength admitting one three-cap parent POVM is

\[
 \eta_c=0.819630042192028\ldots .
\]

This is strictly below the separate pairwise compatibility limit

\[
 \eta_{\rm pair}={5\over1+2\sqrt6}
 =0.847604235992686\ldots,
\]

leaving the exact contextuality gap

\[
 \eta_{\rm pair}-\eta_c=0.027974193800658\ldots .
\]

Thus there is a real interval in which every two-region observer law is legal
but the three laws cannot be restrictions of one cyclic observer.

## Exact symmetry reduction

After removing the 704 inactive natural-order directions, the previous gate
left a 16-dimensional carrier. It decomposes exactly as

\[
 \mathcal H_{\rm active}=\mathbf1\oplus
   \left(\mathbb R^5\otimes\mathbb R^3\right).
\]

The three cap projectors are identical on the five multiplicity copies. On
one three-dimensional block their rays may be chosen as

\[
 u_1={1\over\sqrt5}(1,2,0),\quad
 u_2={1\over\sqrt5}(1,-1,\sqrt3),\quad
 u_3={1\over\sqrt5}(1,-1,-\sqrt3),
\]

with

\[
 \langle u_i,u_j\rangle=-{1\over5}\quad(i\ne j).
\]

Any feasible triple-correlation operator can be averaged over the cap
permutation group without changing the marginal laws or positivity. Hence no
generality is lost by taking, on each standard block,

\[
 Z=\operatorname{diag}(z_0,z_1,z_1).
\]

This reduces the full extension SDP to two real parameters and eight
three-by-three positivity conditions. The reconstructed spectra agree with
the original 16-dimensional matrices to `2.13e-14`.

## Algebraic boundary

Two scalar principal minors force

\[
 z_0\ge -{15\eta^2-15\eta-6\sqrt6\eta+10\over10},
\]

\[
 z_1\ge {15\eta^2-2\sqrt6\eta+29\eta-20\over20}.
\]

The mixed-sign `++-` block decreases in Loewner order when either parameter is
increased. Its most favorable value is therefore obtained by saturating both
lower bounds. The determinant then factors as

\[
 {9\over4}
 \left(\eta^2+{1-2\sqrt6\over15}\eta-{4\over3}\right)q(\eta),
\]

where

\[
 q(\eta)=\eta^4-{4\over5}\eta^3
 -\left({51\over25}+{76\sqrt6\over75}\right)\eta^2
 +\left({38\over5}-{4\sqrt6\over15}\right)\eta-{8\over3}.
\]

The threshold is the unique root of `q` in `(4/5,41/50)`. Over the rationals
its degree-eight minimal polynomial is

\[
\begin{split}
0={}&5625\eta^8-9000\eta^7-19350\eta^6+103860\eta^5\\
 &-109647\eta^4-168660\eta^3+383700\eta^2
 -228000\eta+40000.
\end{split}
\]

At the root, the saturated `+++` scalar, `+--` antisymmetric scalar, and
`++-` determinant vanish identically, while every remaining eigenvalue is
nonnegative. The independent scalar block is the positive Bernoulli product
law with triple correlation `eta_c^3`. These blocks therefore construct the
parent POVM at the boundary.

Immediately above the root and through `eta_pair`, `q` is positive while the
quadratic factor is negative. The most favorable `++-` determinant is then
negative. Since every other allowed `Z` only decreases that block, no parent
POVM exists. This supplies the upper bound without relying on optimizer
failure or the earlier numerical dual.

## Interpretation

The contextuality is quantitatively mild—about `3.30%` of the pairwise
threshold—but structurally exact. It says:

- local compatibility is not descent data;
- a cyclic overlap adds one genuine coherence condition;
- retaining a scheduler/context record is a constructive escape, but changes
  the pair correlation law;
- decoration remains a spectator and cannot close the gap.

The theorem applies only to the previously declared canonical pair law on the
smallest three-cap carrier. It does not derive that law from CST, select a
measurement resolution, or prove extension to arbitrary overlap complexes.

## Premortem audit

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | The 720-dimensional problem reduces exactly to repeated three-dimensional blocks. |
| Observable well-defined | CLEAN | Extension means existence of one positive eight-outcome parent with the declared pair marginals. |
| Smuggled assumptions | CLEAN | The canonical pair correlation law remains labeled boundary structure, not a CST consequence. |
| Physical vs artifact | CLEAN | The upper bound is a Loewner/determinant theorem, independent of projection or optimizer order. |
| Effect size | CLEAN | The exact gap is `0.0279742`; no qualitative inflation is needed. |
| Simplest alternative | CLEAN | Full `S3` averaging proves the two-parameter reduction loses no feasible parent. |
| Falsifiability | CLEAN | A positive parent above `eta_c` or a negative remaining eigenvalue at `eta_c` would refute the theorem. |

## Reproduction

```text
python working/support_three_cap_exact_threshold_gate.py
```

All 13 machine gates pass.
