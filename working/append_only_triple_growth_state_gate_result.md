# Growth-state preparation on the three-top Hesse quotient

## Verdict

A local register-aware growth kernel can prepare the coherent closed state
needed by the terminal quotient.

The minimal kernel is:

1. the first two top births append coherent uniform cut records
   (k_0,k_1\in K=\mathbb F_3^2);
2. the current aggregate cut incidence is (B=k_0+k_1); and
3. the closing birth appends (k_2=-B).

The closer reads only the aggregate boundary register.  It does not inspect
which earlier top supplied which part of (B).  Its map from the 81 two-append
records to the 81 closed histories is an isometry, and every output satisfies

\[
k_0+k_1+k_2=0.
\]

All six possible birth orders produce exactly the same normalized state:

\[
|\Psi\rangle
=\frac19
\sum_{k_0+k_1+k_2=0}
|k_0,k_1,k_2\rangle.
\]

No relative phase was tuned.  All nine common translation-character phase
conventions cancel on the closed ledger with zero residual.

However, the state survives only to the extent that intermediate incidence is
used as coherent quantum control rather than copied into a history-complete
classical archive.  Complete public provenance removes the terminal
interference exactly.

## Locality of the closing rule

For every fixed aggregate (B), all nine decompositions

\[
B=k_0+k_1
\]

produce the same closing value (-B).  Therefore the closer is insensitive to
unread decomposition/provenance and depends only on its register-aware cut
read.

The exact audit gives

```text
closing-map isometry                   PASS
aggregate decomposition independence  PASS
final incidence residual              0
birth-order state residual             0
state normalization residual           0
common-character residual              0
```

This certifies locality on this marked closing core.  It is not yet a theorem
that the same kernel satisfies every register-aware Bell comparison on an
arbitrary ambient causet.

## Terminal quantum signal

For the coherent state, the alternating fold succeeds with probability one
and produces the uniform pure state on the nine quotient labels.  That state
lies in the kernel of the selected Hesse outcome, so

\[
p_{\rm Hesse}^{\rm coherent}=0
\]

to numerical residual (8.8\times10^{-18}).

The same diagonal populations, treated classically, give

\[
p_{\rm Hesse}^{\rm diagonal}=\frac1{27}.
\]

Thus the actual interference contribution is

\[
\boxed{I_{\rm Hesse}=-\frac1{27}.}
\]

This is exact destructive interference, not a small statistical correction.
The normalized coherent fiber calibration still pulls the terminal effect
back to the original Hesse effect with residual (8.78\times10^{-17}) and
retains

\[
\arg\mathcal B=\frac\pi3,
\qquad
|\mathcal B|=\frac1{216}.
\]

The uniform vacuum probes one destructive direction of that effect; the
(pi/3) Bargmann invariant characterizes the full family of quotient-label
comparisons.

## What publication does

The same coherent state was dephased according to several possible durable
archives.  Every model was checked in all six birth orders.

| publication model | archive values | purity | diagonal-fiber coherence | fold success | quotient coherence | Hesse interference |
|---|---:|---:|---:|---:|---:|---:|
| none | 1 | 1 | 1 | 1 | 1 | (-1/27) |
| final boundary only | 1 | 1 | 1 | 1 | 1 | (-1/27) |
| stage-1 aggregate | 9 | (1/9) | 0 | (1/9) | 1 | (-1/27) |
| stage-2 aggregate | 9 | (1/9) | 0 | (1/9) | 1 | (-1/27) |
| both intermediate aggregates | 81 | (1/81) | 0 | (1/9) | 0 | 0 |
| complete event broadcast | 81 | (1/81) | 0 | (1/9) | 0 | 0 |

One intermediate snapshot distinguishes every diagonal common-mode translate
inside a fixed quotient fiber.  It therefore kills within-fiber coherence and
reduces the success probability of the coherent fold from (1) to (1/9).

Surprisingly, one snapshot does **not** eliminate all quantum response.  At a
fixed snapshot value, coherent relations between different quotient labels
remain.  Conditional on the fold outcome, the quotient state is still pure
and the Hesse interference remains (-1/27).

