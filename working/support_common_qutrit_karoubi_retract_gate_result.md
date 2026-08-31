# Common-qutrit retract and modular splitting gate

## Verdict

**THE COMMON RETRACT DOES NOT SPLIT NATURALLY OVER F3, BUT IT DOES SPLIT ON THE COMPLEX HILBERT CARRIERS.**

The unique comparison section selected by C13 has the exact finite-field form

```text
L_ij = s_j q_i,
q_i s_i = 1,
e_i = s_i q_i.
```

Every `e_i` is an algebraic rank-one idempotent. The reverse comparison is not
an inverse on the full four-dimensional archive; instead

```text
L_ji L_ij = e_i,
L_ij L_ji = e_j.
```

Algebraically, those are the inverse identities in a Karoubi envelope. Full
automorphism naturality supplies the decisive extra gate:

| filling | |Aut| | equivariant F3 sections | algebraic F3 projector rank | Hilbert projector rank | Hilbert kernel |
|---|---:|---:|---:|---:|---:|
| 433-distinct filling | 4 | 1 | 1 | 3 | 78 |
| 442 filling | 8 | 1 | 1 | 3 | 78 |
| 433-duplicate filling | 12 | 0 | 1 | 3 | 78 |

The first two automorphism groups have orders four and eight, prime to three,
and the selected sections are equivariant. The duplicate filling has group
order twelve. Exhausting all 81 possible `F3^4` section vectors finds **zero**
equivariant splittings there. Its selected algebraic projector does not commute
with the full automorphism group.

This is the modular-representation obstruction expected when the field
characteristic divides the group order: the averaging argument behind Maschke
splitting is unavailable. Therefore there is no natural common Karoubi retract
in the category of the bare `F3` archive representations.

## What remains true

The boundary comparison never said that the full decorated geometries were the
same. Each has three filling-specific `F3` archive directions—and 78 Hilbert
label directions—outside the shared sector. Those directions remain durable
and are not silently erased or identified.

What is common algebraically is a split summand:

```text
V_i  --q_i-->  F3  --s_i-->  V_i,
q_i s_i = 1.
```

For the duplicate filling this splitting depends on a non-equivariant choice,
so it cannot yet be called a physical finite-field retract.

## Hilbert realization

On all 81 cycle labels, `Q_i` maps uniformly onto the three qutrit values and
`S_i=Q_i^dagger` embeds the uniform-fiber states. Then

```text
P_i = Q_i^dagger Q_i,
T_ij = Q_j^dagger Q_i.
```

The `P_i` are rank-three orthogonal projectors. The `T_ij` are partial
isometries satisfying strict triangle composition, the Karoubi sandwich law,
relative inverse identities, and every automorphism covariance law with
maximum residual
`1.388e-17`.

Why does the Hilbert version succeed? The 81 cycle labels are an orthonormal
counting basis over `C`; `Q_i^dagger` uniformly embeds each 27-label fiber.
Finite complex group representations are semisimple, so the modular obstruction
is gone. The common qutrit is consequently a natural retract only after the
existing quantum/Hilbert linearization.

## Law versus state

C13 coherence selected one comparison law from 243 possible lift sections.
The present gate explains its algebraic factorization and also prices the
extra structure needed to make it natural: the complex Hilbert carrier with
its counting inner product. It does not select a measure on the three filling
objects. The two-simplex is still cosmological state data.

## Scope

This is an exact positive Hilbert completion and an exact negative finite-field
naturality theorem on the fixed support. It is not yet a proof that every
larger causal-shadow filling category has such a Hilbert retract, nor that
retract dimensions stabilize in a scaling limit.

## Gates

| test | status |
|---|---|
| input_complete_fixed_support_census_passes | PASS |
| input_coherence_selected_exactly_one_direct_lift_section | PASS |
| incoming_coherent_maps_define_one_section_per_filling | PASS |
| every_section_splits_its_common_F3_functional | PASS |
| every_selected_map_has_the_canonical_rank_one_factorization | PASS |
| selected_factorized_maps_remain_natural_under_every_matched_lift | PASS |
| split_projectors_are_rank_one_idempotents_not_full_identities | PASS |
| prime_to_three_automorphism_groups_admit_natural_F3_splittings | PASS |
| the_characteristic_three_duplicate_filling_has_no_equivariant_F3_section | PASS |
| a_natural_F3_Karoubi_retract_on_all_three_fillings_is_rejected | PASS |
| selected_maps_compose_strictly_on_all_distinct_object_triangles | PASS |
| reverse_comparisons_are_relative_inverses_on_the_split_objects | PASS |
| every_comparison_obeys_the_Karoubi_sandwich_identity | PASS |
| Hilbert_qutrit_splittings_are_rank_three_orthogonal_projectors | PASS |
| Hilbert_cross_maps_are_strict_partial_isometries_between_retracts | PASS |
| full_archive_kernels_remain_outside_the_common_retract | PASS |
| Karoubi_completion_does_not_select_the_positive_filling_state | PASS |
| finite_retract_is_not_promoted_to_an_all_causet_boundary_theorem | PASS |

Reproduction:

```text
python working/support_common_qutrit_karoubi_retract_gate.py
```
