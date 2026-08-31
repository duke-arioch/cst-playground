# Dual diagonality from durable records and superselection

## Verdict

**NO: DURABLE MEMORY AND CONSERVATION DO NOT FORCE DUAL DIAGONALITY.
AN ACTUAL READ DOES.**

Conservation is not superselection.  The identity archive channel and every
diagonal charge-commuting unitary preserve a coherent character state with
purity one and order-one off-diagonal matrix elements.  Likewise the coherent
record isometry

```text
V|g> = |g>|g>
```

stores orthogonal immutable labels while preserving global purity and all
logical coherence.  Applying `V^dagger` recovers the input exactly.

Tracing or publishing one copy instead gives the dephasing channel.  This is
the precise sense in which the earlier retained-history decoherence functional
is diagonal: recorded alternatives do not interfere in the record-diagonal
event algebra.  It is not a proof that the global archive density matrix was
born diagonal.

## Superselection control

The qutrit clock and shift obey the Weyl relation and their nine products span
the full `M3` algebra.  Its center is only the scalars.  A genuine record
superselection rule would restrict observables to the three-dimensional
diagonal algebra, excluding the shift/Fourier comparison read.  That is an
additional physical-algebra choice, not a consequence of archive immutability.

## Operational consequence

Two states with the same holonomy-record probabilities `(1/3,1/3,1/3)` give
opposite conjugate predictions:

```text
coherent dual |+><+|  -> provenance probabilities (1,0,0)
mixed/dephased I/3   -> provenance probabilities (1/3,1/3,1/3).
```

Therefore record statistics alone do not justify the dual-diagonal premise of
the Fourier tower.  But a named operational sequence does:

```text
actual holonomy read / trace / dephase
                 then Fourier provenance read
                 -> exact Haar newborn probabilities.
```

The overall architecture remains one global state plus derived complementary
reads.  Haar is conditional for the unmeasured cosmological state and derived
for the post-record operational experiment.

## Gates

| test | status |
|---|---|
| input_retained_record_archive_and_Fourier_tower_certificates_pass | PASS |
| conservation_and_identity_archive_transport_do_not_force_diagonality | PASS |
| coherent_orthogonal_record_copy_preserves_global_purity_and_offdiagonals | PASS |
| tracing_or_actually_reading_the_record_dephases_the_reduced_state | PASS |
| the_coherent_record_contains_an_operator_that_detects_the_phase | PASS |
| the_Weyl_clock_shift_algebra_has_no_nontrivial_superselection_center | PASS |
| restricting_to_record_diagonal_observables_would_be_an_extra_algebra_choice | PASS |
| equal_holonomy_record_probabilities_can_give_delta_or_Haar_provenance_probabilities | PASS |
| an_actual_holonomy_read_followed_by_the_Fourier_read_does_give_Haar | PASS |
| phase_twirling_is_exactly_dephasing_but_is_not_vertex_gauge | PASS |
| prior_retained_history_classicality_does_not_select_a_coherent_eraser | PASS |
| dual_diagonality_is_not_derived_by_durable_memory_or_conservation_alone | PASS |
| Haar_selection_becomes_operationally_derived_only_after_a_named_read_trace_or_superselection_rule | PASS |
