# Port refinement and gluing gate

## Verdict

**STRICT LOCAL REFINEMENT NO-GO / CAUSALLY DELAYED BLOCK-GLUING PASS.**

The nonzero four-port feedback law is not a fixed point of anonymous local
port refinement. It can survive refinement only if a persistent coarse
lineage record is aggregated and made available after a causal common-future
merge. Immediate block-wide broadcast reproduces the coarse probabilities but
fails disjoint-growth covariance.

## Anonymous microports

Split every coarse port into `m` anonymous microports and allow one birth for
each inter-block microedge. A point-supported record has three stabilizer
orbits: its own edge, the `6m-2` fine edges sharing one endpoint, and all fully
disjoint edges. Token locality sets the disjoint response to zero. Constant
total weight then uniquely fixes, up to scale,

```text
h(same fine edge) = 6m-2,
h(shared endpoint) = -1,
h(disjoint)        = 0.
```

Coarse aggregation gives `(4m,0,-m,-m,-m,-m)`, hence

```text
gamma_coarse = gamma_fine/m,
|gamma_coarse| <= 1/[m(6m-2)].
```

| microports/coarse port `m` | fine positivity bound | induced coarse bound |
|---:|---:|---:|
| 1 | 1/4 | 1/4 |
| 2 | 1/10 | 1/20 |
| 3 | 1/16 | 1/48 |
| 4 | 1/22 | 1/88 |
| 5 | 1/28 | 1/140 |
| 6 | 1/34 | 1/204 |
| 7 | 1/40 | 1/280 |
| 8 | 1/46 | 1/368 |

The bound tends to zero as refinement grows. Preserving one nonzero coarse
coupling would require `gamma_fine=m gamma_coarse`, which eventually violates
fine positivity. This is an exact locality/dilution theorem, not numerical RG
evidence.

## Lineage broadcast

If every descendant microport retains its coarse block identity and can read a
block-edge record, each of the `m^2` microedges in a coarse pair receives the
same response. Fine aggregation then reproduces the original coarse kernel
exactly for every tested `m=1,...,8`, with unchanged bound
`|gamma|<=1/4`. Within-block microport permutations and coarse `S4` covariance
are exact.

But immediate dynamic broadcast is not causal. At `m=2`, a record on fine edge
`((0,0),(1,0))` changes the probability of the completely token-disjoint
sibling `((0,1),(1,1))` by

```text
outcome-conditioned spectator signal = 0.083333333,
record-resolved DGC path residual      = 0.003472222.
```

Even a commutative parity CRDT gives the same final head in both orders but
cannot repair the already unequal path weights. Thus this is not an overwrite
artifact.

## Causal repair and its price

If disjoint fine events retain their local records and install the aggregate
block head only at a later common future, both fine orders close exactly. The
merged parity record and subsequent coarse feedback are then well defined.
However, before that cap the coarse theory has already updated its head while
the fine theory has not. Refinement covariance holds only for a whole blocked
region ending at the merge, not at every intermediate append boundary.

This leaves a sharp architectural choice:

```text
anonymous event-local refinement      nonzero gamma runs to zero;
immediate lineage-wide broadcast      exact coarse law, but violates DGC;
causal common-future aggregation       nonzero blocked law, but adds a
                                       distinguished regional cap/edge mode.
```

The CRDT analogy is now structural rather than decorative: concurrent records
can merge commutatively, but consistency becomes visible to the whole block
only after causal communication. That is precisely the causal-growth version
of the availability/consistency tradeoff.

## Consequence for the programme

The finite backreacting model remains valid, but it is not yet a scale-free
fundamental law. A nonzero continuum effect requires either a collective
lineage/edge-mode sector with causal merge events, a growing regional memory,
or a different refinement architecture. Strict anonymous CST plus bounded
event-local memory sends this particular coupling to zero.

No value of `gamma` is selected. Rather, the gate decides what extra structure
would be needed for any nonzero value to survive scale.

## Gates

| test | status |
|---|---|
| anonymous_point_record_stabilizer_orbit_counts_match_the_formula | PASS |
| strict_locality_and_constant_total_leave_one_anonymous_response_direction | PASS |
| anonymous_response_is_jointly_coarse_S4_covariant | PASS |
| anonymous_response_coarse_aggregates_to_m_times_the_K4_direction | PASS |
| anonymous_fine_kernels_are_exactly_normalized_and_positive_at_the_bound | PASS |
| anonymous_refinement_intertwines_exactly_only_with_gamma_coarse_equal_gamma_fine_over_m | PASS |
| keeping_the_same_gamma_across_nontrivial_anonymous_refinement_fails | PASS |
| arbitrary_anonymous_refinement_forces_the_only_scale_independent_positive_coupling_to_zero | PASS |
| lineage_broadcast_kernels_are_exactly_normalized_and_positive_at_one_quarter | PASS |
| lineage_broadcast_exactly_intertwines_fine_and_coarse_pair_laws | PASS |
| lineage_broadcast_is_covariant_under_within_block_microport_permutations | PASS |
| immediate_lineage_broadcast_is_correctly_rejected_by_disjoint_spectator_locality | PASS |
| commutative_parity_merge_does_not_repair_immediate_broadcast_DGC | PASS |
| delaying_the_block_update_to_a_common_future_restores_disjoint_DGC | PASS |
| causal_delayed_merge_fails_intermediate_boundary_refinement_covariance | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | Orbit counting and exact rational kernels replace simulation. |
| Observable well-defined | CLEAN | The tests compare coarse pair probabilities and record-resolved disjoint cylinders. |
| Smuggled assumption | FLAG PRICED | Broadcast requires persistent block lineage; delayed repair requires a common-future aggregation cap. |
| Physical vs algorithmic | CLEAN | The obstruction is invariant counting plus a two-event spacelike square. |
| Effect size | CLEAN | Anonymous coarse response has an exact `1/[m(6m-2)]` bound; broadcast DGC failure is explicit. |
| Simplest alternative | CLEAN | Fine-record dilution, not mysterious continuum dynamics, explains the flow to zero. |
| Falsifiability | CLEAN | A strictly local refinement intertwiner with nonzero scale-independent response and zero sibling signal would overturn the no-go. |

Reproduction:

```text
python working/support_port_refinement_gluing_gate.py
```
