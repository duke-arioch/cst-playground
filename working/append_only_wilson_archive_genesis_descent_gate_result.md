# Wilson activation-archive genesis/descent gate

## Verdict: **first-read and single-pair genesis fail; the eligible-archive family survives**

The durable archive required by the local diamond census cannot be generated
by the rule "activate when the Wilson cycle first becomes readable."  The
six-event parent has `32` natural growth
orders, and first readability produces
`3` different archives:

| first-read archive | linear extensions |
|---|---:|
| `(0, 1, 4, 5)` | 4 |
| `(0, 1, 2, 4, 5)` | 10 |
| `(0, 1, 2, 3, 4, 5)` | 18 |

The desired full archive appears on only
`18` of the
`32` extensions.  More decisively,
`14` of the
`57` adjacent DGC/refoliation swaps
change the archive.  Thus first-read activation promotes the arbitrary order
of spacelike births into physical state.

## Spectator descent

The first-read rule is not random: deleting a peer spectator from its archive
reproduces the first-read archive of the restricted order on all
`1554` tested extensions, with
`0` failures.  But this only
shows history functoriality.  It does not cure natural-order dependence:
`17` of the
`17` peer parents retain multiple first-read
archives, and
`836` adjacent swaps change
them.

This distinction matters.  A database log may record a serialization order;
CST cannot treat the serialization of spacelike births as physical merely
because it is consistently logged.

## Covariant alternatives

The minimal archive is the cycle-supported ideal
`(0, 1, 4, 5)`.  It is order-independent, but then the two proposed
precursors are identical: the binary block has cardinality
`1` and no geometry response
remains.

The root instead has an intrinsic family of
`3` order ideals containing the Wilson
support:

| eligible archive | nonisomorphic to core-cap child? |
|---|---:|
| `(0, 1, 4, 5)` | no |
| `(0, 1, 2, 4, 5)` | yes |
| `(0, 1, 2, 3, 4, 5)` | yes |

The complete family is independent of natural order, covariant under all root
automorphisms, and its old-archive slice descends through every peer append
with `0` failures.  This
is the surviving construction: retain the **set of eligible causal archives**,
not one mutable "latest" snapshot.

There is one unique smallest nontrivial archive at the root, but recomputing
that structural selector after peer growth changes or becomes ambiguous on
`7` of the
`17` parents.  Thus replacing "latest" by
"smallest nontrivial" does not supply a spectator-stable single archive.

That five-event archive is fixed by the cycle-preserving automorphisms in this
local neighborhood, but genesis still fails dynamically.  Before the archive
is legal the core move is undeformed; after a peer event completes the archive,
the pairwise rule changes the core multiplier while leaving an old comparison
move unchanged.  There are
`72` failed family/Wilson Bell
tests, with maximum multiplier residual
`2.270000e+00`, even though
normalization remains good to
`2.842e-14`.
Thus a spectator cannot simply switch on an independently normalized binary
response.

It is not yet a dynamics.  The two nontrivial archive blocks overlap at the
core.  Applying their pairwise constant-total responses in opposite orders
differs by as much as
`6.406848e+00` in raw weight, or
`3.352563e-02` after
normalization; all
`36` tested family/Wilson instances
fail.  A joint multiway response is required.

## Two further no-go controls

Cycle support alone does not select the old full archive after every peer
append: `2` preserving
automorphisms move it.  The full archive is therefore additional state unless
the entire eligible family is retained.

A local seal/commit event also does not repair the old binary branch.  If the
seal lies above the full archive, downward closure forces every later precursor
that reads the seal to contain the full archive.  There are
`1` seal-reading ideals and zero closure
violations; `core + seal` is not a legal ideal.  The seal cannot both remember
the full context and later authorize a core-only branch.

## Premortem ledger

| Check | Status | Result |
|---|---|---|
| Analytical test first | CLEAN | Prefix archives, adjacent swaps, ideals, and seal closure are finite exact objects. |
| Observable well-defined | CLEAN | Archive sets are compared on the same final causet and decorated support. |
| Smuggled assumption | FLAG RESOLVED | First-read natural time is explicitly rejected. |
| Physical vs artifact | CLEAN | Adjacent spacelike swaps directly expose serialization artifacts. |
| Effect size | CLEAN | Failures are exact set/closure differences, not statistical deviations. |
| Simplest alternative | CLEAN | Natural-order dependence explains the single-archive ambiguity. |
| Falsifiability | CLEAN | A unique archive across all extensions would have falsified the negative verdict. |

## Consequence

The previous durable-archive pass remains mathematically correct, but its
single marked archive is not derived from the Wilson cycle.  The smallest
covariant replacement found here is a monotone family of eligible causal
archives.  This is CRDT-like in a precise limited sense: information is added
by set union and old archives survive peer extension, so no "latest write"
must be agreed across spacelike orders.

The cost is potentially unbounded archive growth and overlapping response
blocks.  The next gate should therefore seek a **bounded sufficient statistic
and joint constant-total kernel** on this archive family.  Nested caps should
wait until that state object exists; otherwise they would reuse a hand-marked
archive that this gate has rejected.
