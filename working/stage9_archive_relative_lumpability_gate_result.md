# Archive-relative marked-growth lumpability gate

The candidate type was frozen before testing: post-archive structural type, qualitative newborn shape, and finite K2,2 boundary/readability orbits. No response coefficient, exact read identity, potential, stage, or predictive class was admitted.

| alphabet | colors | one-step support | two-step support | two-step counts |
|---|---:|---:|---:|---:|
| shape | 5 | FAIL (2) | PASS (0) | FAIL (8) |
| shape_support | 25 | FAIL (155) | PASS (0) | PASS (0) |
| shape_support_direct | 49 | FAIL (282) | PASS (0) | PASS (0) |
| shape_support_direct_boundary | 150 | FAIL (328) | PASS (0) | PASS (0) |
| full_bounded | 204 | FAIL (320) | PASS (0) | PASS (0) |

Numbers in parentheses are conflicting candidate types. The two-step audit stops at parent stage 7 so every child has a genuinely computed two-step label; no terminal-horizon label is inserted.

## Decision

{
  "preferred_minimal_candidate": "shape_support",
  "preferred_action_alphabet_size": 25,
  "one_step_is_support_lumpable": false,
  "two_step_is_support_lumpable": true,
  "two_step_is_multiplicity_lumpable": true,
  "top_tested_two_step_types_over_states": "223/243",
  "shape_only_multiplicity_gate_fails": true,
  "direct_attachment_boundary_and_reader_fields_needed": false,
  "provisionally_safe_to_cross_with_predictive_fibers": true,
  "finite_horizon_proof_scope": "closure through parent stage 7"
}

## Minimal conclusion

The preferred type is **post-archive structural type + a two-step support
signature over 25 birth colors**. A birth color is only its qualitative
newborn shape and the orbit of its old-archive precursor. At the highest
tested closure layer this merges 243 states into 223 types (203 singletons
and 20 doublets), yet every doublet has the same colored support row and the
same canonical-transition multiplicities. Shape alone retains support closure
but fails eight multiplicity classes. Thus the archive-support orbit is the
smallest tested datum that repairs the dynamics; direct attachment, boundary
exposure, and reader fields are unnecessary at this horizon.

This is a finite-horizon quotient theorem through parent stage 7, not yet an
all-stage theorem. The stage-8 candidate remains compressed (662 types for
2,315 states), making extension by one more future layer the decisive
persistence test.
