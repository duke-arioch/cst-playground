# Whole-history phase/geometry functional gate

## Verdict

**The proposed Gram law is strongly positive but not normalized.  Its minimal
normalized completion is a boundary instrument, not geometric backreaction.**

For histories with fixed CSG weights, the proposal was

\[
 D_\sigma(h,h')=\sqrt{p_hp_{h'}}
 \operatorname{Tr}\!\left(\rho_\sigma V_{h'}^\dagger V_h\right).
\]

Strong positivity is automatic because this is an operator Gram matrix.  But
for two histories of weights `p` and `1-p`, its total quantum measure is

\[
 \mu(\Omega)=1+2\sqrt{p(1-p)}
 \operatorname{ReTr}(\rho_\sigma V_1^\dagger V_0).
\]

Therefore exact normalization and the fixed CSG diagonal require the real
cross term to vanish.  That is precisely the term needed to change the measure
of a coarse event containing both histories.

## Cubic control

Using the completed-region shape weights `(1/4,3/4)`, set `V_C=I` and take
`V_V` to be the three-top cyclic permutation.  This is the strongest simple
cubic control because

\[
 \operatorname{Tr}(\rho_3(\sigma)V_V)=\operatorname{Tr}(\sigma^3).
\]

It is deliberately **not** claimed as a derived shape transport.

| phase | cubic overlap | total measure | normalization failure | CSG-diagonal error after normalization |
|---|---:|---:|---:|---:|
| standard_sector | 0.250000 | 1.216506 | 0.216506 | 0.133480 |
| maximally_mixed | 0.111111 | 1.096225 | 0.096225 | 0.065834 |
| coherent_uniform | 1.000000 | 1.866025 | 0.866025 | 0.348076 |
| generic_phase | 0.254124 | 1.220078 | 0.220078 | 0.135285 |

Every kernel is positive and has the exact pre-normalization CSG diagonal.
But even the smallest normalization failure is
`0.096225`.  Dividing by the total repairs one axiom
only by violating the other.

## The lawful repair is a cap instrument

The cross term can be placed with opposite signs in two complementary outcome
kernels,

\[
 D_\pm={1\over2}
 \begin{pmatrix}
 p & \pm\sqrt{p(1-p)}c^*\\
 \pm\sqrt{p(1-p)}c & 1-p
 \end{pmatrix}.
\]

Both kernels are positive; their probabilities sum to one, and forgetting the
outcome gives exactly `diag(p,1-p)`:

| phase | coherent-cap probability | anti-cap probability | unread recovery residual |
|---|---:|---:|---:|
| standard_sector | 0.608253 | 0.391747 | 0.000e+00 |
| maximally_mixed | 0.548113 | 0.451887 | 0.000e+00 |
| coherent_uniform | 0.933013 | 0.066987 | 0.000e+00 |
| generic_phase | 0.610039 | 0.389961 | 0.000e+00 |

The worst neutral-spectator cylinder residual is
`6.939e-18`.  Thus the construction is a valid
phase-sensitive completed-boundary measurement.  It does not change the
unread causal-geometry distribution and hence does not supply bulk
backreaction.

## The required transport is also missing

The current transport inventory closes the remaining loophole:

```text
five-event common future     -> flat refoliation holonomy
neutral six-event Wilson     -> geometry x Wilson Gram factorization
cut/Wilson exchange square   -> projective gauge transport; invariant arm reads diagonal
completed qutrit Q and caps  -> identity on the internal qutrit.
```

No derived map assigns the three-cycle, or any other nonidentity qutrit
operator, as relative transport between the two causal shapes.  Adding one
would reintroduce the arbitrary phase-to-geometry channel classified in the
previous 480-dimensional obstruction.

## Consequence

The whole-history proposal does not yet cross the boundary to quantum causal
geometry:

```text
operator Gram pairing             -> strong positivity for free
one complete geometry functional  -> normalization fails when response is nonzero
complementary cap outcomes         -> normalized quantum boundary physics
unread/future causal geometry      -> classical CSG distribution
```

This corrects the proposed ansatz rather than merely returning another null
fit.  A successful whole-history theory needs a physically derived family of
class operators satisfying a completeness/cylinder identity before the state
is inserted.  Neither arbitrary off-diagonal kernels nor a state-dependent
global normalization is acceptable.

No relative shape transport, cap interpretation, or non-Markov growth law was
installed.
