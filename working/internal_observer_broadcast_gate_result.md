# Internal-observer broadcast/classicality gate

## Exact theorem

A repeatable pure record copier must preserve overlaps. Copying one record into an additional reader changes the overlap of two record states from `c` to `c^2`; isometry therefore requires `c=c^2`. Distinct stable facts have `c=0` and are orthogonal. This is the classical public branch. Mixed records can be broadcast jointly only when their density operators commute.

## Model audit

- Public flag Gram residual: `0.000e+00`.
- Disjoint-reader copy-order residual: `0`.
- Conditional archive ranks: `{'7': 9}`.
- Noncommuting archive pairs: `36/36`.
- Archive commutator range: `0.040198` to `0.119455`.

## Decision

```json
{
  "public_facts_are_perfectly_distinguishable": true,
  "disjoint_future_reads_commute": true,
  "repeatable_distinct_pure_facts_force_orthogonality": true,
  "public_center_is_stable_under_blocking": true,
  "conditional_M9_archive_states_all_pairwise_noncommuting": true,
  "conditional_M9_archive_is_jointly_broadcastable": false,
  "conditional_internal_observer_classical_quantum_split_pass": true,
  "CST_alone_forces_perfect_public_readability": false
}
```

## Meaning

The model realizes an operational classical/quantum cut: public facts are classical because they can be copied consistently to disjoint future readers, while the hidden archive is quantum because its conditional states are mutually noncommuting and cannot be jointly broadcast. Burial alone is not the mechanism.

This remains a conditional theorem. The remaining foundational question is whether perfect public readability follows from the CST notion of an event/history, or is an additional choice of dynamics.
