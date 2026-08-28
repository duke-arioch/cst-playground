# Large-depth path positivity gate

## Verdict

**FINITE-DEPTH PASS / NONZERO-LIMIT EVIDENCE.**  The exact matrix-free recursion
extends the positivity tower to `6` adjacent records without storing
the filled effect matrices.  The threshold decreases but remains order one.
All exhaustive outcome-sign controls remain positive inside the all-plus
boundary.  Several finite-size fits favor a nonzero limit, but this is not yet
an infinite-depth proof.

## Exact reduction

For `n` adjacent records, scale away the irrelevant normalization by
`K_n=2^n H_n`.  Appending the final bridge gives

```text
K_n = K_(n-1) + mu s_n {K_(n-1), C_n}/2.
```

This recursion is applied directly to Lanczos vectors as batched site tensors.
No dense or sparse filled `K_n` is formed.

| records | mu | dense minimum | matrix-free minimum | agreement |
|---:|---:|---:|---:|---:|
| 1 | 0.630 | 3.700000e-01 | 3.700000e-01 | 4.44e-16 |
| 3 | 0.710 | 3.295546e-02 | 3.295546e-02 | 5.34e-16 |
| 4 | 0.748 | 1.666420e-03 | 1.666420e-03 | 1.85e-15 |

## Threshold tower

| adjacent records | tops | threshold | numerical bracket width |
|---:|---:|---:|---:|
| 1 | 2 | 1.000000000 | 0.00e+00 |
| 2 | 3 | 0.846088969 | 0.00e+00 |
| 3 | 4 | 0.783270524 | 0.00e+00 |
| 4 | 5 | 0.755781272 | 0.00e+00 |
| 5 | 6 | 0.738488644 | 7.30e-07 |
| 6 | 7 | 0.728678867 | 1.14e-05 |

At the deepest computed path, the safely interior signal retains maximum
whole-geometry TV `0.040180`.

## Large-depth extrapolation

| data selection | fit law | fitted limit | RMSE |
|---|---|---:|---:|
| all | inverse_depth | 0.663906269 | 1.92e-03 |
| all | exponential | 0.727178047 | 2.60e-03 |
| tail | inverse_depth | 0.676923463 | 3.84e-04 |
| tail | exponential | 0.712810747 | 1.81e-04 |
| all | zero_power | 0 (forced) | 1.64e-02 |
| all | zero_shifted_power | 0 (forced) | 4.64e-03 |
| all | zero_exponential | 0 (forced) | 3.95e-02 |

The envelope of these deliberately simple fits is
`[0.663906, 0.727178]`.
Agreement among nonzero fitted limits is encouraging.  It is not a lower-bound
theorem: the current result licenses "nonzero-limit evidence," not
"infinite-path positivity proved."

The best fit forced to decay to zero has RMSE `4.64e-03`;
the best nonzero-limit fit has RMSE `1.81e-04`.  The null model
is therefore worse on the computed tower, but six depths cannot rule out an
eventual crossover.

Outcome signs were exhausted through `5` adjacent records;
larger depths use deterministic all-minus, alternating, and single-flip
controls.  No tested sign sector becomes negative inside the all-plus
boundary.

## Gates

| test | status |
|---|---|
| matrix_free_recursion_matches_dense_controls | PASS |
| Lanczos_controls_are_converged | PASS |
| computed_thresholds_decrease_monotonically | PASS |
| all_exhaustive_sign_controls_are_positive_inside_all_plus_boundary | PASS |
| all_plus_is_the_worst_exhaustively_tested_outcome | PASS |
| deepest_computed_window_remains_order_one | PASS |
| all_conservative_fit_limits_are_nonzero | PASS |
| nonzero_limit_fits_outperform_forced_zero_controls | PASS |
| nonzero_geometry_signal_survives_at_deepest_computed_path | PASS |

## Consequence

The path source is no longer threatened by an obvious rapid collapse of its
positivity window.  The strongest current statement is:

```text
path grouping coherence          proved at all depths
path positivity                  certified through 6 records
nonzero infinite-depth window    supported, not proved
```

The next mathematical target is a rigorous transfer-operator lower bound or
an exact fixed-point calculation.  Only after that—or if it stalls—should we
spend effort on the first branching support graph, where associativity itself
can become nontrivial again.