Two aggregate snapshots determine

\[
k_0=B_1,
\qquad
k_1=B_2-B_1,
\qquad
k_2=-B_2.
\]

They therefore reconstruct the entire closed history.  The archive becomes a
perfect which-path record, the density matrix becomes the uniform classical
mixture, and all terminal interference vanishes.

## The corrected public/quantum distinction

It is too strong to say that any public incidence read immediately destroys
the Hesse sector.  The exact criterion is informational completeness relative
to the terminal quotient:

```text
incomplete incidence snapshot
    -> some coherence survives in the quotient;

history-complete incidence/event archive
    -> exact classical mixture.
```

This suggests a disciplined refinement of the architecture:

- unresolved cut incidence may act as a quantum control register;
- an actual orthogonal broadcast creates a classical fact;
- partial broadcasts reduce coherent-fold efficiency according to how much
  history they resolve; and
- complete provenance broadcast creates the classical branch described by the
  no-broadcast theorem.

This is compatible with the earlier internal-observer result.  Repeatably
copied facts are orthogonal and classical.  The new point is that CST growth
can coherently manipulate the incidence basis before such copying occurs.

## Relation to durable append-only records

The event-indexed edge records remain orthogonal basis states throughout.  The
coherent kernel does not overwrite or identify them.  It prepares a
superposition of those records, and the derived terminal quotient supplies a
physical comparison map between them.

If copies of their intermediate values have escaped into inaccessible archive
registers, the terminal comparison acting only on the causet log cannot erase
those copies and interference disappears.  This is ordinary which-path
physics, not a special CST failure.

The result therefore avoids two opposite mistakes:

1. orthogonal record states do not automatically imply a classical mixture;
2. a coherent superposition is not operationally available after its complete
   provenance has been broadcast.

## What is—and is not—selected

Selected or derived on this core:

- the aggregate inverse needed for closure;
- the 81-state closed support;
- birth-order independence;
- cancellation of common character gauges;
- the publication/coherence tradeoff; and
- an order-one terminal interference signal.

Still additional:

- the choice that early branching appends use the coherent Haar kernel;
- the Hesse fiducial defining the terminal outcome;
- when and where an incidence register is broadcast;
- scalar occurrence rates for different causal read types; and
- a full arbitrary-causet Bell-causality proof.

Full decoration-translation covariance makes the Haar/character kernel a
natural minimal candidate, but bare CST has not been proved to require it.

## Premortem ledger

| check | status | note |
|---|---|---|
| analytical test first | CLEAN | All 81 density-matrix entries and archive equivalence classes are exact. |
| observable well-defined | CLEAN | Fixed terminal-effect probability is separated from abstract off-diagonal norms. |
| smuggled assumption | CLEAN WITH SCOPE | Coherent control and classical publication are separate declared physical regimes. |
| algorithm artifact | CLEAN | Every history, order, character gauge, and snapshot position is exhausted. |
| effect size | CLEAN | Coherent interference is exactly (-1/27); complete broadcast gives zero. |
| simplest alternative | CLEAN | Which-path information completely explains the loss. |
| falsifiability | CLEAN | A history-complete archive retaining interference would reject the result. |

## Next gate

The next construction should make the quantum/classical transition explicit:

> a delayed-publication CP instrument in which unresolved cut incidence is
> coherently controlled during growth, while closed boundary facts can later be
> broadcast to orthogonal reader registers.

It must pass:

1. CP normalization at every intermediate stage;
2. all birth-order sewing squares;
3. register-aware spectator/Bell locality;
4. no-broadcast consistency before publication; and
5. exact recovery of the classical append log after publication.

That test would tell us whether “quantum until causally closed, classical when
broadcast” is a consistent process law rather than merely a state-preparation
choice.

## Reproduction

```powershell
python working/append_only_triple_growth_state_gate.py
```

The machine-readable certificate is
`working/append_only_triple_growth_state_gate.json`.
