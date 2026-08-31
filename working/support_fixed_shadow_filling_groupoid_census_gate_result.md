# Exhaustive fixed-shadow stacky filling census

## Verdict

**THE C12 TRIANGLE IS THE COMPLETE FIXED-SUPPORT CENSUS, AND ITS QUTRIT DESCENT IS PATH-INDEPENDENT.**

This is no longer a result about three conveniently chosen examples. There are
exactly `16` raw support multisets satisfying the fixed conditions and
exactly `3` classes after all cap and interior relabelings.
They are precisely the three C12 fillings.

## Why there can only be three classes

There are four triples of future caps. A nonuniversal interior support contains
at most one of them, so three such supports cannot cover all four contexts.
At least one support must therefore have degree four. Ten total Hasse edges
leave degree sum six for the other two supports, giving only `4+2` or `3+3`.
The first has one orbit. In the second, the two triple supports omit either the
same cap or distinct caps, giving two orbits.

| class | degree profile | raw support multisets in orbit |
|---|---:|---:|
| 433-distinct filling | 4-3-3 | 6 |
| 442 filling | 4-4-2 | 6 |
| 433-duplicate filling | 4-3-3 | 4 |

The independent brute-force enumeration returns degree-profile counts
`{(4, 4, 2): 6, (4, 3, 3): 10}` and orbit sizes `4,6,6`, exactly as predicted.

## Every ordered comparison

| ordered pair | nullity | all projective maps | quotient-compatible maps | compatible ranks |
|---|---:|---:|---:|---|
| 433-distinct filling -> 442 filling | 1 | 1 | 1 | {1: 1} |
| 433-distinct filling -> 433-duplicate filling | 4 | 40 | 9 | {2: 8, 1: 1} |
| 442 filling -> 433-distinct filling | 1 | 1 | 1 | {1: 1} |
| 442 filling -> 433-duplicate filling | 1 | 1 | 1 | {1: 1} |
| 433-duplicate filling -> 433-distinct filling | 4 | 40 | 27 | {2: 24, 1: 3} |
| 433-duplicate filling -> 442 filling | 1 | 1 | 1 | {1: 1} |

The direct `4-3-3` comparisons genuinely have more lift freedom; that freedom
is not removed from the certificate. Only `9/40` maps in one direction and
`27/40` in the reverse direction preserve the globally anchored qutrit. Thus
the common read is not a functor of **every** natural lift. Global descent
selects a compatible family. After normalizing its nonzero `F3` scalar, every
map in that family obeys

```text
q_target L = q_source.
```

## Paths and loops

The gate exhausts `74` directed length-two compositions and
`108` oriented three-object loops. Quotient failures are respectively
`0` and `0`. Thus the public
qutrit is exactly path-independent on the complete finite filling category.

At lift level, only `56/74` composites
equal one of the normalized direct lifts. The other
`18` paths agree only after quotient.

More decisively, the gate exhausts all `243` ways to choose
one direct lift on every ordered edge. Exactly `1`
choice closes all six directed triangles. Thus unrestricted naturality leaves
map freedom, but global cross-context coherence removes it: it selects one
strict distinct-object comparison section. Higher interchangers are available
for other lift choices but are **not forced** on this finite triangle.

This is the familiar law/state split in a sharper form. Coherence pins the
comparison law; it still does not pin the evaluation weights.

No full four-dimensional archive loop is the identity. All loops have rank
one. That is not a coherence failure: the filling comparison is an evaluation
onto the common qutrit, not an archive-faithful equivalence. Requiring identity
on erased kernel directions would change the physical proposition after the
fact.

## What remains free

For three filling objects the normalized evaluation family is

```text
R = [sqrt(w1) Q1, sqrt(w2) Q2, sqrt(w3) Q3],
w_i >= 0,  w1+w2+w3=1.
```

Vertex, uniform, and asymmetric interior controls are all positive complete
coisometries. The full two-simplex of weights survives. The finite stack laws
therefore select the physical common coordinate and its flat descent, but not
the cosmological measure on filling objects.

## Scope

This upgrades C12 from a selected triangle to a complete object census, a flat
public-quotient theorem, and a unique strictification of all distinct-object
triangles on the named seven-event/ten-edge fixed-shadow support class. It does
**not** make the noninvertible full archive maps into groupoid equivalences or
construct `Q_stack` on larger causets, different edge counts, or different
boundary nerves. Those scaling directions are now the meaningful next
problems.

## Gates

| test | status |
|---|---|
| input_three_filling_triangle_gate_passes | PASS |
| analytical_degree_argument_leaves_only_442_and_433 | PASS |
| raw_enumeration_has_exactly_sixteen_complete_shadow_support_multisets | PASS |
| relabeling_quotient_has_exactly_three_filling_classes | PASS |
| the_C12_triangle_is_the_complete_fixed_support_census | PASS |
| the_three_orbit_sizes_are_6_6_4 | PASS |
| two_unique_legs_anchor_one_middle_projective_coordinate | PASS |
| every_ordered_pair_has_a_quotient_compatible_natural_map | PASS |
| not_every_natural_lift_preserves_the_globally_anchored_qutrit | PASS |
| every_normalized_natural_map_is_exact_on_the_common_qutrit | PASS |
| all_length_two_paths_are_independent_after_the_physical_quotient | PASS |
| strict_lift_level_composition_is_rejected | PASS |
| global_triangle_coherence_selects_one_unique_strict_direct_lift_section | PASS |
| all_three_object_loops_are_flat_after_the_physical_quotient | PASS |
| full_archive_identity_is_not_falsely_required_after_kernel_erasure | PASS |
| positive_complete_three_filling_evaluations_fill_a_weight_simplex | PASS |
| finite_census_does_not_claim_an_all_causet_Q_stack_functor | PASS |

Reproduction:

```text
python working/support_fixed_shadow_filling_groupoid_census_gate.py
```
