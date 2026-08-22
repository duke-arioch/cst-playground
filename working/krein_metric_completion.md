# Krein metric completion of the finite decorated CST event algebra

## Corrected result

The record-matching metric (H_3=I) is **not** a metric-independent
positivity obstruction.  A dense positive terminal metric commuting with the
charge-conjugation parity exists for which the entire finite Boolean cylinder
algebra of the actual

\[
1\longrightarrow5\longrightarrow41
\]

decorated Rideout--Sorkin process has strictly positive generalized Born
quadratic on every nonempty event.

This corrects the provisional interpretation in `krein_rs_actual.md`.  The
two negative elementary events found under record matching are real, but they
diagnose that boundary metric; they do not have invariant status.

## 1. Complete compatible metric cone

On the terminal Nambu space, charge conjugation is the linear involution

\[
\kappa_3=\begin{pmatrix}0&P_3\\P_3&0\end{pmatrix}.
\]

Its two eigenspaces both have dimension 41.  Every strictly positive metric
commuting with \(\kappa_3\) is therefore

\[
H_3=U\begin{pmatrix}H_+&0\\0&H_-\end{pmatrix}U^\dagger,
\qquad H_\pm>0,
\]

where the columns of (U) are the parity eigenvectors.  The dense search
parameterizes (H_+=L_+L_+^\dagger) and
(H_-=L_-L_-^\dagger), so it covers the complete interior of the compatible
terminal cone rather than a diagonal ansatz.

The earlier attempted local no-go fails because the two problematic source
sectors are exchanged by charge conjugation; they are not individual fixed
points.  Off-diagonal metric coherences between those sectors are precisely
what a diagonal search removes.

## 2. Three successive falsification tests

The calculation deliberately separated three increasingly strong notions of
positivity.

1. **Elementary atoms.**  A dense witness with terminal condition number
   (23.7) makes all 66 elementary event quadratics positive.  The smallest is
   (5.80\times10^{-6}).  This already falsifies a boundary-independent
   two-event obstruction.
2. **All atoms and pairs.**  Reoptimization produces a witness with terminal
   condition number (66.8) for which every singleton and every two-event
   Boolean union is positive.  A larger 20-event union is nevertheless
   negative, showing that degree-two tests do not establish event-algebra
   positivity.
3. **The full finite Boolean algebra.**  A cutting-plane search retains 30
   adversarial negative subsets and reoptimizes against all of them.  The
   resulting witness has condition numbers

   \[
   \operatorname{cond}(H_1)=1.09,\qquad
   \operatorname{cond}(H_2)=12.4,\qquad
   \operatorname{cond}(H_3)=116.
   \]

   All 66 atoms remain positive, with minimum
   (7.07349929\times10^{-5}).

## 3. Global Boolean certificate

For a fixed stage, let (Q) be the Hermitian event Gram matrix

\[
Q_{ef}=\operatorname{tr}
\left(G_{\rm in}^{-1}A_e^\dagger G_{\rm out}A_f\right).
\]

A Boolean union with indicator (x\in\{0,1\}^N) has quadratic

\[
q(x)=x^T\operatorname{Re}(Q)x.
\]

The stage-12 algebra has only five atoms and is checked exhaustively.  The
stage-23 problem has 61 binary variables.  Introducing
(y_{ij}=x_ix_j) and the exact binary McCormick constraints turns its global
minimum into a mixed-integer linear program with 1,830 product variables.

The solver returns

\[
\min_{x\ne0}q(x)=7.07349929\times10^{-5}
\]

with the same dual lower bound and zero MIP gap.  The minimizing set is the
singleton event 19.  Thus every one of the (2^{61}-1) nonempty stage-23
Boolean unions is positive for this witness.

This result is nontrivial: \(\operatorname{Re}(Q)\) still has 17 negative
eigenvalues and entries as low as (-0.721).  Positivity holds on the Boolean
hypercube, not on the full real linear span.

## 4. What the Bateman--Turok connection now says

The strongest connection is no longer an event-selection rule.  It is a
**metric-completion principle**:

> A charge-conjugation-compatible fundamental symmetry can be transported
> through CST growth, while a suitable positive metric in its commutant
> completes the finite cylinder algebra to a positive quantum measure.

The indefinite Krein description and the positive CST quantum measure are
then two presentations of the same finite-stage process, related by the
moving Hilbert geometry (H_n=G_n\kappa_n).  What is genuinely new is not
negative probability, but the nontrivial geometry required to remove it.

The staged tests also expose an important distinction:

- positivity of elementary moves;
- positivity of low-degree coarse grainings;
- positivity on the full Boolean event algebra;
- positivity on the unrestricted complex operator span.

The first three can hold while the fourth fails.  This is exactly the
separation appropriate to quantum measure theory, where physical events are
Boolean subsets but arbitrary signed operator combinations are not events.

## 5. Remaining limitations and next theorem

- The metric entries and MILP certificate are numerical.  The positive margin
  is comfortably above floating residuals, but an interval or algebraic
  rationalization would turn this into a machine-checkable proof.
- This is a finite-stage result.  The key CST question is whether compatible
  positive completions exist uniformly as the causet grows, and how
  \(\operatorname{cond}(H_n)\) scales.
- The metric is constructed, not uniquely derived.  A physical principle
  selecting it—minimal condition number, locality, covariance, or an
  inductive-limit criterion—is still needed.
- Positivity on each finite Boolean algebra must ultimately be compatible
  with cylinder restriction and extension to the covariant event algebra.

The next sharp conjecture is therefore:

> Every finite injective charge-conjugation-equivariant decorated CST transfer
> admits a compatible metric completion positive on its finite Boolean
> cylinder algebra; the genuine obstruction, if any, appears only as loss of
> uniform metric control in the infinite-growth limit.

The present (1\to5\to41) construction is the first nontrivial test case for
that conjecture.

## Reproducible artifacts

- `krein_metric_feasibility.py`: complete dense-cone atom search;
- `krein_boolean_optimize.py`: all-singleton/all-pair search;
- `krein_boolean_cutting.py`: retained-subset cutting-plane search;
- `krein_boolean_witness.py`: independent replay and global Boolean MILP;
- `krein_cut_witness.npz`: final compatible metric witness.
