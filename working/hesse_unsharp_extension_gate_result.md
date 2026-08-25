# Unsharp Hesse extension across topology change

## Verdict

The unsharp relaxation works, and the duplicate-top cylinder has an exact optimum:

\[
\boxed{\eta_*=\frac1{\sqrt2}}.
\]

At this visibility there is an explicit (81\times81) child effect satisfying

\[
0\leq F\leq I,
\qquad
V^\dagger F V=A_{\eta_*},
\qquad
[F,T]=0,
\]

where (V) embeds the theta parent and (T) exchanges the two automorphic tops. The construction also stays inside the conserved incidence sector.

Thus the sharp quotient's failure does **not** force classicality. Topology-changing covariance permits a substantial but intrinsically unsharp quantum comparison.

## The controlled relaxation

Let (E) be the rank-three Hesse comparison projector on the nine parent histories. Its trace-preserving white-noise deformation is

\[
A_\eta=\frac{1-\eta}{3}I_9+\eta E,
\qquad 0\leq\eta\leq1.
\]

This preserves

\[
\operatorname{tr}A_\eta=3
\]

and scales every Hesse off-diagonal by (eta). The endpoints are:

- (eta=1): the sharp quotient rejected by the previous gate;
- (eta=0): the completely uninformative scalar effect (I/3).

The choice of (I/3) is a declared modelling input. It is the unique scalar effect with the same trace, but it has not been derived from CST dynamics.

## Exact symmetry reduction

The parent slice (V\mathbb C^9) and its top-swapped image (TV\mathbb C^9) intersect in exactly one history. Therefore

\[
M=V^\dagger T V=|0\rangle\langle0|.
\]

For a top-swap-invariant child effect, define

\[
C=V^\dagger FTV,
\qquad D=A_\eta-C.
\]

Positivity of (F) and (I-F) on the span of the two slices is equivalent to four finite LMIs:

\[
\begin{aligned}
D&\geq0,\\
2A_\eta-D&\geq0,\\
I-M-D&\geq0,\\
I+M-2A_\eta+D&\geq0.
\end{aligned}
\]

The Hesse projector and the intersection projector obey

\[
\langle0|E|0\rangle=\frac13.
\]

Their two-projection decomposition has one nontrivial two-dimensional plane. On that plane, (D=d|n\rangle\langle n|), and the four LMIs imply

\[
\frac{2\eta^2+2\eta-1}{3}
\leq d\leq
\frac{2+2\eta-4\eta^2}{3}.
\]

The interval is nonempty precisely when

\[
6\eta^2\leq3.
\]

Hence every positive top-swap-invariant extension satisfies

\[
\eta\leq\frac1{\sqrt2}.
\]

This upper bound is independent of the earlier tensor-product and orbit-average ansätze.

## Saturating construction

At (eta=1/\sqrt2), both bounds meet at

\[
d=\frac{\sqrt2}{3}.
\]

Choosing (D) compatibly on the remaining Hesse-range and kernel summands gives an explicit child effect. Its audit is:

```text
parent pullback residual          5.55e-17
top-swap residual                 0
minimum child eigenvalue          0
maximum child eigenvalue          1 - 4.44e-16
minimum complement eigenvalue     4.44e-16
minimum reduced-LMI eigenvalue    -6.72e-34
incidence-sector commutator       0
```

Therefore the upper bound is attained and is the certified global optimum over all positive child effects for this duplicate-top cylinder.

An unrestricted numerical search over the exact reduced LMIs independently converged to

```text
eta = 0.707106781187
```

from all three starting points. This is confirmation, not the source of the proof.

## Quantum phase retained

The Hesse triangle's Bargmann invariant scales as

\[
\mathcal B_\eta=\eta^3\mathcal B_1.
\]

At the optimum,

\[
\frac{|\mathcal B_{\eta_*}|}{|\mathcal B_1|}
=\eta_*^3
=\frac1{2\sqrt2}
\approx0.353553.
\]

Its phase remains exactly

\[
\arg\mathcal B_{\eta_*}=\frac\pi3.
\]

Thus topology-changing symmetry removes about (64.6\%\) of the sharp triangular coherence but leaves an order-one, gauge-invariant remainder. This is not a tiny numerical survival.

## Interpretation

The sequence of gates now says:

1. bare two-history erasure has no physical phase;
2. decorated Hesse comparison supplies a genuine triangular phase;
3. its sharp form is incompatible with symmetric topology change;
4. exact covariance is restored by reducing its visibility to (1/\sqrt2), not to zero.

This is a concrete version of the constraint-relaxation idea. The incompatible constraint was sharp, lossless identification of histories. Conservation, unlabeled causal covariance and quantum phase can coexist when comparison is intrinsically noisy.

It also suggests a physical reading: topology creation acts like unavoidable quantum information loss. The amount is not inserted as a fitted coupling in this cylinder; it is fixed by the (1/3) overlap between the shared history and the Hesse comparison subspace.

That last interpretation remains provisional until another nonisomorphic cylinder yields a compatible bound.

## Premortem ledger

| check | status | note |
|---|---|---|
| analytical test first | CLEAN | The 81-dimensional problem reduces to four (9\times9) LMIs and one generic two-plane. |
| observable well-defined | CLEAN | (eta) scales fixed-trace off-diagonal coherence; the measured phase is the gauge-invariant Bargmann phase. |
| smuggled assumption | **DECLARED** | The scalar baseline (I/3) is natural but not dynamically derived. |
| algorithm artifact | CLEAN | The result has an analytic upper bound and explicit saturating effect. |
| effect size | CLEAN | (35.36\%\) of the sharp Bargmann magnitude remains. |
| simplest alternative | REJECTED | The duplicate-top cylinder does not force (eta=0). |
| falsifiability | CLEAN | Intersecting constraints from further cylinders may still drive the universal visibility to zero. |

## Next gate

This value is universal for one cylinder, not for all causal growth. The disciplined next test is a second, nonisomorphic topology-changing extension with a different slice intersection:

1. derive its exact symmetry-reduced feasibility interval;
2. obtain its maximum (eta_2);
3. intersect the allowed intervals; and
4. check whether the same (I/3) baseline and (pi/3) phase transport naturally.

If several independent cylinders retain a common positive interval, unsharp quantum geometry becomes a credible universal mechanism. If their intersection tends to zero, classicalization reappears at larger causal complexity.

## Reproduction

```powershell
python working/hesse_unsharp_extension_gate.py
```

The complete certificate is `working/hesse_unsharp_extension_gate.json`.
