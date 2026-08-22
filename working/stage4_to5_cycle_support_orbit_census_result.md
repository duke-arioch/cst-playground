# Stage-four to stage-five cycle-support orbit census

## Verdict

The actual geometric-support representation is now classified. It does not
give the sharp compensator a nontrivial parameter-free stage-five support
assignment.

The census also finds a useful structural distinction: the two cyclic
four-event causal sets have the same undirected square Hasse graph, but their
different causal orientations make the old cycle character visible to
different causal registers. Same-sign incidence therefore remembers more than
graph topology.

## Premortem

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Only the 16 four-event geometries and their exact ideal orbits are required. |
| Observable well-defined | CLEAN | Chart order, H1 orientation, completion location and precursor support are separate records. |
| Smuggled assumptions | CLEAN | No feedback coefficient, state or port-to-support assignment is introduced. |
| Physical vs artifact | CLEAN | Every support is quotiented by the exact parent automorphism group. |
| Effect size | CLEAN | Results are finite orbit counts and exact `F3` identities. |
| Simplest alternative | CLEAN | The two causal orientations of the same square are the direct control. |
| Falsifiability | CLEAN | A nontrivial fully readable orbit or matching location/H1 representations would reverse the conclusion. |

## Complete census

The decorated growth construction contains all 16 unlabeled four-event causal
sets among its 4,912 decorated states. Exactly two geometries have
`dim H1=1`:

| Parent | Hasse edges | Aut order | Possible cycle completers | Ideal orbits |
|---|---|---:|---|---:|
| two-level `K2,2` | `02,03,12,13` | 4 | `2,3` | 5 |
| `1-2-1` diamond | `01,02,13,23` | 2 | `3` | 5 |

The first has two possible maximal events whose birth could have completed the
cycle. The second has a unique completing top.

## Causal orientation controls incidence readability

For the two-level `K2,2`, the cycle vector is

```text
(1,2,2,1).
```

It is invisible to every precursor vertex-charge read, including the full
four-vertex read. The explicit retained cycle register is indispensable.

For the `1-2-1` diamond, the directed cycle vector is

```text
(1,2,1,2).
```

The three-vertex precursor `I={0,1,2}` already reconstructs it exactly:

```text
h_cycle = q_1 + 2 q_2 = q_1-q_2  (mod 3).
```

It does not need access to the old top. Its child raises `H1` from one to two,
so this is a genuine next-cycle birth with a readable ancestral cycle.

The difference is not an undirected-graph effect: both Hasse graphs are
squares. Reorienting the square causally changes how the directed cycle
functional sits relative to the same-sign incidence row space.

## Completion location is not the orientation doublet

For every automorphism, the census compared:

```text
the multiplier on H1             versus
the permutation parity of possible cycle-completing events.
```

They disagree on 2 of the 4 `K2,2` automorphisms and 1 of the 2 diamond
automorphisms. Thus the location of the event that completed the cycle is not
the conjugate H1-orientation representation already used by the compensator.

Identifying those records would silently alter the carrier. Completion
location may still be retained as a public event-log record, but it must be a
separate factor.

## Support-orbit obstruction

The `K2,2` geometry has one important two-member partial-top orbit:

```text
ideal members       {0,1,2}, {0,1,3}
completion access   (1,0),   (0,1).
```

Each support can read the cycle in exactly one completion-history branch, but
neither can read coherence between the two branches. The full ideal reads both
branches, but it is a singleton support orbit.

In the diamond, the three-vertex precursor and full ideal can read the complete
cycle character, but both are also singleton orbits.

Therefore, across both cyclic parents:

```text
nontrivial support orbit with full A read       none
full-A-readable support orbits                  all singleton
partial history-sensitive support orbit         one
```

The existing compensated observable `A` consequently has no derived
nontrivial support permutation on which sharpness or covariance could select
feedback. A coefficient attached to one of the readable singleton support
types remains additional positive data.

## Where this puts the model

The event-log interpretation has become sharper:

- sometimes vertex registers are already a sufficient statistic for an old
  topological character;
- sometimes the missing incidence-kernel coordinate must remain at its
  completing event;
- causal accessibility depends on both current support and retained history;
- these records cannot all be collapsed into the orientation-cycle `M6`
  carrier.

The next minimal gate is to add the completion-location record explicitly— as
a public causal record, not a new fitted quantum degree of freedom—and test
the controlled local instrument. The question is whether marginalizing that
record again forces every support effect to be scalar, or whether the
history-dependent accessibility creates a lawful non-scalar support effect.

