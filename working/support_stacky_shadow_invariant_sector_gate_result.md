# Stacky causal-shadow invariant-sector gate

## Verdict

**THE STACK SELECTS A COMMON CONSERVED QUTRIT, BUT NOT ITS EVALUATION STATE.**

Retaining boundary-invisible automorphisms fixes the false equivalence exposed
by C10. The two filling groupoids are genuinely different:

| quantity | 4-3-3 filling | 4-4-2 filling |
|---|---:|---:|
| cycle labels | `81` | `81` |
| isotropy orbits | `81` | `42` |
| invariant Hilbert dimension | `81` | `42` |
| crossed-product center dimension | `81` | `45` |

Unequal centers exclude Morita equivalence. Thus `Q_stack` does not erase the
difference between the fillings; it records why they are different.

## A unique maximal common conserved coordinate

The complete all-lifts additive intertwiner nevertheless has rank one and is
unique projectively. It factors through one common `F3` coordinate. Each map

```text
H1(P)=F3^4 -> F3
```

has fibers of size `27`. Uniform normalization on each fiber gives
an exact coisometry from the 81-dimensional cycle-label carrier to one qutrit.
Both coisometries intertwine all cycle translations and every shared boundary
symmetry:

```text
first coisometry residual       6.661e-16
second coisometry residual      6.661e-16
translation covariance         0.000e+00
boundary covariance            0.000e+00
```

So the stacky data do select a canonical **kind** of common observable: one
qutrit-valued conserved coordinate, unique up to its `F3` sign convention.

## What remains free

Combining the two quotient maps into one boundary evaluation gives

```text
R = [sqrt(w) Q_433, exp(-i phi) sqrt(1-w) Q_442],
0 <= w <= 1.
```

Every `w` is coisometric, positive, complete, translation covariant, and
boundary covariant:

| w | coisometry | min E | min(I-E) | cross-block norm |
|---:|---:|---:|---:|---:|
| 0.00 | 6.66e-16 | -3.60e-16 | -1.22e-15 | 0.000000 |
| 0.25 | 4.44e-16 | -5.14e-16 | -3.33e-16 | 0.750000 |
| 0.50 | 4.44e-16 | -5.85e-16 | -1.72e-15 | 0.866025 |
| 0.75 | 1.11e-15 | -6.13e-16 | 3.58e-16 | 0.750000 |
| 1.00 | 6.66e-16 | -7.63e-16 | -2.22e-16 | 0.000000 |

For two filling branches `phi` is removable by branch rephasing; the measured
freedom is the positive weight `w`. The endpoint effects differ by Frobenius
norm `2.449490`, so this is not a notation change. No causal
automorphism exchanges the nonisomorphic fillings, and stacky naturality does
not select `w`.

The conclusion is therefore unusually close to the program's predicted
endgame:

```text
laws and higher coherence       fixed on the certified supports
physical common observable      one derived qutrit
relative filling evaluation     one positive state weight w
```

That weight is a state/measure on the stacky filling groupoid. Choosing it is
the discrete analogue of choosing a cosmological boundary state.

## Gates

| test | status |
|---|---|
| input_fixed_shadow_decorated_obstruction_passes | PASS |
| stacky_action_groupoids_have_different_invariant_Hilbert_dimensions | PASS |
| stacky_crossed_product_centers_have_different_dimensions | PASS |
| the_two_stacky_filling_objects_are_not_Morita_equivalent | PASS |
| all_lifts_intertwiner_selects_one_projective_rank_one_common_cycle_coordinate | PASS |
| common_cycle_coordinate_has_unique_covectors_up_to_scale | PASS |
| common_qutrit_quotients_are_exact_coisometries | PASS |
| common_qutrit_quotients_intertwine_all_cycle_translations | PASS |
| common_qutrit_quotients_share_every_boundary_symmetry_character | PASS |
| every_tested_filling_weight_gives_a_positive_complete_covariant_comparison | PASS |
| stacky_data_do_not_select_the_cross_filling_weight | PASS |
| two_filling_relative_phase_is_branch_gauge_not_a_Bargmann_invariant | PASS |
| one_positive_evaluation_weight_remains_state_data | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical first | CLEAN | Exact groupoid and finite-field algebra decide the gate. |
| Observable | CLEAN | Stack invariants, common quotient, and evaluation are separated. |
| Smuggled assumption | CLEAN | The surviving weight is explicitly state data. |
| Algorithm artifact | CLEAN | All labels and symmetries are exhausted. |
| Effect size | CLEAN | Center mismatch and rank are exact. |
| Alternative | CLEAN | Groupoid multiplicity explains the result. |
| Falsifier | CLEAN | A unique `w` would overturn state freedom. |

Reproduction:

```text
python working/support_stacky_shadow_invariant_sector_gate.py
```
