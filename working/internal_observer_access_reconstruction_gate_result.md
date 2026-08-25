# Internal-observer access reconstruction gate

| public log | alphabet | codes | exact core? | ambiguous codes | ambient aliases | max ambient alias |
|---|---:|---:|---:|---:|---:|---:|
| read_count_only | 1 | 9 | FAIL | 6 | 3 | 132 |
| logical_access_port | 28 | 73 | FAIL | 22 | 14 | 132 |
| logical_access_port_ordered_control | 28 | 96 | FAIL | 26 | 15 | 132 |
| csg_precursor_port | 36 | 77 | FAIL | 24 | 14 | 132 |
| causal_dependency_morphism | 93 | 168 | FAIL | 2 | 21 | 132 |
| causal_dependency_morphism_ordered_control | 93 | 168 | FAIL | 2 | 21 | 132 |
| source_aware_morphism | 141 | 168 | FAIL | 2 | 21 | 132 |
| source_aware_morphism_ordered_control | 141 | 168 | FAIL | 2 | 21 | 132 |
| absolute_component_edge_control | 143 | 170 | PASS | 0 | 21 | 132 |
| transition_identity_control | 282 | 370 | PASS | 0 | 29 | 132 |

## Decision

```json
{
  "logical_port_log_reconstructs_access_core": false,
  "logical_port_log_reconstructs_ambient_causet": false,
  "preferred_log_is_covariant_unordered_histogram": true,
  "smallest_tested_exact_reconstruction_scheme": "absolute_component_edge_control",
  "internal_observer_reconstructs_exactly_its_access_core": false,
  "ordered_source_aware_log_reconstructs_access_core": false,
  "strongest_nonidentity_residual_ambiguous_codes": 2,
  "exact_reconstruction_requires_absolute_component_identity": true,
  "observer_relative_operational_quotient_required": true
}
```

A successful preferred row would mean that the public logical-port log determines the dependency-closed access core but deliberately does not determine unread ambient geometry. Exact transition identities are included only as a reconstruction ceiling.

## Interpretation

The desired exact reconstruction fails. The logical-port histogram has 22 ambiguous codes. Adding causal-dependency and source-aware morphology reduces this to two, but even retaining the full operation order leaves the same two ambiguities. Only the absolute source/target-component label reconstructs every core, which simply places the hidden state in the public record.

Ambient geometry remains strongly hidden as desired (some stage-7 public codes cover up to 131 marked causets), but the observer cannot infer the exact dependency core from its public operation history. The correct next state object is therefore the coarsest quotient of cores indistinguishable under every allowed future interface probe, not a larger historical alphabet.
