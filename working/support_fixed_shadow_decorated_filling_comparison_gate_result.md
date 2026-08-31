# Decorated filling comparison at fixed causal-shadow nerve

## Verdict

**THE PLAIN CAUSAL-SHADOW NERVE IS NOT DECORATION-FAITHFUL.**

The two seven-event controls are deliberately matched more strongly than the
previous pair:

| datum | 4-3-3 filling | 4-4-2 filling |
|---|---:|---:|
| vertices | `7` | `7` |
| Hasse edges | `10` | `10` |
| maximal caps | `4` | `4` |
| triple contexts | `4` | `4` |
| public boundary-incidence rank | `4` | `4` |
| edge lifts per boundary-charge sector | `729` | `729` |
| oriented `H1(F3)` dimension | `4` | `4` |
| conserved cycle labels | `81` | `81` |

Their interior support-degree multisets are `4,3,3` and `4,4,2`, so they are
nonisomorphic. Nevertheless the plain `Q_shadow` object and every displayed
dimension agree.

## The obstruction

The `4,4,2` filling has a causal automorphism exchanging its two universal
interior ancestors while fixing all four boundary caps pointwise. The plain
shadow nerve sends this automorphism to the identity. But its induced action
on `H1(F3)` is nontrivial:

```text
fixed cycle dimension, 4-3-3 filling: 4
fixed cycle dimension, 4-4-2 filling: 1
```

Therefore any comparison natural through the **plain** nerve must identify
cycle labels related by this invisible isotropy. It cannot remain injective on
the immutable cycle archive.

Solving the complete additive intertwiner equations for every pair of causet
automorphisms inducing the same boundary permutation gives

```text
linear system shape:          (128, 16)
intertwiner-space dimension:  1
maximum map rank:             1
invertible maps:              0
```

Thus no boundary-covariant, archive-faithful identification exists even though
the fillings have the same nerve, public-fiber size, and homology dimension.

## Interpretation

The positive C9 statement survives: the **undecorated observer-context
pseudofunctor** factors through `Q_shadow`. What fails is the stronger claim
that the same plain quotient supports conserved decorated filling
independence.

The minimal repair is not another fitted phase. It is to retain the forgotten
isotropy:

```text
Q_stack(P)
  = (causal-shadow nerve,
     boundary-kernel automorphism groupoid,
     its representation on incidence/cycle archive).
```

This is naturally compatible with the earlier conclusion that observer
gluing is pseudofunctorial/Čech-2 rather than a strict sheaf. The boundary is
starting to look like a stack: identical coarse context topology can carry
different internal symmetry representations.

One can instead average over the invisible automorphism orbits. That produces
a nonunitary evaluation/eraser and can restore a smaller common boundary
space, but it discards durable conserved memory. Choosing that averaging state
is additional boundary/cosmological data, not a consequence of incidence
conservation.

## What comes next

The next gate should construct `Q_stack` on these two controls and test whether
the stacky isotropy data yield a canonical common invariant sector. There are
two possible outcomes:

1. the invariant sectors match naturally, giving a smaller but derived
   decorated comparison; or
2. their comparison still carries phase/modulus freedom, confirming that one
   global evaluation state is the final missing input.

## Gates

| test | status |
|---|---|
| input_intrinsic_shadow_context_gate_passes | PASS |
| input_incidence_flow_kinematics_passes | PASS |
| fillings_are_nonisomorphic_with_equal_vertex_and_edge_counts | PASS |
| fillings_have_the_same_complete_Q_shadow_nerve | PASS |
| fillings_have_equal_public_boundary_incidence_rank_and_fiber_size | PASS |
| fillings_have_equal_four_dimensional_conserved_cycle_spaces | PASS |
| plain_shadow_forgets_a_nontrivial_internal_automorphism | PASS |
| invisible_isotropy_reduces_the_second_filling_cycle_fixed_space | PASS |
| first_and_second_fillings_have_different_invisible_isotropy_profiles | PASS |
| all_lifts_of_shared_boundary_symmetries_admit_no_invertible_cycle_comparison | PASS |
| archive_faithful_filling_independence_through_plain_Q_shadow_is_rejected | PASS |
| retaining_isotropy_action_gives_a_candidate_stacky_boundary_enrichment | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical first | CLEAN | Exact finite-field representation theory decides the gate. |
| Observable | CLEAN | Public incidence, cycle archive, nerve, and isotropy are separated. |
| Smuggled assumption | CLEAN | Additivity and archive faithfulness are inherited contracts. |
| Algorithm artifact | CLEAN | Every relabeling and automorphism lift is exhausted. |
| Effect size | CLEAN | The failure is exact rank loss in `F3^4`. |
| Alternative | CLEAN | Forgotten isotropy is the sufficient explanation. |
| Falsifier | CLEAN | An invertible all-lifts intertwiner would overturn the result. |

Reproduction:

```text
python working/support_fixed_shadow_decorated_filling_comparison_gate.py
```
