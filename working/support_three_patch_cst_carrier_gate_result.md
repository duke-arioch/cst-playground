# Legal three-patch CST carrier gate

## Verdict

**The geometric triangle exists, but it is not yet a triangle of globally
invariant quantum reads.**

The minimal extension is one event: add a third full top `G` above the same
three middle events as `A` and `F`.  This is a legal append to the certified
causet.  Its 10 vertices and 18 Hasse edges have cycle rank 9, and the nine
explicit incidence cycles are independent and closed over `Z3`.

The selected carrier

```text
TRIANGLE(A) x TRIANGLE(F) x TRIANGLE(G) x PAIR(P) x PAIR(Q) x PAIR(R)
```

has dimension 216.  It is closed under all 36 causal
automorphisms (`S3_middle x S3_full-top`).  The new `S3_full-top` factor
commutes exactly with the inherited six-generator `P/Q/R` associator phase
algebra; the middle reflections retain the same orientation behavior already
present in the certified two-top carrier.

| pair region | events | Hasse cycle rank | global-invariant algebra dim | stabilizer-local dim | stabilizer-local algebra |
|---|---:|---:|---:|---:|---|
| A+F | 6 | 4 | 1 | 10 | 2 M_1(C) + 2 M_2(C) |
| A+G | 6 | 4 | 1 | 10 | 2 M_1(C) + 2 M_2(C) |
| F+G | 6 | 4 | 1 | 10 | 2 M_1(C) + 2 M_2(C) |

Thus all three past-closed pair regions exist and are isomorphic, but the
present **global-commutant** rule makes every proper pair algebra scalar.
The reason is exact: a top permutation moves `A+F` to `A+G` or `F+G`; an
operator that is both supported on `A+F` and invariant under that move must
also be supported on their intersection, and transitivity reduces it to the
identity.  Extra associator constraints cannot restore operators already
removed by this symmetry.

The first orbit-closed full-top region is `A+F+G`.  Its globally invariant
algebra has dimension 31 and is
noncommutative.
The third top therefore moves the quantum read from a named pair to a
collective triple under the rules used in the earlier locality census.

## The locality fork

There is a second, mathematically standard reading.  A covariant local net
does not demand that an observable commute with transformations which move
its region; it demands covariance between the three regional algebras and
invariance only under each region's stabilizer.  On that definition every
pair recovers exactly

```text
2 C + 2 M_2(C)
```

with dimension 10, matching the old `A+F` result, and the full-top symmetry
maps the three copies into one another.  This branch really does support the
three pairwise `x` reads used by the abstract fixed-point calculation.

That branch is not free, however.  `A`, `F`, and `G` are labels of
indistinguishable events in the unlabelled causet.  A physical pair read must
therefore acquire a relational anchor—append provenance, an internal
observer record, or another covariant selector.  Merely retaining the names
would convert gauge labels into observables.

## What the “cycle” actually is

The pair-interaction graph on `A,F,G` is `K3`, with graph cycle rank 1.  But
the ordinary nerve of the three pair regions is a **filled 2-simplex**:
their triple intersection contains the common four-event causal base.
Consequently its first Betti number is 0.  The equation

```text
x^2 + (1-x)^2/2 = x
```

is therefore a consistency equation on the pair-interaction graph, not a
homological cycle theorem.  That distinction does not invalidate the
equation, but it prevents topology from being credited for a factorization
assumption.

## Decision

Do **not** apply the `x=1/3 or 1` selector as a CST result yet.  The legal
carrier passes incidence and associator compatibility, but the quantum-patch
premise forks:

```text
global gauge-invariant reads  -> pair triangle disappears; collective AFG survives
relationally anchored net     -> three 2C+2M2 pair algebras; fixed-point gate becomes legal
```

The next decisive test is a relational-anchor gate: determine whether the
already retained bounded newborn/provenance register selects a pair
covariantly without adding boundary-state data.  A pass licenses the
all-root Markov fixed-point test; a fail says the three-top object is
irreducibly collective and `x` was never a gauge-invariant pair coupling.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | One added event is the unique minimal clone of the certified full-top support. |
| Observable well-defined | FLAG/OPEN | Global invariant and stabilizer-covariant regional reads differ once a symmetry moves the region. |
| Smuggled assumptions | CAUGHT | Abstract names `A,F,G` cannot silently serve as physical anchors. |
| Physical vs algorithmic | CLEAN | Incidence ranks, group closure, algebra dimensions, and nerve faces are exact finite invariants. |
| Effect size | CLEAN | Pair algebra dimension changes from 10 to 1 between the two read definitions. |
| Simplest alternative | CLEAN | The collective triple algebra explains the data without imposing a pairwise fixed point. |
| Falsifiability | CLEAN | A derived relational selector must reproduce the three stabilizer-local algebras and their covariance. |

The observable-definition FLAG pauses the fixed-point claim; it does not
reject the legal three-top carrier.

Reproduction:

```text
python working/support_three_patch_cst_carrier_gate.py
```
