# Full-archive cylinder-extension theorem

## Outcome

Every finite history cylinder in the **full append-only decorated causal-state
graph** has a normalized projective central boundary extension with positive
probability. Since the cylinders are countable, a positive countable mixture
of their supporting measures gives a central measure with strict full support.

This resolves normalization, projectivity and positivity as an existence
problem on the full ontic CST state. It does not select a unique law, prove
Bell causality or spectator independence, give later events access to the
archive, or produce geometry.

The qualification “full” is load-bearing. The previous obstructions imposed
a continuation H depending only on the live ownership/stamp interface. That
is a Markov compression of the causal history, not discrete covariance itself.
Two different causal archives can have the same active interface. CST retains
the former even when a local event cannot read it.

The [certificate](support_full_archive_cylinder_extension_gate.json) passes
11 checks over 293 reachable contexts. The all-cylinder and mixture results
are analytic; the census verifies the construction, not an infinite
extrapolation.

## Log and materialized view

The distinction can be stated in database language without making the
analogy an axiom:

- The complete decorated causal set is the append-only event log.
- The live carrier/owner/stamp interface is a current materialized view.
- Local operations consume the view, while the old causet remains ontically
  present.
- Requiring H to depend only on that view is an additional sufficiency or
  Markov assumption.

The earlier active-state no-go results remain valid and useful: they show the
chosen materialized view is not sufficient for a strictly positive all-depth
occurrence law under their assumptions. The present theorem does not repair
that compressed model. It stops discarding information that native CST
already retains.

This does not imply that a new event queries the entire log. A global boundary
functional can be defined on the ontic history while its induced local
relative probabilities still satisfy—or fail—Bell locality. That is the next
test.

## Lemma 1: live coverage of the archive

For every reachable finite state, the union of the inclusive pasts of its
live owners contains every event in the causal set.

This is true at the source. At a birth, every consumed owner is in the past of
the new event, and its outgoing live carrier or carriers replace the consumed
coverage. Unconsumed live carriers remain. T, S, K and F therefore preserve
the union-coverage property. The stamp and charge updates do not alter this
causal argument.

The script checks the property in all ordered histories through four births:
`1,2,7,34,249` histories by depth, 293 contexts in total.

## Lemma 2: finite common-future completion

Take any two live carriers.

- If their owners are incomparable, F can fuse them immediately.
- If their owners are comparable, transport the carrier at the lower owner.
  Its new owner and the untouched upper owner share a past but are
  incomparable; F is then enabled.
- If they are co-located, transport each once. The two new owners share the
  old owner in their past and are mutually incomparable; F is enabled.

The fusion output's inclusive past contains the union of the two input
coverages. It replaces two carriers by one. Repeating reduces an N-carrier
front to one carrier using exactly N-1 fusions and at most two preparatory
transports per fusion. The completion costs no more than `3(N-1)` births.

By Lemma 1, the last live owner is above every event in the original archive
and every event added during the completion. It is a genuine common-future
cap. Old order relations, charged edges and retained environments are not
erased; the cap is appended to them.

All 293 censused states cap successfully. Their initial fronts range up to
five carriers; completion uses zero through eight births. The all-N proof is
the pairwise reduction, not the finite range.

## Lemma 3: a tail with fixed history multiplicity

Once one live carrier lies above the complete capped past, repeatedly apply
T to it. Every new event is the unique live successor above everything before
it. The resulting terminal state is an ordinal sum

```text
capped finite state + a future chain.
```

All events of the capped state must precede every chain event, and the chain
order is forced. Restriction gives a bijection between full histories of the
capped endpoint and full histories of every chain extension. With transport
weight tau, both total path weight and the weight of any selected subset of
histories acquire the same factor `tau^r`.

As a control, the script builds equal-grade histories with the same active
key but distinct archives: three Kc moves give ten causal relations, whereas
the T,T,Ki return gives nine. Common completion preserves the difference.
Their causal linear-extension counts remain respectively two and four after
zero through four universal tail events. Thus the tail does not create an
ever-growing natural-labeling denominator.

The proof only requires that every fixed full endpoint has finitely many
histories. Retaining additional charged or fusion-environment decorations can
split endpoint classes further but does not create infinitely many histories
at a fixed finite grade.

## Theorem 1: every cylinder extends

Let pi be any finite physical growth history with positive primitive product
weight, ending at full state X. Apply a chosen common-cap completion gamma,
obtaining Y, and append r universal transports to obtain `Y_r`.

Condition the finite central measure at grade `|Y_r|` on endpoint `Y_r`.
Histories ending there have probabilities proportional to their primitive
weight. By Lemma 3,

```text
P_(Y_r)(pi)
 = w(pi) * continuation_weight(pi -> Y) * tau^r
   / [total_weight(Y) * tau^r]
 > 0.
```

