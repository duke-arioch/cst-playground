# Additive conserved-normalization ledger gate

## Verdict

**ADDITIVE CONSERVED LEDGER DOES NOT BREAK THE NORMALIZED DGC / ANTI-GEL
TENSION.**

This is a negative result about one precise escape route, not about decorated
CST.  Conserving a total decoration does not make a nonlinear, partition-aware
normalization a function of that total.

## Classification

Let each active block carry additive data `x`, with consuming merge
`(x,y) -> x+y`.  Require the total outgoing pair weight at every spectator
width to depend only on the number of active blocks and the conserved total
`X=sum_i x_i`.  Comparing a partition with the same partition plus spectator
`z` makes

```text
sum_i w(x_i,z)
```

depend only on `sum_i x_i`.  Hence `w(x,z)` is affine/additive in `x`.
Symmetry first permits an affine part plus a bilinear part; varying the
partition at fixed total removes the bilinear part.  The all-width class is

```text
w(x,y) = b + a(x+y),
```

where `a` is an additive linear functional.  For integer block mass and
charge, `x=(n,q)`, this is

```text
w((n,q),(m,p)) = b + a(n+m) + c(q+p).
```

Global charge conjugation `q -> -q` forces `c=0`.

The same conclusion follows directly from DGC, without first assuming a
stage-only normalization.  Subtract a four-block disjoint cylinder from that
cylinder with spectator `z`.  Then

```text
w(x+y,z)-w(x,z)-w(y,z)
```

must be independent of `x,y`, so the kernel is separately affine.  Symmetry
permits an affine part plus a symmetric biadditive part.  The original
four-block cylinder equates the biadditive reads of arbitrary pairs, forcing
that part to zero.

An exact quadratic control enumerated 5458
charged block multisets through total mass 11
and width 5.  The nine-dimensional symmetric
quadratic ansatz has rank 6 and nullity
3.  Its individual survivors are `1`, `n+m`, `q+p`;
the excluded nonlinear terms are `n*m`, `q*p`, `n*p+m*q`, `n^2+m^2`, `q^2+p^2`, `n*q+m*p`.  All
192 tested affine-ledger cylinders close exactly.
Independently, 31568
raw disjoint-cylinder equations have rank
6 and the same nullity
3.

## Nonlinear conserved-charge controls

The positive integer-magnetization kernel

```text
w = 1 + (3/5)(q/n)(p/m)
```

preserves total mass and total charge under both orders of the disjoint witness,
but its post-first-move total weights are
`452/75` and
`213/35`.  Its relative cylinder
residual is **0.009703**.

The finite-group control is sharper.  For `Z3` charges, merge by addition mod 3
and use the positive character kernel `1+(1/4)c(g,h)`, with `c=2` for equal
charges and `-1` otherwise.  On `(0,1,1,1)`, both branches conserve total charge
zero mod 3, while

```text
W after e = 9/2,
W after f = 9/4,
relative cylinder residual = 0.500000.
```

This is not peculiar to the character ansatz.  Classifying all
6 arbitrary symmetric `Z3` pair weights on
36693 disjoint squares through width
6 gives rank
5 and nullity
1: only the constant rate survives.  Thus the
project-relevant finite-group conservation law does not by itself make the
normalized stochastic selector covariant.  The normalization still sees how
charge is distributed among active blocks.

## Anti-gel gate

Adding the inverse-product factor `(nm)^(-1)` to the magnetization kernel gives
a fitted macro-collision suppression exponent
`1.000006`, clearing the necessary exponent-one gate,
but its exact normalized cylinder residual is
`0.600210`.  Conversely, the
DGC-compatible positive affine mass kernel has fitted exponent
`-0.000201`: no macroscopic suppression.

The conflict therefore survives enlargement from mass to any ordinary additive
finite-dimensional ledger:

```text
all-width normalized DGC + additive conservation -> affine total reads -> no anti-gel power;
nonlinear/inverse reads                         -> anti-gel candidate -> normalization sees the partition.
```

## What this changes

It closes the additive-ledger escape listed by the previous gate.  It does not
undo the incidence-image/homology classification, the CPTP reservoir channels,
or the role of decorations as durable memory.  Those say which states and
motions are admissible.  This gate says that a conserved global total alone is
not enough to normalize nonlinear competition among the currently active
blocks.

The cleanest next test is therefore **causal retirement/sink dynamics with the
affine DGC-compatible selector**.  That asks whether bounded active incidence,
rather than inverse merger preference, supplies the missing infrared control.
A non-additive topological boundary state remains possible, but it would be new
architecture and should not be called ordinary conservation.

## Gates

| test | status |
|---|---|
| quadratic_integer_charge_system_has_exactly_three_surviving_dimensions | PASS |
| constant_mass_sum_and_charge_sum_are_individual_survivors | PASS |
| all_six_nonlinear_quadratic_terms_are_excluded | PASS |
| finite_quadratic_class_matches_affine_additive_ledger_prediction | PASS |
| direct_disjoint_cylinder_system_independently_has_the_same_three_dimensions | PASS |
| charge_conjugation_removes_the_only_charge_odd_survivor | PASS |
| all_tested_affine_ledger_kernels_close_disjoint_cylinders | PASS |
| integer_mass_and_charge_are_conserved_on_both_witness_branches | PASS |
| positive_nonlinear_magnetization_kernel_fails_normalized_DGC | PASS |
| inverse_product_charged_kernel_fails_normalized_DGC | PASS |
| Z3_total_charge_is_conserved_on_both_witness_branches | PASS |
| positive_Z3_character_kernel_fails_normalized_DGC | PASS |
| arbitrary_symmetric_Z3_pair_kernel_classification_leaves_only_constant_rate | PASS |
| surviving_affine_mass_kernel_has_zero_macro_suppression_exponent | PASS |
| inverse_product_charged_kernel_clears_only_the_necessary_exponent_gate | PASS |
| bounded_charge_factor_does_not_change_inverse_product_scaling_power | PASS |
| no_tested_additive_ledger_kernel_passes_both_normalized_DGC_and_anti_gel | PASS |
| incidence_and_homology_conservation_results_are_not_invalidated | PASS |
| quantum_birth_merge_channel_composition_is_not_invalidated | PASS |


## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | The semigroup functional equation determines the candidate class before numerical witnesses are inspected. |
| Observable well-defined | CLEAN | Global conserved totals, active-block distribution, local rates, and normalized path probabilities are kept separate. |
| Smuggled assumptions | FLAG PRICED | The theorem assumes an additive finite-dimensional block ledger and normalized one-pair-at-a-time growth; topological boundary state and unnormalized rates are explicit escapes. |
| Gauge artifact | CLEAN | The residual compares the two presentations of one disjoint physical merge square. |
| Simplest alternative | CLEAN | The Z3 witness shows conservation without normalization sufficiency using only four charges. |
| Falsifiability | CLEAN | A positive nonlinear additive-ledger kernel closing every spectator-width cylinder while giving exponent at least one would refute the conclusion. |

Reproduction:

```text
python working/support_additive_conserved_normalization_ledger_gate.py
```
