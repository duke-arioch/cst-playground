# Retained history changes the complete future causal-order distribution

## Outcome

The unchanged atomic exchange baseline passes the finite discriminator proposed
in the [history-access audit](reunion_history_access_and_feedback.md): two actual
history-prepared states, with the same current structural interface, give
different normalized distributions of future **unlabelled causal orders**.
Every allowed future branch is included. No additional read instrument,
history-dependent coefficient, or favorable continuation is introduced.

This establishes a conditional, finite state-to-causal-structure response. It
does not establish a metric, dimension, curvature, continuum limit, or coherent
superposition of geometries. The effect is small and these observables admit an
exact classical stochastic representation; quantum coherence is not necessary
to explain this particular result.

## Preparation and observable

Use the actual post-reunion states of the existing repeat-word family at
`(k, l) = (0, 0)` and `(2, 0)`. Replay each preparation through the full retained-
state runtime, including the final cross-context Ki reunion. The two past logs
contain 5 and 11 events, respectively. Live carrier names, roles, activity
budgets and the owner-relation interface agree. Their quantum states need not
agree. Ki is a two-output encounter here, not the one-output F operation.

These initial histories are conditioned preparations; this is not a claim about
how frequently the preparations arise in an unconditional cosmological ensemble.
After preparation, however, the calculation includes **all** continuation paths.

For each horizon n, forget the old past, carrier names, operation types, and
charges, and retain only the induced order on the next n appended events.
Classify orders by exact isomorphism (all vertex permutations), not by matching
height, width or another incomplete list of invariants. Sum trajectory weights
over each class. This is a pushforward of the existing instrument-trajectory
measure, not a sum of amplitudes between different geometries.

## Complete enumeration

| New events n | Ordered paths | Unlabelled orders | Difference between preparations |
| --- | ---: | ---: | --- |
| 0 | 1 | 1 | Exactly zero |
| 1 | 3 | 1 | Exactly zero |
| 2 | 10 | 2 | Exactly zero using certified equations |
| 3 | 29 | 4 | Exactly zero using certified equations |
| 4 | 83 | 7 | Strictly nonzero |

At four events the total-variation distance, one half of the sum of absolute
class-probability differences, has certified enclosure

`[5.914549634263788e-6, 5.914550991246182e-6]`.

This is approximately 5.915 parts per million in absolute probability distance,
not a relative percentage change and not an estimated Monte Carlo signal.

### Positive-product witness

One unlabelled order consists of `a < b`, followed by `b < c` and `b < d`, with
`c` and `d` incomparable. Its natural-label past masks are `(0, 1, 3, 3)`.
After summing every path producing that order, the difference is exactly

`P(k=2) - P(k=0) = (561/524800) p57 p81 p118 p148 > 0`.

The p indices refer to the existing scalar law in the source certificate; none
is newly fitted. The numerical enclosure of this probability increase is

`[4.865325947407992e-6, 4.865326094319414e-6]`.

The sign follows from strict positivity and the certified equations, not from
rounded parameter values. More generally, the same expression is positive for
any strictly positive coefficient assignment satisfying the same native
profiles, support and equations used here. This does not select those supplied
profiles or extend the claim to arbitrary decorated growth laws. The magnitude
still depends on the law.

## Appended after is not causally after

A second readout retains only new events whose causal past includes the initial
reunion. Other newly appended events are discarded from the observable, not
from the ensemble. Empty-descendant outcomes are included, so there is no
conditioning on having a causal future.

This stricter observable is also identical through n=3 and differs at n=4. All
83 paths contribute to seven descendant-order classes, with the same certified
total-variation enclosure above. Thus incomparable events being mistaken for
causal descendants do not explain the positive result.

**The stopping boundary is still a fixed number of appends.** This secondary
readout does not convert that cutoff into proper time, a reunion-to-reunion
interval, or a schedule-independent intrinsic observation boundary. Nor are
equal numbers of appends assumed to mean equal physical durations.

## Why the reduced calculation is exact for this question

For every native operation, distinct input basis columns have disjoint full
output-basis supports when fresh records are included. The executable checks
all 261 input columns. Consequently, pulling back a diagonal live observable
through a native instrument gives a diagonal observable. The scalar structural
weights and diagonal charge profiles preserve this property under composition.
No operation used in this continuation reads old archive records.

