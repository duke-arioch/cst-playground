# `Z3` retirement-hazard fusion classification

## Verdict

**FUSION CONSISTENCY CORRECTS THE HAZARD ANSATZ AND LOCATES ITS FREEDOM IN THE
BOUNDARY STATE.**

This result is conditional on one additional architectural demand: overlapping
binary fusions are to represent different bracketings of one effective
regional cap.  If those histories are instead physically distinct, no
associativity equation should identify them.

## Fusion equation

Let `c(g,h)=1-rho(g,h)` be the survival probability when blocks with incoming
`Z3` boundary registers `g,h` fuse.  Equality of the two all-survival
bracketings requires

```text
c(g,h)c(g+h,k) = c(h,k)c(g,h+k).
```

The complementary probability that the regional lineage retired somewhere is
then also bracketing-independent.  Internal retirement locations may remain
different physical transcripts, just as internal reservoir selectors do.

Taking `log c` converts the condition into exact linear equations.  The nine
pair values have rank 6 and nullity
3.  The three-dimensional
space is exactly the image of

```text
log c(g,h)=u(g)+u(h)-u(g+h),
```

so every positive `Z3` cocycle is a coboundary

```text
c(g,h)=a(g)a(h)/a(g+h).
```

Exchange symmetry is automatic.  Charge conjugation reduces the family to
two dimensions:

```text
a(0)=q,    a(1)=a(2)=x,
survival values: q, x, x^2/q.
```

Strict survival and strict retirement require `0<x<sqrt(q)<1`.

## Correction to the previous local hazard

The earlier test used an output-charge read,

```text
rho(0)=1/5,       rho(1)=rho(2)=1/3,
c(g,h)=1-rho(g+h).
```

Within the output-only two-parameter ansatz, the cocycle equations have rank
1 and leave only the
charge-independent line.  The previous nonconstant choice therefore fails
regional fusion.  A maximum-relative-defect witness is

```text
(g,h,k)=(0,0,1),
left=8/15, right=4/9,
absolute defect=4/45, relative defect=1/6.
```

This cannot be fixed by choosing a final boundary state after the fact.  All
27 positive Doob/boundary
reweightings preserve the multiplicative defect ratio exactly.  The old hazard
remains consistent only under the weaker reading that overlapping fusion trees
are distinct causal histories rather than one regional cap.

## Positive fusion-compatible example

Choose `q=1/2,x=1/3`.  The pair-local law is

| g | h | survival `c(g,h)` | retirement `rho(g,h)` |
|---:|---:|---:|---:|
| `0` | `0` | `1/2` | `1/2` |
| `0` | `1` | `1/2` | `1/2` |
| `0` | `2` | `1/2` | `1/2` |
| `1` | `0` | `1/2` | `1/2` |
| `1` | `1` | `1/3` | `2/3` |
| `1` | `2` | `2/9` | `7/9` |
| `2` | `0` | `1/2` | `1/2` |
| `2` | `1` | `2/9` | `7/9` |
| `2` | `2` | `1/3` | `2/3` |

It is positive, charge-conjugation covariant, exchange symmetric, and has
retirement floor `1/2`.  All
323,175 binary bracketings through seven
leaves close exactly on both the external survive and retire outcomes.  Every
tree weight obeys

```text
product_caps c = product_leaves a(g_i) / a(sum_i g_i).
```

All disjoint survive/retire products also commute, and the positive floor
retains the Foster non-gel bound with active-mass scale at most `3K/2` for this
example.

## Evaluation-state meaning

The telescoping formula is the central finding.  Multiplying by the inverse
boundary coboundary turns every survival factor into one exactly.  Thus the
fusion-compatible contrast is not a nontrivial bulk `H2` class.  It can be
moved between local cap weights and the positive evaluation assigned to the
incoming leaves and final boundary register.

A uniform reflection state `a(0)=a(1)=a(2)` gives charge-independent
retirement.  Decoration-sensitive persistence requires a nonuniform but
reflection-symmetric evaluation state.  Fusion determines the coboundary form;
it does **not** determine `q`, `x`, or their ratio.

This reinforces the recurring boundary-state pattern in the project rather
than supplying a new numerical coupling.  The next question is now very
specific: does the already-constructed cone-completion/Hartle-Hawking
evaluation state fix `x/q`, or is that ratio genuinely cosmological initial
state data?

## Gates

| test | status |
|---|---|
| positive_Z3_log_cocycle_space_has_dimension_three | PASS |
| every_positive_Z3_cocycle_is_a_coboundary | PASS |
| exchange_symmetry_adds_no_new_positive_Z3_cocycle_constraint | PASS |
| charge_conjugation_reduces_the_family_to_two_dimensions | PASS |
| output_charge_only_fusion_consistency_forces_charge_independence | PASS |
| previous_output_charge_hazard_fails_regional_fusion_associativity | PASS |
| positive_boundary_reweighting_cannot_repair_a_cocycle_defect | PASS |
| chosen_pair_local_survival_table_is_strictly_between_zero_and_one | PASS |
| chosen_pair_local_survival_table_is_charge_conjugation_covariant | PASS |
| chosen_pair_local_survival_table_is_exchange_symmetric | PASS |
| chosen_pair_local_survival_table_satisfies_every_cocycle_equation | PASS |
| all_tested_binary_bracketings_have_identical_external_survival | PASS |
| all_tested_binary_bracketings_have_identical_external_retirement | PASS |
| all_tested_tree_weights_telescope_to_boundary_evaluation | PASS |
| inverse_evaluation_reweighting_trivializes_the_cocycle | PASS |
| all_disjoint_survive_retire_branch_products_commute | PASS |
| strict_retirement_floor_preserves_the_non_gel_Foster_bound | PASS |
| uniform_evaluation_gives_only_charge_independent_retirement | PASS |
| nonuniform_reflection_evaluation_is_required_for_decoration_contrast | PASS |
| fusion_selects_the_coboundary_form_but_not_q_or_x | PASS |
| regional_cap_associativity_is_an_additional_conditional_axiom | PASS |
| continuum_quantum_gravity_is_not_established | PASS |


## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | Positive cocycles are classified by exact log-linear ranks before examples are tested. |
| 2. Observable well-defined | CLEAN | Pair-local survival, external regional outcome, internal retirement transcript, and boundary evaluation are separated. |
| 3. Smuggled assumptions | FLAG PRICED | Regional fusion associativity is an additional coarse-cap axiom, not required between physically distinct overlapping growth histories. |
| 4. Physical vs artifact | CLEAN | All charges and Catalan bracketings are exhausted; no proposal order or simulation enters. |
| 5. Effect size | CLEAN | The old ansatz has an exact finite defect; the cocycle family closes exactly. |
| 6. Simplest alternative | CLEAN | Coboundary trivialization shows the surviving freedom is boundary reweighting, not a new bulk topological interaction. |
| 7. Falsifiability | CLEAN | A positive fusion law outside the coboundary rank, a nonzero bracketing residual, or a selected `q,x` from the stated axioms would overturn the classification. |

Reproduction:

```text
python working/support_z3_retirement_hazard_fusion_classification_gate.py
```
