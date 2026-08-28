# Cap-conditioned future-geometry gate

## Verdict

**The requested operational dependence fails exactly under the frozen Markov
CSG continuation.**

The endpoint-crossing cap has nonclassical outcome probabilities and genuine
interference between nonisomorphic past geometries.  Nevertheless, after those
histories reconverge to the same completed decorated causet, every ordinary
CSG future transition is independent of the cap outcome.  Thus

\[
 \Pr(g\mid y)=\Pr_{\rm CSG}(g)
\]

for every nonzero-probability cap outcome `y` and every intrinsic future
geometry outcome `g`.

Unread CSG recovery, Bell-independent spectators, and legal operation
factorizations all pass.  The one requirement that would make the boundary
interference dynamically consequential—nontrivial conditioned future
geometry—does not.

## Analytical screening theorem

Let `H_cap` be the four-history endpoint carrier and let the cap state be

\[
 K_\tau=(1-\tau){I_4\over4}
       +\tau{|1\rangle\langle1|\over4},
\]

where `|1>` denotes the all-ones vector.  The sharp cap effects are

\[
 E_{\rm yes}={J_4\over4},
 \qquad E_{\rm no}=I-E_{\rm yes}.
\]

After reconvergence, a standard CSG birth sees only the common completed
decorated state `X` and its chosen precursor ideal `P`.  It cannot see which
cap-history component reached `X`.  The recorded classical continuation is
therefore

\[
 \rho_{\rm cap,future}
 =K_\tau\otimes\operatorname{diag}(p_{\rm CSG}).
\]

Equivalently, every fine future Kraus operator acts on cap memory as

\[
 L_P=\sqrt{p(P\mid X)}\,I_{\rm cap}.
\]

For a cap outcome `y` and future geometry effect `G_g`,

\[
 \begin{aligned}
 \Pr(y,g)
 &=\operatorname{Tr}[(E_y\otimes G_g)ho_{\rm cap,future}]\\
 &=\operatorname{Tr}(E_yK_\tau)\,
   \operatorname{Tr}[G_g\operatorname{diag}(p_{\rm CSG})]\\
 &=\Pr(y)\Pr_{\rm CSG}(g).
 \end{aligned}
\]

This persists through arbitrarily many Markov births because a product of
scalar identity Kraus operators remains a scalar identity.  The finite census
below is an executable certificate of the theorem, not evidence from which it
was guessed.

## Complete next-birth census

The completed nine-event support causet has:

```text
legal precursor ideals                 43
parent automorphism group order        12
intrinsic transition orbits            17
precursor (size,maxima) signatures     12
```

The future observable was evaluated in two independent intrinsic
coarse-grainings:

1. parent-automorphism orbits of precursor ideals; and
2. the CSG signatures `(|P|, number of maximal elements of P)`.

Neither uses natural birth labels as geometry.

Four positive CSG laws were tested: three transitive-percolation families and
one generic positive coupling sequence.  For each, `tau` was tested at
`0,1/4,1/2,3/4,1`.

| diagnostic | worst residual |
|---|---:|
| CSG normalization | `3.33e-16` |
| conditional orbit TV from CSG | `8.61e-17` |
| conditional signature TV from CSG | `1.27e-16` |
| unread fine-CSG recovery | `1.39e-17` |
| cap-first versus future-first | `2.78e-17` |
| fine versus orbit coarse-graining | `2.78e-17` |
| exterior-spectator pullback | `3.47e-18` |

The cap probabilities retain their expected quantum dependence,

\[
 \Pr({\rm yes})={1+3\tau\over4},
 \qquad
 \Pr({\rm no})={3(1-\tau)\over4},
\]

but the conditional future distributions do not depend on either outcome.

## Feedback underdetermination control

It is easy to manufacture an apparent success if the cap outcome is retained
as a classical causal record.  For binary cap outcome and seventeen future
orbits, positive joint distributions with both fixed marginals form a
transportation polytope of dimension

\[
 (2-1)(17-1)=16.
\]

Explicit balanced perturbations were constructed for all four CSG laws at
`tau=1/2`.  They preserve the cap marginal and unread CSG future marginal to
roundoff while producing conditional yes/no total-variation distances between
`0.0580` and `0.0775`.

These are legal **classical causal feedback** channels if the outcome is
published into the past of the future birth.  They are not predictions of
`Q_raw`, `K_tau`, or the cap instrument.  Choosing one would add a new response
law from a sixteen-dimensional family.

Likewise, correlating the future with an unrecorded outcome requires a
non-Markov whole-history decoherence functional.  Positivity and fixed
marginals alone cannot select it; earlier whole-history gates found the
corresponding extension space to be very large.

## Consequence for the programme

The finite architecture has now established all of the following at once:

```text
completed-region quantum geometry       yes
positive and composable cap operations  yes
classical CSG recovery when unread       yes
covariant decorated union carrier        yes
derived effect on later geometry         no
```

This is the precise boundary between the current model and a full quantum
gravity toy model.  Decorated growth escapes the S&S inertness hypotheses and
supports real quantum completed-region observables, but ordinary Markov CSG
screens those observables from future geometry once the histories share the
same decorated state.

Therefore no further rearrangement of `Q_raw`, cap ordering, decorations, or
observer resolution can produce quantum geometric backreaction while the
following premise remains fixed:

> future transition probabilities depend only on the common current decorated
> Markov state.

To cross this boundary one must state which premise changes:

1. publish the outcome and add an explicit classical feedback law; or
2. replace Markov transition factorization by a selected non-Markov quantum
   measure coupling completed past and future cylinders.

The first is consistent but not intrinsically quantum.  The second is the
minimal route toward quantum bulk geometry, but it needs a genuine selection
principle rather than another unconstrained positive-kernel search.

## Recommended regroup

Before implementing more kernels, formulate the smallest candidate global
law for option 2 and demand that it reduce to all the structures already
derived.  The law must select a joint past/future decoherence functional from
its large positive extension space using a principle not already exhausted by
covariance, cylinder consistency, or positivity.  Without that new principle,
additional finite searches will reproduce underdetermination rather than
physics.

