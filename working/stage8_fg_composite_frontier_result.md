# The bounded frontier closes the complete first/second-order update

## Decision

The composite gate passes.  Through parent stage 8, the complete normalized
quadratic response and the next durable state factor exactly as

```text
M = (L1,L2)
x = mod-6 histogram of local operation types

T(M,x) = (f,g,M').
```

The local operation type needs exactly four fields within the declared
register family:

```text
joint archive reader?       Z2
incoming new-Hasse parity   Z2
outgoing new-Hasse parity   Z2
boundary incidence mod 3    Z3.
```

On 65,461 distinct marked transitions, this gives 268 observed input symbols,
zero conflicting keys and zero conflicting transitions.  Thus the same
bounded local interface closes both the first-order response `f` and the
second-order compatibility response `g`; it also updates both exact potential
coordinates.

## Minimality and controls

All 31 nonempty subsets of the five original local fields were crossed with
histogram multiplicities modulo 2, 3 and 6 and with three output targets.  The
279 exact collision tests show:

```text
minimum fields for the complete update       4
passing four-field mod-6 models               1
passing four-field mod-2 models               0
passing four-field mod-3 models               0
complete-update conflicts in the minimum      0.
```

The fifth field, boundary presence, is redundant once boundary incidence
modulo 3 and the durable state are supplied.  A five-field mod-6 control also
passes.  The separate binary and ternary reductions fail, so the Z6 structure
is doing real work rather than merely relabelling a smaller alphabet.

## What the merge test changed

The histogram is a bounded local input, but it is not itself an additive CRDT
state.  On 72,881 two-birth diamonds the proposed componentwise histogram
delta has 8,674 order violations.  There are 21,432 diamonds with a nonzero
symmetric reclassification correction and 30 correction values, but the
correction is not determined by the operation pair, even after adding `L1`
(13 ambiguous keys in either case).

This is a useful rejection.  It separates two roles that had been conflated:

```text
durable state       (L1,L2), integrated from the exact coboundary;
local input         x, recomputed canonically from the intrinsic read core.
```

The database analogy that survives is an event payload driving a state
machine, not a mergeable replicated-state summary.  Spacelike consistency
still comes from the exact sewing/coboundary identities, not from histogram
addition.

## Physical reading

The finite-horizon toy dynamics now has a clear architecture.  A birth reads
a bounded causal neighbourhood, reduces it to a finite Z2/Z3 operation
profile, combines that profile with durable consistency memory, and returns
the linear and quadratic operator coefficients plus the new memory.  The
growth history need not be retained as an ever-growing global register.

This is not yet an all-depth law.  The 268 rows are observed through stage 8,
and the exact response used to train the transducer was selected from the
stage-8 sewing solution.  What has been established is factorization and
finite-horizon recursion, not stage-independent persistence or uniqueness.

## Next gate: frozen-interface extension

The next decisive test is a joint stage-9 extension with the interface
vocabulary frozen:

1. retain `(L1,L2)` as the durable state and the same four-field mod-6
   histogram as the only local input;
2. freeze every already observed transducer row;
3. solve the stage-9 locality, sewing and coboundary equations for any new
   rows;
4. reject the construction if one old input acquires a different output, if a
   repeated new input demands two outputs, or if exact diamond consistency
   fails.

New rows are allowed; new fields, global stage labels and exact read-class
identifiers are not.  A pass would be the first genuinely projective evidence
for a stationary CST dynamics.  A failure would localize the missing memory or
show that the present compression is only a finite-horizon coincidence.

## Stage-9 outcome

That gate has now been run and fails.  All 268 old rows recur at stage 9 and
cover 1,005,742 of 1,249,904 outcome occurrences.  Unread locality and the
normalized `L1` update remain exactly soluble after adding 1,249 new rows, but
diamond composition produces 233 contradictions involving old rows only.
They collapse to four distinct impossible constant equations, and sampled
witnesses give the same final causet under newborn exchange.  Consequently no
choice of new rows can repair the four-field stationary table.

The finite-horizon factorization remains valid; the all-depth interpretation
does not.  The next admissible search is restricted to bounded intrinsic
fields that separate those four conflict types from their stage-8 aliases.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Exact collision tests precede interpretation. |
| Observable well-defined | CLEAN | The input histogram is an intrinsic read-core invariant. |
| Smuggled assumptions | FLAGGED | Stationarity beyond stage 8 remains a hypothesis. |
| Algorithm artifact | CLEAN | No global stage, birth label or exact class key is an input. |
| Effect size | CLEAN | Pass/fail is exact: zero versus nonzero collisions. |
| Simplest alternative | CLEAN | Mod-2, mod-3, field ablations and the additive-merge model fail. |
| Falsifiability | CLEAN | A stage-9 row conflict or sewing obstruction rejects the frozen interface. |
