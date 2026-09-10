# Global holonomy-amplitude extension and Doob-boundary theorem

## Status

`D48 derived_contract`, with an exact rational certificate on the first three
post-diamond levels.

The theorem classifies positive global deformations relative to any strictly
positive projective/refoliation-covariant reference kernel. A transitive-
percolation kernel at `p=2/5` is used only as a finite reference witness. It is
not adopted as the programme's dynamics.

## 1. Question

C52 supplies a local binary instrument in which the inherited `F3^2`
holonomy orbit controls amplitudes for two nonisomorphic appends. The global
question is whether the same zero/nonzero-orbit choice can be normalized over
every legal child at every later causet while retaining path independence.

Three logically different constructions must be separated:

1. row-normalize the desired local class probabilities at every causet;
2. repair the resulting path dependence by an endpoint potential;
3. determine whether that potential is an autonomous law or future-boundary
   data.

## 2. Direct all-child normalization

Retain the original four-event diamond as a distinguished completed region.
For every later precursor `S`, define two intrinsic classes:

- `open`: `S` does not contain the diamond's top;
- `full`: `S` contains the top and hence its full causal past.

Let `K(C,S)>0` be a reference kernel, and let

`B_x(C)=sum_(S in class x) K(C,S)`.

The most direct globalization of C52 is

`K_q(C,S)=q K(C,S)/B_open(C)` for open `S`,

`K_q(C,S)=(1-q)K(C,S)/B_full(C)` for full `S`.

It is exactly normalized for every `C`. In the positive reference certificate
it also preserves the odds between the original open/full alternatives after
adjoining an isolated disjoint spectator. Thus the Bell-style spectator test
does not diagnose the failure.

The refoliation equation does. For independent appends `S,T`, it requires

`K_q(C,S)K_q(C+S,T)=K_q(C,T)K_q(C+T,S)`.

Although the reference factors and the two numerator class weights commute,
the intermediate normalization factors need not agree. Through the first 576
post-diamond squares, both `q=4/5` and `q=1/5` fail exactly 186 squares. The
maximum probability defect is `48/3125`; the maximum positive-amplitude defect
is `0.0441698517346`.

This is not a failure of gauge covariance or elementary locality. It is a
global path-consistency obstruction created by context-dependent
normalization.

## 3. General positive repair

Let `K` and `K'` be strictly positive normalized kernels on the same append
graph. Suppose their path Radon--Nikodym ratio depends only on the endpoints,
as required for positive refoliation covariance. Fixing a root and defining
`F(C)` as that endpoint ratio gives

`K'(C,D)/K(C,D)=F(D)/F(C)`.

Thus every such deformation is a Doob transform

`K^F(C,D)=K(C,D)F(D)/F(C)`.

Normalization of `K^F` is equivalent to

`F(C)=sum_D K(C,D)F(D)`.

Therefore the missing global datum is precisely a positive harmonic function
on the append graph. Positive amplitudes can be taken as square roots of the
Doob probabilities; independent `U(1)` path phases remain separately
classified cocycle data.

## 4. Finite caps always repair the law—but as boundary data

At a finite horizon `N`, choose any positive terminal payoff `F_N`. Backward
propagation

`F_n(C)=sum_D K(C,D)F_(n+1)(D)`

constructs an exactly normalized, refoliation-covariant Doob process. Using

`F_N(C,h)=r_h^{n_full(C)}`

and choosing `r_zero=3/8`, `r_nonzero=6` reproduces the C52 probabilities
`4/5` and `1/5` at a one-step cap.

All finite-horizon checks through three steps have zero normalization and
refoliation failures. But the first-step kernels change when the terminal cap
moves:

| sector | `TV(H1,H2)` | `TV(H2,H3)` |
|---|---:|---:|
| `h=0` | `1/30` | `65/2082` |
| `h!=0` | `8/165` | `5240/214269` |

The repair therefore implements a mathematically consistent
“will-have-been” reweighting. It is not an autonomous time-homogeneous law
unless a projective infinite-horizon harmonic function is supplied.

## 5. Minimal autonomous exponential obstruction

Try to use the same local exponential potential at every depth:

`F(C,h)=r_h^{n_full(C)}`.

Because one append either leaves `n_full` unchanged or increases it by one,
the harmonic equation becomes

`1=B_open(C)+r_h B_full(C)`

` =1+(r_h-1)B_full(C)`.

The full precursor always exists and the reference is strictly positive, so
`B_full(C)>0`. Hence

`r_h=1`.

The only horizon-independent member of this minimal exponential family is
the fibre-blind law. The desired C52 contrast cannot be promoted by merely
reusing a fixed local tilt at every step.

## 6. Interpretation

This result neither kills C52 nor derives a global law.

- C52 proves local holonomy-to-geometry amplitude coupling is consistent.
- D48 proves naive global row normalization is insufficient even though it
  passes the tested spectator condition.
- Global positive path consistency converts the missing choice into a
  positive harmonic function.
- Finite harmonic functions are generated by terminal boundary payoffs.
- The minimal autonomous local potential has only the trivial fibre-blind
  solution.

More general possibilities remain: evolving rather than inherited holonomy,
non-diagonal controls, additional local state, or a nontrivial positive
infinite-tail harmonic function. But the last of these is again boundary data
unless an independent principle selects it.

The next gate should consequently study whether the *newborn conserved
increment itself*, rather than a fixed inherited holonomy, supplies a local
martingale. A martingale observable would give a harmonic function without a
distinguished terminal cap; its absence would close the simplest autonomous
route.

## Reproducibility

Run:

`python working/support_global_holonomy_amplitude_extension_gate.py`

Machine-readable output:
`support_global_holonomy_amplitude_extension_gate.json`.

Human-readable certificate:
`support_global_holonomy_amplitude_extension_gate_result.md`.
