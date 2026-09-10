# Covariant exact-sum channels and the purity obstruction

## Purpose and scope

The coherent blocking gate found that the normalized zero-relative-character
outcome drives finite heat toward coherent Haar, but with non-unit success
probability.  Its natural trace-preserving completion instead flows toward the
maximally mixed state.  This note classifies the entire finite-dimensional
channel problem far enough to distinguish a theorem from a feature of that
particular completion.

There are three levels of statement:

1. the dilation and output-diagonal classification uses only exact deterministic
   addition and trace preservation;
2. translation covariance reduces the remaining freedom to a positive-definite
   difference kernel;
3. the partial-trace channel is selected only after explicitly requiring the
   environment record to be independent of the sum coordinate.

The third condition is additional structure.  It is not silently identified
with CST covariance.

## Setup

Let `G` be a finite abelian group of order `d`, and let

\[
\mathcal H_G=\ell^2(G).
\]

We study CPTP channels

\[
\mathcal C:B(\mathcal H_G\otimes\mathcal H_G)
\longrightarrow B(\mathcal H_G)
\]

that implement the exact classical sum on basis inputs:

\[
\mathcal C(|x,y\rangle\langle x,y|)
=|x+y\rangle\langle x+y|. \tag{1}
\]

For `G=F_3^2`, two is invertible and we may use

\[
s=x+y,\qquad q=x-y,
\]

as bijective sum/provenance coordinates.  The assumption-free statements do
not require this particular choice of fiber coordinate.

## Theorem 1: exact-sum Stinespring classification

Every channel satisfying (1) has a Stinespring isometry of the form

\[
V|x,y\rangle=|x+y\rangle|e_{x,y}\rangle. \tag{2}
\]

For each fixed sum `s`, the `d` record states belonging to its decomposition
fiber are orthonormal:

\[
\langle e_{x',y'}|e_{x,y}\rangle=\delta_{xx'}\delta_{yy'}
\quad\text{when }x+y=x'+y'. \tag{3}
\]

There is no orthogonality requirement between records belonging to different
sums, because their system outputs are already orthogonal.

Equivalently, exact-sum channels are classified by Gram matrices

\[
\Gamma_{(x,y),(x',y')}
=\langle e_{x',y'}|e_{x,y}\rangle \tag{4}
\]

such that

- `Gamma` is positive semidefinite;
- every diagonal entry is one;
- the restriction to each fixed-sum fiber is the `d x d` identity.

On matrix units,

\[
\mathcal C(|x,y\rangle\langle x',y'|)
=\Gamma_{(x,y),(x',y')}|x+y\rangle\langle x'+y'|. \tag{5}
\]

Conversely, every Gram matrix with these properties defines a CPTP exact-sum
channel by (5).  The minimum environment dimension is `rank Gamma`, hence is
at least `d`; the bound is attained.

### Proof

The output in (1) is pure.  Every purification of a pure state is a product,
which gives (2).  Isometry of `V` then gives (3).  Equations (4)--(5) follow by
tracing the environment.  Conversely, factor a positive `Gamma` as a Gram
matrix, use its vectors in (2), and apply the fiber-identity condition to
verify `V^dagger V=I`.  Gram rank is the minimum dilation dimension, and every
fiber supplies `d` mutually orthogonal vectors.  QED.

## Corollary 1: the universal output-diagonal law

Write a pure microscopic input in fiber coordinates as

\[
|\psi\rangle=\sum_{s,q}c_{s,q}|s,q\rangle.
\]

Every exact-sum CPTP channel has

\[
\langle s|\mathcal C(|\psi\rangle\langle\psi|)|s\rangle
=\sum_q|c_{s,q}|^2. \tag{6}
\]

For a product input `|a> tensor |a>`, (6) is precisely the classical
convolution of `p_x=|a_x|^2` with itself.

This diagonal is independent of `Gamma`, covariance, environment dimension,
or the choice of records across different sum fibers.

By contrast, the normalized coherent zero-character fold has diagonal

