# Disjoint-record capacity additivity and common-future synergy gate

## Verdict

**PASS WITH A SHARP NONIMPLICATION AND A CONDITIONAL SELECTION THEOREM: BELL-SPECTATOR LOCALITY AND REFOLIATION DO NOT FORCE EITHER CARTESIAN RECORD SUPPORT OR ADDITIVE COMMON-FUTURE GEOMETRY DRIFT. A POSITIVE SYNERGY GAMMA IN [-2/3,1/3] PRESERVES EVERY ONE-REGION RESTRICTION, COMMUTES UNDER BOTH OBSERVER ORDERS, IS SWAP COVARIANT, AND HAS A PURE COMPLETION; GAMMA=0 IS ONLY ONE ALLOWED LAW. IF ONE ADDS THE NEW AXIOMS THAT CAPACITY DEPENDS ONLY ON FINITE ALGEBRA ISOMORPHISM CLASS, IS MONOTONE, NORMALIZED AT C^2, AND ADDITIVE ON FULL TENSOR PRODUCTS, THEN HARTLEY LOG2 DIMENSION IS UNIQUE. THOSE AXIOMS, FULL SUPPORT FACTORIZATION, AND NO COMMON-FUTURE SYNERGY ARE NOT DERIVED BY THE CURRENT PROGRAMME.**

## What locality actually supplies

The two regional record instruments are sharp, complete, commuting, and
spectator fixing. The full `3 x 5` Cartesian carrier has fifteen atoms and all
operator residuals vanish. Yet a five-point correlated joint carrier retains
all three and all five local outcomes with the same commuting spectator-local
reads. Its supported joint algebra has five rather than fifteen atoms.

Therefore local commutation does not by itself imply full Cartesian support.
The Hartley deficit of the correlated carrier is exactly

```text
log2(3)+log2(5)-log2(5)=log2(3).
```

## Common-future synergy counterexample

Let `x,y` indicate whether the two durable regional records are available to
a common-future event, and set

```text
q_xy = 1/2 + (x+y)/12 + gamma*x*y.
```

Positivity is exactly `-2/3<=gamma<=1/3`. Every value in that interval has the
same zero- and one-region restrictions. The two publication operations still
commute, the common-future law is symmetric under exchanging the regions, and
the retained-record geometry map is isometric.

| gamma | q00 | q10 | q01 | q11 | mixed second difference |
|---:|---:|---:|---:|---:|---:|
| -0.666666667 | 0.500000000 | 0.583333333 | 0.583333333 | 0.000000000 | -0.666666667 |
| -0.166666667 | 0.500000000 | 0.583333333 | 0.583333333 | 0.500000000 | -0.166666667 |
| 0.000000000 | 0.500000000 | 0.583333333 | 0.583333333 | 0.666666667 | -0.000000000 |
| 0.166666667 | 0.500000000 | 0.583333333 | 0.583333333 | 0.833333333 | 0.166666667 |
| 0.333333333 | 0.500000000 | 0.583333333 | 0.583333333 | 1.000000000 | 0.333333333 |

The mixed second difference is exactly `gamma`. Thus `gamma=0` is additive,
but locality and refoliation admit a continuum of nonadditive common-future
interactions. Signals meeting in their common future is causal interaction,
not Bell nonlocality.

## What would select Hartley capacity

For a finite commutative algebra `C^n`, suppose a state-independent capacity
`v(n)` satisfies:

```text
v(1)=0, v(2)=1,
v is monotone,
v(mn)=v(m)+v(n) on full tensor products.
```

Then `v(n)=log2(n)` uniquely. If `2^r<=n^s<2^(r+1)`, monotonicity and complete
additivity give

```text
r/s <= v(n) < (r+1)/s;
```

taking `s` arbitrarily large gives the result. The numerical product residual
for Hartley capacity through `64 x 64` is `1.776e-15`.

Minimum binary-generator count fails the smallest registered discriminator:

```text
R(3)+R(5)=2+3=5, but R(15)=4.
```

This selects Hartley capacity only **conditional on** full tensor support and
the extensivity axioms. It does not select additive geometry drift, because
the separate common-future synergy `gamma` remains allowed.

## Classification

D68 is the nonimplication theorem: Bell/spectator locality and refoliation
force neither carrier factorization nor additive common-future response. C68
is the conditional law obtained by adding full-product extensivity and
`gamma=0`; only then is Hartley-capacity drift unique. None of those added
premises is currently derived from CST, conservation, or the observer
instruments.

## Tests

| test | status |
|---|---:|
| three_and_five_outcome_records_are_actual_coarse_grainings_of_D67 | PASS |
| full_disjoint_record_carrier_has_fifteen_atoms | PASS |
| full_product_sharp_instruments_are_complete_commuting_and_spectator_local | PASS |
| correlated_support_keeps_both_local_outcome_sets | PASS |
| correlated_support_local_instruments_still_commute_and_fix_spectators | PASS |
| Bell_local_commutation_does_not_force_Cartesian_support | PASS |
| Hartley_capacity_is_tensor_additive_on_all_tested_abstract_algebras | PASS |
| minimum_binary_generator_count_fails_three_by_five_tensor_additivity | PASS |
| support_factorization_has_the_exact_log2_three_defect | PASS |
| common_future_synergy_has_the_exact_positive_interval | PASS |
| nonzero_synergy_preserves_all_one_region_restrictions | PASS |
| nonzero_synergy_is_detected_only_at_the_common_future | PASS |
| additive_Hartley_drift_is_the_gamma_zero_special_case | PASS |
| all_synergy_witnesses_are_swap_covariant_and_have_pure_completions | PASS |
| disjoint_observer_orders_reach_the_same_common_future_geometry | PASS |
| existing_Bell_and_refoliation_contracts_do_not_select_gamma_zero | PASS |
| conditional_monotone_tensor_additivity_theorem_selects_log2_dimension | PASS |

## Reproduction

```text
python working/support_disjoint_record_capacity_additivity_gate.py
```