The value is independent of r. Finite-level probability simplices are
compact. A diagonal convergent subsequence of these endpoint-conditioned
measures gives compatible marginals at every grade. Cotransition identities
are finite and continuous, so normalization and centrality survive. The
probability of pi remains the same positive constant. Hence pi has an
infinite central boundary extension.

This argument works for arbitrary fixed positive primitive weights, not just
the unit-weight machine fixture. It concerns scalar history probabilities;
coherent amplitudes require a separate boundary-functional construction.

## Theorem 2: a full-support central measure exists

The locally finite growth graph has countably many finite cylinders. Enumerate
them as `pi_1,pi_2,...`. For each, choose a supporting central measure `mu_j`
from Theorem 1. Then

```text
mu = sum_(j>=1) 2^(-j) mu_j
```

is normalized, projective and central. Moreover

```text
mu(pi_j) >= 2^(-j) mu_j(pi_j) > 0.
```

Thus every enabled finite extension has positive conditional probability on
its full-history state. Equivalently, centrality defines strictly positive
space-time continuation values `H_n(X)` on the full state graph.

The enumeration and chosen completions are radically nonunique. The theorem
establishes existence, not a preferred cosmological state or a computable
closed-form dynamics.

## Why this does not contradict the active-state obstruction

The Kc-chain and T,T,Ki control have the same active ownership/stamp key but
different past posets. An active-only H must assign them one continuation
value. A full-state H need not: discrete covariance equates histories leading
to the same **full unlabeled decorated causet**, not histories merely sharing
a live view.

The previous fixed-return amplification repeatedly changed the archive while
returning to one active pattern. It is therefore not a return in the state
space used here. The provenance stamp helped a compact interface distinguish
some such histories, but no finite or scalar live summary must replace the
causet itself for the global existence theorem.

This is the cleanest interpretation of the negative and positive results:

| State supplied to H | Result |
|---|---|
| Grade plus anonymous active ownership | Strict-positive all-depth obstruction |
| Active ownership plus finite tags | Obstruction persists |
| Active ownership plus unbounded fusion stamp | Some boundary phases exist; full support unresolved |
| Full append-only decorated causal history | Strict-full-support central measure exists |

Nothing here says local physics should depend arbitrarily on remote history.
It says that imposing active sufficiency before testing locality was too
strong. Bell causality must decide which full-history dependences cancel from
local relative probabilities.

## What remains

| Requirement | Status |
|---|---|
| Normalized projective central measure | Exists |
| Strict full support on full-state cylinders | Exists |
| Uses a new live/archive register | No; full causal history is native ontology |
| Unique or parameter-free state | No |
| Closed-form forward probabilities | Not supplied by the mixture proof |
| Bell causality / isolated-spectator covariance | Open and now decisive |
| Local accessibility of the complete archive | Neither required nor claimed |
| Coherent quantum boundary functional | Open |
| Geometry/continuum prediction | Open |

The next gate should apply register-aware Bell/spectator comparisons to this
full-state boundary construction. The arbitrary countable mixture will not
automatically pass: conditioning on a global common cap can correlate disjoint
regions. The useful question is whether there exists a factorizing or
causally local full-support boundary family, not whether this noncanonical
mixture happens to be pretty.

Follow-up: [isolated spectator extension](full_archive_isolated_spectator_theorem.md)
proves that full-support component measures admit a central projective
interleaving with unchanged local odds on an explicitly isolated product
graph. Correlated boundary mixtures give counterexamples to automatic
spectator independence. Native cross Ki/F operations are excluded from the
product graph, so connected register-aware Bell locality remains open.

## Premortem

| Check | Status | Note |
|---|---|---|
| Analytic first | CLEAN | Coverage, finite cap, forced tail and countable mixture prove the scoped statements. |
| Observable | CLEAN | Cylinders end at full states; active-view equality is explicitly distinguished. |
| Assumptions | FLAG for adoption | Allowing H to depend on full ontic history relaxes the earlier Markov compression; the mixture is unselected. |
| Algorithm artifact | CLEAN | Enumeration checks cap semantics; the theorem uses append-only order and finite branching. |
| Scale | CLEAN | Pairwise reduction and countable mixture are all-size arguments. |
| Alternative explanation | CLEAN | Native archive retention, not a new provenance register, removes the false return. |
| Falsifier | CLEAN | A reachable state lacking live coverage/cap completion, or a tail with growing endpoint multiplicity, breaks the proof. |

The flag prevents adopting the constructed mixture. It marks the exact model
choice now exposed: active Markov sufficiency versus a boundary functional on
the native full causet.

## Reproduction

Run `python working/support_full_archive_cylinder_extension_gate.py`.
[Script](support_full_archive_cylinder_extension_gate.py),
[certificate](support_full_archive_cylinder_extension_gate.json).
The certificate checks 11 finite controls and upstream retention/entrance
certificates. It does not implement the infinite mixture, Bell locality,
quantum coherence, or geometry.
