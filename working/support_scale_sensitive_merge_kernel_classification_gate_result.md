# Scale-sensitive merge-kernel classification gate

## Verdict

**NORMALIZED DGC / ANTI-GEL LOCAL-KERNEL TENSION.**

The inverse-power idea exposes a stricter gate than the previous Bell-ratio
audit.  If `e` and `f` are disjoint consuming merges, normalized sequential
growth requires

```text
p(e|S) p(f|S_e) = p(f|S) p(e|S_f).
```

Their local rates are unchanged by the other move.  Therefore the square fails
exactly when the total outgoing normalization after `e` differs from that after
`f`.

## Stage-normalized local size kernels

An exact rational linear classification used arbitrary symmetric values
`w(n,m)` through total mass 12 and spectator width
6.  Its 30 local
rate variables have constraint rank 28 and
nullity 2.  The two surviving basis functions are

```text
w(n,m)=1,      w(n,m)=n+m,
```

giving the all-width class `w(n,m)=a(n+m)+b`.  Exhausting
3072 affine disjoint squares gives zero residual.  Strict
positivity on unbounded sizes excludes negative `a`; the surviving rates are
constant or increase with macroscopic size.

The all-width continuation is analytic.  Comparing a `K`-block stage with the
same partition plus spectator `z` makes `sum_i w(n_i,z)` depend only on
`sum_i n_i`.  Therefore `w(n,z)` is affine in `n` for each fixed `z`.
Symmetry gives the separately affine form `c n m + a(n+m)+b`; fixed-total
partition independence then forces `c=0`.

On the five-block witness with sizes `(1, 2, 3, 5, 7)`:

| kernel | W after e | W after f | absolute cylinder residual | relative residual |
|---|---:|---:|---:|---:|
| constant | 6 | 6 | 0 | 0.000000 |
| pair_sum | 54 | 54 | 0 | 0.000000 |
| inverse_product_theta_1 | 116/315 | 103/112 | 136171/4157904 | 0.599569 |
| inverse_product_theta_2 | 2638/99225 | 3705/12544 | 16392340097/203412117480 | 0.909988 |
| inverse_sum_theta_1 | 7/10 | 61/72 | 795/125843 | 0.173770 |
| inverse_sum_theta_2 | 619/7200 | 21497/129600 | 11742570000/389118557453 | 0.481695 |

Thus both inverse-product and inverse-sum controls fail normalized DGC even
though their unnormalized rates are local, symmetric, scale-free, and preserve
spectator ratios.

## Correction to the integrated record kernel

The earlier kernel `1+gamma r_i r_j` passed the weaker Bell-ratio gate.  It does
not pass this normalized two-step gate.  For records `(+,+,+,-)`, disjoint
merges `e=(0,1)` and `f=(2,3)`, `gamma=3/5`, and the same public `+` winner on
the mixed pair,

```text
W after e = 12/5,
W after f = 24/5,
absolute cylinder residual = 1/90,
relative residual = 0.500000.
```

This corrects the growth-probability claim, not the quantum construction: the
birth and reservoir channels remain CPTP and their operator squares still
close.  What fails is the normalized stochastic law selecting which merge
occurs.

## Anti-gel scaling

A macroscopic pair contributes `O(T^2)` to the second mass moment.  A
sustainable `Q=O(T^2)` law has only `O(T)` drift per birth, so the probability
of a macro-macro merge must fall at least as `1/T`.  Compare its rate with a
singleton-macro pair:

| family | suppression exponent | clears necessary exponent >=1 gate |
|---|---:|---|
| constant | 0.00 | no |
| pair_sum | 0.00 | no |
| inverse_product_theta_0.5 | 0.50 | no |
| inverse_product_theta_1.0 | 1.00 | yes |
| inverse_product_theta_1.5 | 1.50 | yes |
| inverse_product_theta_2.0 | 2.00 | yes |
| inverse_sum_theta_1.0 | 0.00 | no |
| inverse_sum_theta_2.0 | 0.00 | no |
| inverse_sum_theta_4.0 | 0.00 | no |

