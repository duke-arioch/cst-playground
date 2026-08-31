# Intrinsic causal-shadow context gate

## Verdict

**AN INTRINSIC ALL-CAUSET CONTEXT EXTRACTION EXISTS, BUT FILLING INDEPENDENCE
REQUIRES A DECLARED BOUNDARY QUOTIENT.**

For every finite causet `P`, its maximal antichain `B=Max(P)` is intrinsic.
The family of causal shadows `J^-(b)`, `b in B`, has an intrinsic nerve

```text
S is a context simplex  iff  intersection_{b in S} J^-(b) is nonempty.
```

This construction uses neither natural labels, birth rank, nor a linear
extension. Exhausting all relabelings of the explicit controls confirms exact
covariance, and downward closure is automatic from set intersection.

The oriented-triple module pseudofunctor restricts to the three-simplices of
this nerve. All tested transition, action, associator, common-overlap, and
tetrahedron residuals are below `1.515e-15`. Since every extracted
nerve is a subcomplex of the already-certified universal triple tower, the
restriction argument applies to every finite causet, not only the census.

## The decisive negative control

Two nonisomorphic six-event fillings have the same four-point maximal boundary.
In the first, two interior events are common ancestors of all four caps, giving
all four triple contexts. In the second, one interior supports `ABC` and the
other supports `ABD`, giving only two triple contexts.

```text
same bare boundary:       yes
same number of events:    yes
isomorphic fillings:      no
triple-context counts:    4 versus 2
```

Therefore equality of the bare future antichain cannot support filling-
independent observer gluing. The interior can change which observer overlaps
exist.

## The conditional positive control

A parallel pair of universal ancestors and a serial pair of universal
ancestors are also nonisomorphic six-event fillings. They have the same bare
boundary and the same complete causal-shadow nerve. Their entire module
descent fingerprints—objects, edge charts, triangle holonomies, and
tetrahedron—are identical.

This proves a precise factorization statement:

```text
P  ->  Q_shadow(P)=(Max(P), causal-shadow nerve)  ->  module pseudofunctor.
```

It does **not** derive filling independence from CST. It says that filling
independence becomes exact after declaring `Q_shadow` to be the physical
boundary quotient. Selecting that quotient remains bridge data.

## Exhaustive small-poset audit

| events | posets | >=3 boundary caps | empty nerve | partial nerve | complete nerve | context counts seen |
|---:|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0 | 0 | 0 | 0 | [] |
| 2 | 2 | 0 | 0 | 0 | 0 | [] |
| 3 | 7 | 1 | 1 | 0 | 0 | [0] |
| 4 | 40 | 12 | 11 | 0 | 1 | [0, 1] |
| 5 | 357 | 158 | 124 | 5 | 29 | [0, 1, 4] |
| 6 | 4824 | 2715 | 1687 | 254 | 774 | [0, 1, 2, 4, 10] |

These are naturally-labelled presentations used as an exhaustive
counterexample census through six events, not a probability measure on
causets.

## What this changes

The previous phrase “intrinsic context extraction on arbitrary causets” can
now be replaced by a concrete conditional construction. The remaining O2
questions are narrower:

1. Is `Q_shadow` selected by the growth/observer axioms, or must it be boundary
   structure?
2. How are incidence decorations restricted and compared when two fillings
   have the same shadow nerve?
3. Which projectively consistent state lives on the resulting context/archive
   field?

The next minimal gate is therefore decorated filling comparison at fixed
`Q_shadow`: hold the entire causal-shadow nerve and its public incidence reads
fixed, vary the invisible interior, and test whether the existing conservation
and archive laws determine a comparison or leave another multiplicity algebra.

## Gates

| test | status |
|---|---|
| input_symmetric_tower_higher_descent_certificate_passes | PASS |
| causal_shadow_nerve_is_downward_closed | PASS |
| causal_shadow_nerve_is_exhaustively_relabeling_covariant_on_controls | PASS |
| equal_bare_four_cap_boundaries_do_not_determine_the_context_nerve | PASS |
| different_nerve_control_fillings_are_nonisomorphic_at_equal_size | PASS |
| nonisomorphic_equal_size_fillings_can_have_the_same_complete_shadow_nerve | PASS |
| module_descent_factors_exactly_through_equal_shadow_quotients | PASS |
| every_extracted_context_complex_is_a_restriction_of_the_universal_triple_tower | PASS |
| restricted_module_transition_and_higher_coherence_residuals_pass | PASS |
| partial_intrinsic_nerve_can_contain_a_genuine_context_triangle | PASS |
| complete_intrinsic_nerve_contains_and_closes_a_tetrahedron | PASS |
| finite_poset_census_exhibits_multiple_context_counts_at_fixed_boundary_size | PASS |
| filling_independence_is_conditional_on_the_shadow_quotient_not_bare_boundary_equality | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical first | CLEAN | Two exact six-event pairs decide the claims. |
| Observable | CLEAN | The observable is the intersection nerve of intrinsic causal shadows. |
| Smuggled assumption | FLAG PRICED | `Q_shadow` is a boundary-quotient choice, not a bare-CST theorem. |
| Algorithm artifact | CLEAN | Relabelings are exhausted and no birth order is used. |
| Effect size | CLEAN | The negative control changes four contexts to two. |
| Alternative | CLEAN | The positive result is named as quotient factorization. |
| Falsifier | CLEAN | Unequal descent at equal `Q_shadow` would reject the bridge. |

Reproduction:

```text
python working/support_intrinsic_causal_shadow_context_gate.py
```
