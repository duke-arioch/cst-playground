# Archive-relative typed predictive-fiber cross

| Mode | Stage | Base types | Baseline classes | Obstructed classes | Added by obstruction |
|---|---:|---:|---:|---:|---:|
| structural_only | 4 | 1 | 1 | 1 | 0 |
| structural_only | 5 | 5 | 5 | 5 | 0 |
| structural_only | 6 | 32 | 32 | 32 | 0 |
| structural_only | 7 | 223 | 223 | 233 | 10 |
| structural_only | 8 | 662 | 662 | 707 | 45 |
| bounded_response | 4 | 1 | 1 | 1 | 0 |
| bounded_response | 5 | 5 | 5 | 5 | 0 |
| bounded_response | 6 | 32 | 32 | 32 | 0 |
| bounded_response | 7 | 223 | 243 | 243 | 0 |
| bounded_response | 8 | 662 | 662 | 707 | 45 |
| exact_read_control | 4 | 1 | 1 | 1 | 0 |
| exact_read_control | 5 | 5 | 5 | 5 | 0 |
| exact_read_control | 6 | 32 | 32 | 32 | 0 |
| exact_read_control | 7 | 223 | 243 | 243 | 0 |
| exact_read_control | 8 | 662 | 662 | 707 | 45 |

## Terminal distribution

```json
{
  "marked_parent_count": 60,
  "base_types_containing_marks": 55,
  "mixed_marked_unmarked_base_types": 45,
  "pure_marked_base_types": 10,
  "maximum_marks_in_one_base_type": 2
}
```

## Interpretation

The purely structural cross is real and small. At stage 7 the obstruction
splits ten of the 223 base types into binary fibers, giving 233 classes; at
stage 8 it splits 45 of 662 base types, giving 707 classes. No fiber has more
than two classes. Of the 60 marked stage-8 parents, 55 base types contain a
mark, 45 of those types also contain unmarked states, and no base type contains
more than two marked states.

The response-conditioned bridge fails the compression gate. At stage 7 the
bounded response action and `(f,g)` output split all twenty doublets already
present in the structural base, producing 243 classes for 243 states before
the obstruction is applied. The exact-read control gives the identical count.
Thus the bounded response cross has become a causet identifier on the highest
nonterminal layer; the obstruction cannot define an additional response fiber
there because the baseline has no degeneracy left to split.

This does not refute the structural quotient or establish all-depth
saturation. Stages 5 and 6 are already singleton in the structural base, and
testing whether the effect persists at stage 8 would require a genuine
stage-10 future layer. It does reject the present finite-horizon cross as a
license for a conditioned Hankel/CP-rank interpretation.

## Decision

```json
{
  "structural_base_reproduced": true,
  "obstruction_adds_structural_fibers": true,
  "bounded_response_cross_remains_compressed_before_terminal": false,
  "exact_read_control_saturates_more_than_bounded": false,
  "all_refinements_exact": true,
  "finite_typed_predictive_bridge_exists": false,
  "conditioned_rank_test_licensed": false
}
```