\[
p^{(0)}_s=
\frac{|\sum_qc_{s,q}|^2}{\sum_t|\sum_qc_{t,q}|^2}. \tag{7}

Unless (6) and (7) agree, **no deterministic exact-sum CPTP channel can
reproduce the heralded coherent-fold state**, irrespective of how its
environment is engineered.  This is the first purity obstruction and is
stronger than the finite affine-correction census.

## Theorem 2: exact purity criterion

Define the conditional environment vectors

\[
|E_s(\psi)\rangle=\sum_qc_{s,q}|e_{s,q}\rangle. \tag{8}
\]

Then

\[
V|\psi\rangle=\sum_s|s\rangle|E_s\rangle,
\qquad
\rho_{s,t}=\langle E_t|E_s\rangle. \tag{9}

The reduced output is pure exactly when all nonzero `E_s` are collinear.  More
quantitatively,

\[
\operatorname{tr}\rho^2
=\sum_{s,t}|\langle E_t|E_s\rangle|^2\leq
\left(\sum_s\|E_s\|^2\right)^2=1, \tag{10}

and equality in Cauchy--Schwarz holds exactly at collinearity.

Thus deterministic pure coarse states are possible, but only when the input
and the cross-fiber environment identifications satisfy a joint alignment
condition.  Exact addition alone does not select that alignment.

The coherent Haar product is an exceptional aligned state for the natural
relative-record channel.  Finite heat is not.  A channel deliberately designed
to align one chosen heat state would encode that state in its cross-fiber
record frames; it would be a state-dependent law unless independently derived.

## Theorem 3: translation-covariant Gram kernels

Assume `G` has odd order so that `(x,y)<->(s,q)` is bijective.  Let independent
input translations act by

\[
(x,y)\mapsto(x+a,y+b),
\]

which is equivalent to

\[
(s,q)\mapsto(s+u,q+v),\qquad u=a+b,\ v=a-b.
\]

Demand covariance with output translation by `u`.  In the Gram description,
this is equivalent to

\[
\Gamma_{s,q;t,r}=g(t-s,r-q), \tag{11}
\]

where the translation-invariant matrix defined by `g` is positive semidefinite,

\[
g(0,0)=1,\qquad g(0,v)=0\quad(v\ne0). \tag{12}
\]

Conversely, every positive-definite difference kernel satisfying (12) defines
a translation-covariant exact-sum channel.  Additional automorphism or swap
covariance imposes the corresponding invariances on `g`; it does not remove
the kernel altogether.

Important examples are

```text
full provenance:       g(u,v) = delta(u,0) delta(v,0), environment dimension d^2
relative record only:  g(u,v) = delta(v,0),            environment dimension d
linear record shear:   g(u,v) = delta(v,L u),           environment dimension d
```

The linear shears show explicitly that translation covariance plus minimum
environment dimension does not uniquely select the relative-record channel.

### Proof

Covariance requires the Gram matrix to be invariant under simultaneous
translation of both index pairs by `(u,v)`.  Therefore it depends only on their
difference, giving (11).  The fixed-sum orthogonality condition in Theorem 1 is
exactly (12).  Positivity and the converse follow from the Gram classification.
QED.

## Theorem 4: full covariant cone and pure-output feasibility

Finite-group Bochner theory makes Theorem 3 constructive.  Let `k,l` label
characters dual to the sum and relative coordinates.  Every positive-definite
difference kernel has a unique expansion

\[
g(u,v)=\sum_{k,l}w_{k,l}\chi_k(u)\chi_l(v),
\qquad w_{k,l}\geq0. \tag{13}
\]

The fixed-fiber identity (12) is equivalent to

\[
\sum_k w_{k,l}=\frac1d\quad\text{for every }l. \tag{14}
\]

Thus the full translation-covariant exact-sum channel cone is a product of
`d` simplices.  Its extreme points choose one sum character `k(l)` for each
relative character.  For `F_3^2` there are `9^9=387,420,489` extreme points;
the 81 linear record shears are only the linear assignments among them.

For input amplitudes `c_(s,q)`, define the unnormalized relative Fourier
vectors

\[
f_l(s)=\sum_qc_{s,q}\chi_l(-q),
\qquad (D_k f_l)(s)=\chi_k(-s)f_l(s). \tag{15}
\]

Substitution of (13) into (9) gives

\[
\mathcal C_w(|\psi\rangle\langle\psi|)
=\sum_{k,l}w_{k,l}|D_kf_l\rangle\langle D_kf_l|. \tag{16}

Because (14) forces every relative-character column to carry nonzero total
weight, a pure covariant output exists **if and only if** one can choose a
character `k(l)` for every nonzero `f_l` such that all vectors
`D_(k(l)) f_l` are collinear.  Necessarily, all normalized magnitude profiles
`|f_l|/||f_l||` coincide.  If the magnitude condition passes, the remaining
character phases give a finite exact alignment test.  Conversely, an aligned
choice placed at the corresponding extreme point attains a pure output.

This criterion covers the entire covariant cone without enumerating its
extreme points or solving a rank-constrained SDP.

For any point in the cone, convexity of purity and the rearrangement inequality
give the useful bound

\[
\operatorname{tr}\rho^2
\leq\frac1{d^2}\sum_{l,m}
\left(\sum_s|f_l(s)||f_m(s)|\right)^2. \tag{17}

For the project's finite `F_3^2` heat state, every `f_l` is nonzero, their
normalized magnitude profiles have rank four, and the smallest non-reference
character-alignment defect is `0.732636161568`.  Equation (17) gives

\[
\operatorname{tr}\rho^2\leq0.922460661278<1. \tag{18}

for **every** translation-covariant exact-sum CPTP channel.  Hence no untested
covariant environment kernel closes the finite-heat pure-output loophole.

For coherent Haar, all eight nontrivial relative Fourier vectors vanish.
Only the trivial sector contributes, so the alignment criterion passes and
the bound equals one.  Haar is therefore an exceptional boundary ray for an
exact algebraic reason, not because of numerical attraction alone.

## Corollary 2: when partial trace is unique

If one adds the stronger condition that the environment carries only the
relative record and has no sum-dependent frame,

\[
|e_{s,q}\rangle=U|q\rangle
\quad\text{with one }U\text{ independent of }s, \tag{19}

then `Gamma_{s,q;t,r}=delta_{qr}` and

\[
\mathcal C(\rho)=\operatorname{tr}_q(W\rho W^\dagger), \tag{20}

where `W` is the reversible sum/relative coordinate change.  This is the
relative-character TP completion tested numerically.

Equation (19) is a genuine record-semantics assumption.  Calling it merely
“covariance” would overstate the result.

## Consequence for the CST programme

The channel question is now divided cleanly:

```text
derived from exact deterministic addition:
    Stinespring/Gram classification
    at least d environment states
    classical-convolution output diagonal
    collinearity criterion for pure coarse output

derived after translation covariance:
    positive-definite difference-kernel classification
    Bochner simplex parameterization
    exact character-alignment criterion for pure outputs
    no pure covariant output for the finite F3^2 heat state

derived only after sum-blind relative-record semantics:
    the partial-trace completion
    generic finite-heat flow toward mixed Haar in the tested F3^2 model

not derived:
    selection of the zero-character branch
    a cross-fiber record frame aligned to the heat state
    a physical rule choosing coherent Haar rather than mixed Haar
```

The obstruction is not “CPTP maps cannot produce pure states.”  They can.  It
is that exact sum fixes the diagonal, while purity additionally requires a
global alignment of environment vectors that neither addition nor covariance
selects.  This is exactly where state/boundary information can enter.

## Premortem audit

| Check | Status | Note |
|---|---|---|
| 1. Analytical test first | CLEAN | Pure-output dilation and Gram positivity give the classification before any scan. |
| 2. Observable well-defined | CLEAN | Output diagonal, density purity, and environment-vector collinearity are channel invariants. |
| 3. Smuggled assumptions | CLEAN | Exact sum, translation covariance, and sum-blind record semantics are separate hypotheses. |
| 4. Physical vs artifact | CLEAN | The main statements are finite-dimensional identities; enumeration is only a certificate. |
| 5. Effect size | CLEAN | The finite-heat diagonal mismatch and purity losses are reported quantitatively. |
| 6. Simplest alternative | CLEAN | Classical convolution plus discarded provenance is retained as the sufficient explanation. |
| 7. Falsifiability | CLEAN | A TP exact-sum channel violating (6), a non-Gram channel, or a pure output with non-collinear conditional records would refute the core theorem. |
