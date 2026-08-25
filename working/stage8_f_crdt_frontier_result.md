# Durable memory and a bounded incidence frontier close the first-order law

## Decision

The first-order closure gate passes exactly.  The selected stage-8 response
`f` and its next durable potential value `L1'` are deterministic functions of

```text
current durable memory: L1

bounded read-core state: a mod-6 histogram of local operation types

local operation type:
  joint archive reader?       Z2
  incoming new-Hasse parity   Z2
  outgoing new-Hasse parity   Z2
  boundary incidence mod 3    Z3.
```

Across all 65,461 distinct marked transitions, the resulting interface has

```text
observed (L1,histogram) symbols      265
conflicting keys                       0
conflicting transitions                0.
```

Thus the signed-Z6 sector needed by the quadratic `H2` response is generated
automatically, but the result is stronger: the same bounded interface predicts
the exact integer `f`, not only its sign and residue.

## How the gate narrowed

The unchanged stage-7 reader-current formula does not survive even after
finite reduction:

```text
intrinsic classes                         15,934
exact-formula mismatches                     429
signed-Z6 mismatches                         429
parity mismatches                            140.
```

Adding `L1/L2` memory and aggregate bounded incidence nearly closes the gap but
still leaves five parity keys and eight signed-Z6/exact-`f` keys ambiguous.
Those conflicts all occur in the zero-potential state on full joint reads.

The missing datum is not another total count.  It is the distribution of local
causal operation types.  A finite histogram records, for every post-archive
event, its reader bit, Hasse-degree parities and boundary sector.  Histogram
multiplicities are taken modulo 6.

The first frontier version also contained old-archive access masks, colored
edge counts and length-two dependency paths.  Exact ablation removes all of
them.  Even the old reader-current formula value is unnecessary.  The local
operation histogram alone predicts exact `f` using 229 observed symbols;
adding `L1` closes the child-state update.

## Exact minimality inside the declared register

All 31 nonempty subsets of the five original per-event fields were tested with
histogram multiplicities modulo 2, 3 and 6.  There were 279 exact models.

To predict exact `f` without memory, all five original fields are necessary:

```text
joint reader, Hasse-in parity, Hasse-out parity,
boundary present?, boundary mod 3
```

With durable `L1` memory, boundary presence is redundant.  Four fields suffice
to predict both `f` and `L1'`.  Most importantly:

```text
mod-2 multiplicities close the update?    no
mod-3 multiplicities close the update?    no
mod-6 multiplicities close the update?   yes.
```

This is not merely a convenient encoding.  The binary and ternary sectors are
jointly necessary on this model class.  It explains why exponent-2 decorations
lost essential information and why the qutrit archive alone was not the entire
answer: the surviving register is their Chinese-remainder product.

## What the event-sourcing synthesis gets right

The useful object is an event-sourced causal algebra, not a stateless growth
rule.  Here the causet is the happened-before history; the histogram is a
finite local operation profile; `L1` is durable consistency metadata; and
exact sewing/coboundary identities say that permitted spacelike update orders
converge.

The stronger CRDT interpretation does not survive its direct gate.  The
histogram remains useful as an input to the state update, but it is not an
independently mergeable state.

## Corrections required before calling it a coherent CRDT

1. A non-idempotent merge is not retry-safe.  Unique event identities or
   exactly-once accounting must be an axiom; ordinary CRDT duplicate tolerance
   does not survive unchanged.
2. Commutation of disjoint-support operators and register-aware Bell causality
   are related but distinct conditions.  Both must be certified.
3. Associativity up to isomorphism alone is strictifiable.  Physical content
   lies in the actual `F/R` coherence class and braiding, not merely in writing
   an associator.
4. A Frobenius counit is linear; the Born probability map is not.  Dagger/state
   data and strong positivity remain separate requirements.
5. A rank-one classical decoherence sector does not by itself produce an
   idempotent semilattice.  The precise classical shadow is a diagonal
   probability theory, not automatically an ordinary state-based CRDT.

So "coherent CRDT" is a useful architectural name provided its charter includes
event uniqueness, causal locality, coherence, a separate readout, and a
positivity certificate.

## The merge gate fails, but the dynamical interface passes

Across 72,881 two-birth diamonds, componentwise histogram deltas disagree
between the two orders 8,674 times.  The needed reclassification correction is
not a function of the operation pair, even after adding `L1`: both versions
leave 13 ambiguous correction keys.  Therefore the histogram is not a CRDT
state or additive merge homomorphism.

The main CST claim survives and strengthens.  When the bounded histogram is
treated as a canonical local input rather than durable state, the complete
quadratic dynamics closes:

```text
(L1,L2, four-field mod-6 histogram) -> (f,g,next L1,next L2)
```

on all 65,461 marked transitions, with 268 observed symbols and no conflicts.
The next gate is therefore a stage-9 frozen-interface extension, not an attempt
to repair the CRDT analogy.  Existing rows and the four-field vocabulary must
be held fixed while new locality, sewing and coboundary equations are solved.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Exact collision and field-ablation tests were used. |
| Observable well-defined | CLEAN | Histograms are intrinsic read-core invariants. |
| Smuggled assumptions | CLEAN | The proposed CRDT merge was tested and rejected. |
| Algorithm artifact | CLEAN | No global stage, birth label or exact class key appears. |
| Effect size | CLEAN | All pass/fail statements are exact. |
| Simplest alternative | CLEAN | Formula, aggregate, old-access and exact-class controls were separated. |
| Falsifiability | CLEAN | Stage-9 row conflicts or sewing failure reject stationarity. |
