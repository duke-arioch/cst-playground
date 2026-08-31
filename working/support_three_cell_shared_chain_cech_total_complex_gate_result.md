# Three-cell shared-chain Čech total-complex gate

## Verdict

**THE THREE-CELL CECH--CELLULAR TOTAL COMPLEX CLOSES EXACTLY: TRIPLE C0 ENFORCES COHERENCE AMONG PAIRWISE SEAMS, TRIPLE C1 ENFORCES COHERENCE AMONG SHARED-EDGE RELATIONS, AND THE FULL COMPLEX RECONSTRUCTS GLOBAL GRAPH HOMOLOGY.**

For three graph cells, pairwise mapping cones do not form the complete descent
object.  The full total complex is

```text
T3 = C1(I_012),
T2 = C1(I_01)+C1(I_02)+C1(I_12)+C0(I_012),
T1 = C1(U_0)+C1(U_1)+C1(U_2)
     +C0(I_01)+C0(I_02)+C0(I_12),
T0 = C0(U_0)+C0(U_1)+C0(U_2).
```

With cellular degree `q`, the differential is

```text
d = partial_cellular + (-1)^q partial_Cech.
```

The gate constructs every matrix explicitly and verifies both `d1 d2=0` and
`d2 d3=0`.

## What the triple column does

The `C0(I_012)` term relates the three pairwise overlap-allocation ledgers.
Omitting it leaves excess `H1` in configurations with triple-shared vertices.

The `C1(I_012)` term relates the three pairwise shared-edge identifications.
Omitting its degree-three differential leaves spurious `H2` whenever a
triple-shared edge is present.

Thus pairwise consistency is not higher consistency.  Both triple terms are
forced by the same chain data already present in the overlaps; neither is a
new physical register.

## Named controls

| case | shared V | shared E | triple V | triple E | global beta values | pair-only H1 excess | no-triple-C1 H2 | full total homology |
|---|---:|---:|---:|---:|---|---:|---:|---|
| one_triple_vertex | 1 | 0 | 1 | 0 | [0, 1, 2, 3] | 1 | 0 | [(1, 0, 0, 0), (1, 1, 0, 0), (1, 2, 0, 0), (1, 3, 0, 0)] |
| one_triple_shared_edge | 2 | 1 | 2 | 1 | [0, 1, 2, 3] | 1 | 1 | [(1, 0, 0, 0), (1, 1, 0, 0), (1, 2, 0, 0), (1, 3, 0, 0)] |
| triple_path | 3 | 2 | 3 | 2 | [0, 1, 2, 3] | 1 | 2 | [(1, 0, 0, 0), (1, 1, 0, 0), (1, 2, 0, 0), (1, 3, 0, 0)] |
| triple_cycle | 3 | 3 | 3 | 3 | [1, 2, 3, 4] | 1 | 3 | [(1, 1, 0, 0), (1, 2, 0, 0), (1, 3, 0, 0), (1, 4, 0, 0)] |
| pair_edges_on_triple_vertices | 3 | 3 | 3 | 0 | [1, 2, 3, 4] | 3 | 0 | [(1, 1, 0, 0), (1, 2, 0, 0), (1, 3, 0, 0), (1, 4, 0, 0)] |
| empty_triple_pairwise_edge_triangle | 6 | 3 | 0 | 0 | [1, 2, 3, 4] | 0 | 0 | [(1, 1, 0, 0), (1, 2, 0, 0), (1, 3, 0, 0), (1, 4, 0, 0)] |
| mixed_triple_and_pair_edges | 3 | 3 | 3 | 1 | [1, 2, 3, 4] | 2 | 1 | [(1, 1, 0, 0), (1, 2, 0, 0), (1, 3, 0, 0), (1, 4, 0, 0)] |

## Exhaustive certificate

All connected membership-labelled overlap cores through three shared vertices
were generated.  Every possible edge was absent or assigned to any admissible
pair/triple membership, and each of the three cells was independently given a
private cycle.

```text
overlap configurations:          515
private-cycle branches:          4120
pairwise-only H1 mismatches:      467
triple-C1-needed H2 controls:     98
configurations with triple edges: 98
total exact failures:             0
```

For every branch the total homology is

```text
H0(T)=F3,
H1(T)=H1(global union),
H2(T)=0,
H3(T)=0.
```

## General theorem

For any finite graph cover by subgraphs, let

```text
C_pq = direct_sum C_q(U_i0 intersection ... intersection U_ip).
```

Every individual graph vertex or edge belongs to some subset of cover cells.
Its horizontal augmented Čech row is the simplicial chain complex of the
simplex on that membership set, hence exact.  Therefore the augmentation from
the total complex to the union chain complex is a quasi-isomorphism.

The three-cell gate is the first finite test where both higher-overlap chain
groups are operationally necessary.  The analytic simplex-row argument
extends the kinematic result to every finite graph-subcomplex cover.

## Scope

This closes finite **graph-chain kinematic descent**.  It does not select the
Hilbert metric, amplitudes, quantum comparison cocycles, publication law,
growth dynamics, all-causet state, metric geometry, or continuum limit.

## Tests

| test | status |
|---|---:|
| prior_two_cell_mapping_cone_certificate_passes | PASS |
| exhaustive_membership_labelled_overlap_configurations_are_nonempty | PASS |
| every_configuration_has_all_eight_private_cycle_branches | PASS |
| all_cells_and_unions_are_connected | PASS |
| total_differential_squares_to_zero_in_degrees_two_and_three | PASS |
| total_H0_is_one_everywhere | PASS |
| total_H1_equals_global_graph_H1_everywhere | PASS |
| spurious_total_H2_is_absent_everywhere | PASS |
| spurious_total_H3_is_absent_everywhere | PASS |
| triple_C0_column_is_needed_beyond_pairwise_cones | PASS |
| triple_C1_column_is_needed_to_remove_spurious_H2 | PASS |
| census_contains_triple_vertex_and_triple_edge_controls | PASS |
| one_triple_vertex_has_full_homology_and_pairwise_only_excess | PASS |
| one_triple_edge_requires_both_higher_columns | PASS |
| empty_triple_pairwise_edge_triangle_needs_no_triple_column | PASS |
| private_cycles_change_global_H1_but_never_total_complex_correctness | PASS |
| full_three_cell_result_is_not_called_selected_quantum_dynamics | PASS |

Reproduction:

```text
python working/support_three_cell_shared_chain_cech_total_complex_gate.py
```
