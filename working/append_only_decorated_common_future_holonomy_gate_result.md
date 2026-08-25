# Decorated holonomy on the first common causal future

## Decision

The decorated common-future holonomy gate is exactly flat because the minimal five-event common future has no cycle:

\[
\boxed{
\text{Hasse graph}=4-1-0-3-2,
\qquad
\ker B=0.
}
\]

Every `F3^2` edge decoration is uniquely determined by its full public incidence record.  There are no hidden lifts, no Wilson exponent, and therefore no Hesse/Weyl cycle phase for the two converging arms to read.

This is stronger than a negative numerical scan: the required physical degree of freedom does not exist on this causet.

## Chain-level certificate

- Hasse edges: `((0, 1), (0, 3), (1, 4), (2, 3))`;
- vertices / edges / components: `5 / 4 / 1`;
- graph cycle rank: `0`;
- unsigned-incidence rank: `4`;
- incidence-kernel dimension: `0`;
- edge assignments: `6561`;
- public charge sectors: `6561`; and
- edge lifts per charge sector: `(1,)`.

All `52488` nontrivial character/assignment comparisons have identical products in the two growth orders.  The physical Wilson Gram matrix has eigenvalues `(0.0, 2.0)`, and the `O6` response is exactly `1`.

## Why a naive Weyl calculation would mislead

Writing every newborn edge aggregate into one global qutrit Weyl memory before comparing natural labelings gives relative exponent counts

`0: 2673, 1: 1944, 2: 1944`.

Those nonzero phases are not Wilson holonomy.  They arise when the event-3 write is moved past spacelike event-1/event-4 writes.  The certified Weyl interchanger contributes the inverse projective commutator, after which every loop exponent is zero.  Treating the uncompensated number as physics would confuse the natural-label algorithm with causal order.

A common appended leaf was tested for every decoration; spectator phase violations are `0`.

## First cycle-supporting common future

The common-future census now includes the topology requirement:

| events | appends from each parent | naturally labelled posets | unlabelled common futures | cycle-supporting common futures |
|---:|---:|---:|---:|---:|
| 5 | 2 | 357 | 1 | 0 |
| 6 | 3 | 4824 | 12 | 5 |

The first viable Wilson test therefore occurs at six events.  One exact witness is

- relations: `((0, 2), (0, 3), (0, 4), (0, 5), (1, 4), (1, 5), (2, 3))`;
- Hasse edges: `((0, 2), (0, 4), (0, 5), (1, 4), (1, 5), (2, 3))`;
- cycle rank: `1`;
- chain deletion path: `(4, 5, 1)`; and
- V deletion path: `(3, 2, 4)`.

That is the correct next target: it has both a genuine convergence of nonisomorphic three-event parents and an actual incidence-cycle sector.

## Consequence

The five-event result does not damage the common-future transfer pass. It classifies that pass more sharply: its factor-two coherence is flat DGC/refoliation coherence on a tree.  Decoration cannot make it a quantum-geometric phase because there is no protected cycle to carry one.

The next gate should place a charge-preserving cycle shift on the six-event witness, compare the chain and V completion maps through the same final public incidence sector, and require:

1. a nonzero Wilson character on at least one hidden lift;
2. exact closure and public-charge matching;
3. invariance after all necessary spacelike interchangers;
4. a positive two-parent Gram matrix; and
5. stability under a common neutral append.

## Premortem and checks

The analytical topology test prevented an order-dependent Weyl product from being misreported as holonomy.

| check | result |
|---|---|
| `minimal_common_future_Hasse_graph_is_tree` | PASS |
| `unsigned_incidence_has_zero_kernel` | PASS |
| `every_public_charge_sector_has_unique_edge_lift` | PASS |
| `all_character_products_are_growth_order_independent` | PASS |
| `physical_zero_holonomy_gram_is_strongly_positive` | PASS |
| `O6_Hesse_Wilson_response_is_trivial` | PASS |
| `naive_ordered_Weyl_control_detects_algorithmic_phases` | PASS |
| `certified_spacelike_interchanger_flattens_Weyl_loop` | PASS |
| `common_leaf_spectator_preserves_relative_phase` | PASS |
| `no_cycle_supporting_common_future_at_five_events` | PASS |
| `cycle_supporting_common_future_exists_at_six_events` | PASS |

Overall gate: **PASS**.
