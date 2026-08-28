# Exchangeable cluster/extremality gate

## Verdict

**The existing append/cap architecture does not imply exchangeable tail
clustering or extremality.**  If gauge-invariant disjoint-block clustering is
imposed as a state condition, it removes de Finetti mixtures but leaves the full
two-dimensional continuum of extremal orbit phases
`Delta_2 / S3`.  In particular, the latent-pair phase `U2` passes.

The only tested condition that selects `U3` is clustering of a *raw label
occupancy*.  That read is not gauge invariant in the current CST
interpretation.  Using it would amount to making the decoration frame
physical, or separately forbidding spontaneous label-symmetry breaking.

## Why `(x,z)` is insufficient

For a de Finetti frequency vector `p`, define

\[
 q_2(p)=\sum_a p_a^2,\qquad q_3(p)=\sum_a p_a^3.
\]

Then `x=E_mu[q2]` and `z=E_mu[q3]`.  For disjoint blocks,

\[
 \langle E_{12}E_{34}\rangle_c=\operatorname{Var}_\mu(q_2),\quad
 \langle T_{123}T_{456}\rangle_c=\operatorname{Var}_\mu(q_3),\quad
 \langle E_{12}T_{345}\rangle_c=\operatorname{Cov}_\mu(q_2,q_3).
\]

The extremal orbit phase represented by
`p=(3/5,3/10,1/10)` and the mixture

\[
 {243\over500}U_3+{54\over125}U_2+{41\over500}U_1
\]

have exactly the same
`(x,z)=(23/50,61/250)`.  The extremal phase has all three connected
correlators zero.  The mixture instead has

\[
 \operatorname{Var}(q_2)=81/2500,\quad
 \operatorname{Var}(q_3)=6933/125000,\quad
 \operatorname{Cov}(q_2,q_3)=261/6250.
\]

Thus a clustering gate genuinely needs separated four- and six-top reads;
no point in the `(x,z)` triangle is intrinsically "mixed" or "extremal."

Here "separated" means disjoint blocks in the exchangeable top index.  The
tops still share a causal base and the construction has no distance parameter
to send to infinity.  This is therefore an exact tail-triviality/ergodicity
test, not yet a macroscopic spacetime cluster-decomposition theorem.

## What physical clustering classifies

An extreme `S3`-invariant exchangeable state is the uniform measure on the
permutation orbit of one vector `p`.  Equality observables depend only on the
orbit, so each such phase clusters.  The orbit space `Delta_2/S3` is still
two-dimensional.  Indeed the Jacobian of the moment map is

\[
 {\partial(q_2,q_3)\over\partial(p_1,p_2)}
 =6(p_1-p_3)(p_2-p_3)(p_2-p_1),
\]

which is `-9/50` at the test point.  So extremality changes the convex
geometry from the moment triangle to its nonconvex moment image, but does not
reduce the number of continuous state coordinates.

The three previously distinguished phases all pass equality clustering:

| phase | `(x,z)` | equality clustering | raw-label covariance |
|---|---:|---:|---:|
| `U3` | `(1/3,1/9)` | pass | `0` |
| `U2` | `(1/2,1/4)` | pass | `1/18` |
| `U1` | `(1,1)` | pass | `2/9` |

For a symmetrized orbit phase,

\[
 \langle 1[X_1=a]1[X_2=a]\rangle_c={3x-1\over9}.
\]

It vanishes only at `U3`.  This is the ordinary order parameter for an
unbroken label-symmetric pure phase, not a relational equality observable.
It cannot be used as a CST selection rule unless the label frame is promoted
from gauge/reference data to physical data.

## Does append/cap force clustering?

No.  The inherited machine audits give:

* `Q_raw` coisometry residual `2.220e-16`;
* `K_t = K_sector tensor I_internal` residual `0.000e+00`;
* conditioned cap preservation residual `3.469e-18`;
* existing caps create no internal coherence.

These maps accept and transport the internal state.  They preserve both an
extremal orbit phase and an arbitrary de Finetti mixture, including its
long-range connected correlations.  Therefore cluster decomposition is not
hidden in the current append or cap construction.

## Decision

1. Do **not** claim that exchangeability, append consistency, or caps select
   the uniform state.
2. `U2` remains a physically admissible tail-clustered phase under the current
   gauge-invariant observable algebra.
3. Treat physical cluster decomposition, if adopted, as a cosmological
   state-sector condition.  It removes classical mixtures but selects no
   particular extremal phase.
4. Keep the stronger "unbroken `S3` pure phase" branch separate.  It selects
   `U3`, but it is new state input unless a retained relational label frame
   becomes observable.

No new axiom or response kernel was installed.

Scope: this gate classifies the exchangeable diagonal equality sector.  It
does not reduce the larger coherent state space of the collective
`4 C + 3 M3` algebra; a quantum de Finetti analysis of that sector would be a
separate problem.
