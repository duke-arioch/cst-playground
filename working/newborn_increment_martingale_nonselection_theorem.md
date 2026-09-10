# Newborn conserved-increment martingale nonselection theorem

## Status

`D49 derived_contract`, with exact finite-group and archive certificates.

The theorem uses the D45 coherent-Haar newborn cycle coordinate and the
retained increment archive. It makes no CSG assumption.

## 1. Two filtrations give different answers

Let `X_n in F3^2` be an independent newborn conserved cycle increment in the
D45 Haar state. There are two possible notions of current state:

1. the compressed accumulated holonomy
   `H_n=X_1+...+X_n`;
2. the full append-only archive `(X_1,...,X_n)`.

They do not have the same positive martingales.

## 2. Compressed holonomy: constants only

For every present value `h`, Haar addition gives

`P(H_(n+1)=k | H_n=h)=1/9`.

A harmonic function therefore satisfies

`F(h)=1/9 sum_k F(k)`

for every `h`, so it is constant. The exact matrix `I-P` has rank eight and
one-dimensional kernel.

More generally, every real harmonic function on a finite irreducible Markov
chain is constant by the maximum principle: at a maximizer, harmonicity and
positive reachability force every reachable value to share the maximum.

Thus no nonconstant positive autonomous Doob factor can be a function only of
the current finite holonomy state.

## 3. Full archive: a one-parameter invariant family

`GL(2,3)` acts with two orbits on `F3^2`: zero and nonzero. Let

`S(0)=8`, `S(x)=-1` for `x!=0`.

This is the sum of the eight nontrivial characters and has Haar mean zero.
Every normalized `GL(2,3)`-invariant one-step likelihood can be written

`w_epsilon(x)=1+epsilon S(x)`

with strict positivity precisely for

`-1/8 < epsilon < 1`.

Then

`M_n=product_(i=1)^n w_epsilon(X_i)`

satisfies

`E[M_(n+1)|F_n]=M_n`.

The gate checks this exactly through depth four for `epsilon=1/10` and
`epsilon=-1/20`, with zero conditional failures.

These martingales genuinely require the archive. The histories `(0,0)` and
`(v,-v)` have the same accumulated holonomy zero but weights
`w(0)^2` and `w(v)^2`, which differ whenever `epsilon!=0`.

## 4. The martingale is another law in disguise

Define

`Q_epsilon(x)=Haar(x) w_epsilon(x)`.

This is a normalized increment probability, and on length-`n` histories

`M_n=dQ_epsilon^n/dHaar^n`.

So the positive archive martingale is exactly the likelihood ratio of a
freely chosen alternative increment law. `GL(2,3)` symmetry and positivity
reduce the freedom to one parameter but do not select `epsilon`. The two test
values lie at total variation `4/45` and `2/45` from Haar respectively.

Calling `M_n` intrinsic because it is computed from existing records would
therefore be misleading. Its data are intrinsic; its weighting parameter is
new law or boundary data.

## 5. Increment-only normalization cannot change geometry probabilities

Let a geometry branch `D` have prior probability `K(D|C)` and produce any
number `r(D)` of conditionally independent newborn increments. If its
increment factor satisfies

`E[M_D | D,C]=1`,

then after integrating the decorations,

`K'(D|C)=K(D|C) E[M_D|D,C]=K(D|C)`.

This is independent of `r(D)`. The exact control uses geometry probabilities
`(1/2,1/3,1/6)` and newborn ranks `(0,1,2)` and obtains TV zero after the
martingale tilt.

Consequently a normalized increment-only martingale can change the decoration
measure and, in an amplitude formulation, relative phases or interference.
It cannot change the diagonal geometry marginal.

## 6. What would change geometry

If instead

`E[M_D|D,C]=c_D`

depends on the child, then

`K'(D|C)=K(D|C)c_D`.

The gate's illustrative means `(6/5,4/5,4/5)` have total expectation one and
shift the example geometry distribution by TV `1/10`. But the numbers `c_D`
are precisely an explicit state-to-geometry coupling. They are not derived
from the normalized newborn increment martingale.

Global path consistency would additionally subject these branch-dependent
means to the D48 harmonic/Doob condition.

## 7. Consequence

The simplest intrinsic-martingale route is closed:

- finite compressed holonomy has no nonconstant positive harmonic function;
- the durable archive supports nonconstant martingales only because it can
  retain likelihood ratios for alternative increment laws;
- normalized increment-only likelihoods leave geometry probabilities fixed;
- geometry backreaction requires branch-dependent means, which reintroduce
  the coupling we were trying to derive.

This explains why durable memory is necessary for nontrivial process
structure but is not sufficient to select geometry dynamics.

The remaining first-principles possibilities must involve more than an
independent Haar increment: an evolving non-ergodic conserved sector, a local
constraint that couples the number/type of allowable geometry children to
the increment support before normalization, or a separately justified
boundary/infinite-tail state.

## Reproducibility

Run:

`python working/support_newborn_increment_martingale_gate.py`

Machine-readable output:
`support_newborn_increment_martingale_gate.json`.

Human-readable certificate:
`support_newborn_increment_martingale_gate_result.md`.
