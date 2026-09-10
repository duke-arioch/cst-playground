# Occasional observer-event theorem

## Verdict

New events need not be observers. A new event becomes observer-like only when
it couples to a causally available observable, creates a distinguishable
record, and lets that record persist into the causal future.

For the fifteen D60 support contexts, the minimal occasional-observer
instrument is

```text
K_no = sqrt(1-p) I,
K_T  = sqrt(p) P_T.                                             (1)
```

Here `p` is the observation/publication hazard at an eligible event. Ignoring
the event record gives

```text
Phi_p(rho) = (1-p) rho + p Delta_support(rho).                  (2)
```

Equation (2) is CPTP. Its Stinespring completion coherently records either
`no read` or the observed support `T`, so pure inputs remain globally pure.
Conditional states are pure as well. The carrier appears mixed only to a
subsystem that does not access the event record.

After eligible events with hazards `p_k`, every inter-support block obeys

```text
P_T rho_N P_S = product_k(1-p_k) P_T rho_0 P_S,  T != S.       (3)
```

For constant `p`, the probability of at least one publication and the lost
coherence are both `1-(1-p)^N`. For an equal superposition over fifteen
supports, the reduced purity is

```text
purity_N = [1 + 14(1-p)^(2N)] / 15.                            (4)
```

This gives a controlled continuum between global coherence (`p=0`) and
support superselection (`p=1` after one eligible event).

## Event roles

- A nonobserver append performs no read and preserves coherence.
- A private premeasurement entangles support with local memory: globally
  pure, locally decohered.
- A public observer durably copies the record into its causal future.
- A fully erased observer can restore coherence only if every record copy is
  coherently uncomputed.
- Fundamentally discarding a record produces objective mixedness and is an
  additional nonunitary law.

## What changes geometry

If a geometry/growth effect `G` is support diagonal, then

```text
[G,P_T]=0 for every T  implies
Tr[G Phi_p(rho)] = Tr[G rho].                                  (5)
```

Thus observation or decoherence alone does not change any record-blind
classical topology distribution. The exact gate verifies (5) on a generic
diagonal control to residual `1.110e-16`.

There are only two immediate ways for observer frequency to influence later
geometry:

1. A future coherent comparison contains inter-support terms; (3) attenuates
   its interference contribution.
2. The append kernel explicitly conditions on a published support record.

The first is ordinary measurement backreaction on future interference. The
second is a new record-to-geometry feedback law. Neither specifies which
topology or geometry should be favored.

## Admissible hazard laws

At bare `K_(2,6)`, `S6` covariance forces one constant `p` across the fifteen
equivalent supports. A variable hazard may depend on an isomorphism-invariant
causal past and already available records, but must still pass Bell-spectator
and cylinder/refoliation consistency. A classical rule depending on an unread
quantum support label is invalid; it must be realized by a linear instrument.

A fresh-closure hazard is an ongoing-publication law. A correlation supplied
only by the initial state cannot publish a genuinely fresh independent
support without a read channel. This preserves the earlier law/state
distinction.

## Status

`D63 derived_contract`: equations (1)--(5), the global/reduced purity ledger,
and record-blind geometry nonresponse.

`C63 conditional_extension`: a Bernoulli observation hazard `p` on eligible
events gives controlled partial classicalization.

Neither `p`, event eligibility, nor a record-to-geometry feedback kernel is
selected. No continuum, metric, dimension, or topology prediction follows
yet.

Certificate: `support_occasional_observer_event_gate.py` and its JSON/result.