Induction therefore permits calculation of these trajectory probabilities from
the live-charge diagonal alone. This is a restriction of the observable algebra,
not a physical dephasing operation on the state. Fresh outcomes are summed,
including collisions of their live-charge outputs. Exact rational masses and
native factors are propagated without branchwise rounded normalization; root
coefficients remain symbolic monomials until interval evaluation.

As an independent implementation control, the original full retained-vector
runtime enumerates all 83 depth-four leaves for the k=2 preparation. Its class
polynomials agree exactly with the reduced calculation. Every initial action in
both preparations is also checked against the full runtime.

This control does not make the observed response uniquely quantum: the closed
commuting observable algebra has an exact classical stochastic description.

## Assumption and failure-mode audit

| Possible false positive | Control or retained limitation |
| --- | --- |
| Counting different old log sizes as different futures | Remove old vertices; repeat the complete calculation on the second actual past and obtain identical class polynomials |
| Mistaking carrier labels or event types for order changes | Forget both; use exact poset isomorphism, checked against all unlabelled counts through four vertices: 1, 1, 2, 5, 16 |
| Selecting a favorable future | Enumerate the entire legal menu recursively; no branches or small weights dropped |
| Rounding a tiny difference into existence | Exact rational signed polynomials, certified identities and rational root-box bounds; positive-product witness |
| Incorrect reduced-state shortcut | Native diagonal-closure check, full-state one-step checks and complete full-state depth-four control |
| A signal with no state difference | Identical-input negative control gives exactly identical class polynomials |
| Confusing scheduler order with causal order | Strict reunion-descendant readout passes; append cutoff remains explicitly non-intrinsic |
| Promoting a supplied model to selected physics | Existing roles, native maps, restricted within-unit exchange and law certificate remain assumptions; cross-unit coupling is not added |
| Promoting a finite response to gravity | No inference of dimension, metric, curvature, continuum scaling or coherent geometry |

An exact-cancellation check initially attempted to infer `p120 = 2 p118` from
the logarithmic equation span alone. That is insufficient. The corrected
derivation proves `p121 = p119` in that span and then uses the two certified
normalization rows `2 p118 + p119 = 1` and `p120 + p121 = 1`. These identities,
together with the existing active-pair balances, give the exact cancellations.
The failed attempt changed neither the law nor the acceptance criterion.

Normalization follows from the inherited complete operator rows and exhaustive
branch summation. Enclosures of total mass containing one are supplementary
checks; containing one by itself would not prove normalization.

## Reproduction and provenance

Run from the project root:

```powershell
python working/support_reunion_future_orders.py
```

The default is four future events. The executable refuses a partial result if
its per-depth path cap is exceeded. The recorded run completes all **30 checks**.
Its [JSON certificate](support_reunion_future_orders.json) contains exact signed
polynomials, rational probability intervals, both observable families, and
SHA-256 hashes of the local source dependency closure and inherited certificate.
Those hashes were verified again after the successful run.

Sources: [executable](support_reunion_future_orders.py),
[atomic baseline](atomic_exchange_branching.md),
[reunion family](causal_reunion_event_balance_audit.md), and
[previous history-access result](reunion_history_access_and_feedback.md).

## Programme consequence and next decision

The specific missing link is now demonstrated in the restricted baseline:
past operations prepare local state; the unchanged continuation law reads that
state through its native effects; the probabilities of later unlabelled causal
structures change. No extra history counter is required. This is not evidence
that accumulated event count alone governs the response or acts as a clock.

Additional append depths are not needed to establish existence of this effect.
The next useful step is to define a causally specified observation boundary,
for example an appropriate next common-future encounter, and ask whether the
response survives in its normalized interval-order distribution. That requires
specifying which encounter qualifies and accounting for non-arrival probability
or unresolved tails rather than silently conditioning on reunion. Only after
this boundary is justified should we ask what structural diagnostics it supports.
Metric, dimension, continuum behavior and curvature remain open; this result
does not license importing them as interpretations of a changed fusion weight.