For `(nm)^(-theta)`, the exponent is `theta`, so `theta>=1` clears this
necessary gate.  It is not yet a sufficiency theorem.  For `(n+m)^(-theta)`,
the ratio tends to `2^(-theta)` and no finite exponent clears the gate.  A
bounded record factor with `|gamma|<1` changes constants but not exponents.

The tension is therefore exact within the classified normalized pair-local
family:

```text
normalized DGC at every spectator width -> affine pair-sum rates -> no macro suppression;
inverse-product theta>=1                -> possible anti-gel scaling -> DGC failure.
```

## Consequence

No tested scale-free local normalized pair kernel satisfies both requirements.
The next move should not be another exponent sweep.  It must change one piece
of architecture explicitly:

1. use covariant unnormalized local rates and derive the lapse/evaluation
   measure that turns them into histories;
2. carry an additive conserved normalization ledger and reclassify kernels;
3. choose a whole disjoint matching in one contextual common-future
   transaction; or
4. keep normalized DGC and add a causal retirement/sink instead of suppressing
   mergers.

The conserved-ledger option is the closest to the program's original thesis,
but it must actually alter the normalization theorem rather than merely label
the same failing kernel.

## Gates

| test | status |
|---|---|
| finite_exact_stage_normalization_system_has_two_dimensional_solution_space | PASS |
| constant_and_pair_sum_rates_span_the_stage_normalized_solution_space | PASS |
| all_tested_affine_pair_sum_kernels_close_normalized_disjoint_cylinders | PASS |
| negative_affine_slope_is_rejected_by_unbounded_strict_positivity | PASS |
| constant_kernel_closes_the_witness_cylinder | PASS |
| pair_sum_kernel_closes_the_witness_cylinder | PASS |
| inverse_product_kernels_fail_the_normalized_witness_cylinder | PASS |
| inverse_sum_kernels_fail_the_normalized_witness_cylinder | PASS |
| existing_record_pair_kernel_fails_the_stronger_record_resolved_growth_cylinder | PASS |
| existing_record_pair_kernel_still_passes_only_the_weaker_Bell_ratio_test | PASS |
| constant_and_pair_sum_DGC_kernels_fail_the_macro_collision_suppression_gate | PASS |
| inverse_sum_family_fails_macro_collision_suppression_for_every_tested_exponent | PASS |
| inverse_product_theta_below_one_fails_the_necessary_anti_gel_gate | PASS |
| inverse_product_theta_at_least_one_clears_only_the_necessary_anti_gel_gate | PASS |
| bounded_strict_record_factor_does_not_change_the_mass_suppression_exponent | PASS |
| no_tested_scale_free_local_kernel_passes_both_normalized_DGC_and_anti_gel_gates | PASS |
| reservoir_CPTP_associativity_is_independent_of_the_pair_rate_failure | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | The cylinder functional equation and macro-collision exponent replace a parameter sweep simulation. |
| Observable well-defined | CLEAN | Normalized history probability, local rate, total outgoing weight, and mass-moment scaling are kept distinct. |
| Smuggled assumptions | FLAG PRICED | Stage-normalized discrete growth is the adopted DGC framework; unnormalized continuous-time measures are an explicit escape, not silently excluded physics. |
| Physical vs algorithmic | CLEAN | The failed residual compares two presentations of the same disjoint merge square, not a step-label statistic. |
| Effect size | CLEAN | Cylinder failures are exact rationals and the anti-gel test concerns asymptotic powers, not finite noise. |
| Simplest alternative | CLEAN | The conflict is normalization versus coagulation suppression; no quantum or gravitational interpretation is needed. |
| Falsifiability | CLEAN | A positive pair-local kernel outside the affine class that closes all spectator-width cylinders and has suppression exponent >=1 would refute the classification. |

Reproduction:

```text
python working/support_scale_sensitive_merge_kernel_classification_gate.py
```
