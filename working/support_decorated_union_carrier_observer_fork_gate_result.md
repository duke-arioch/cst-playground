# Decorated union-carrier observer-fork gate

## Verdict

**THE ENLARGED DECORATED CARRIER CERTIFIES THE OBSERVER FORK RATHER THAN REMOVING IT. The glued causet has a full nine-dimensional F3 cycle space and an exact 216-record support carrier closed under its 36-element causal symmetry group and the inherited associator up to boundary gauge. Yet the incidence/associator representation acts on the decoration factor while the two cap folds act on natural-order multiplicity. They commute exactly. The sharp-cap commutator and the forced -1/5 joint-effect eigenvalue therefore survive unchanged. Neither causal order nor unsharpness eta is selected.**

## The 216-state carrier is derived

The genuine two-cap union has ten vertices and eighteen Hasse edges.  Over
`F3`, the incidence rank is nine, hence

```text
dim H1 = 18 - 9 = 9.
```

Three full-support tops contribute three qutrit support axes and three partial
tops contribute three binary axes:

```text
M3(AL) x M3(F) x M3(AR) x M2(P) x M2(Q) x M2(R),
dimension = 3^3 2^3 = 216.
```

All 216 records have explicit closed edge representatives, their affine span
has all nine cycle directions, and the carrier is closed under the complete
causal generator set:

| generator | affine shift | carrier images |
|---|---|---:|
| middle_rotation | `(0, 2, 0, 2, 0, 2, 0, 0, 0)` | 216/216 |
| middle_reflection | `(2, 2, 2, 2, 2, 2, 2, 2, 2)` | 216/216 |
| full_swap_AL_F | `(0, 0, 0, 0, 0, 0, 0, 0, 0)` | 216/216 |
| full_swap_F_AR | `(0, 0, 0, 0, 0, 0, 0, 0, 0)` | 216/216 |

The generators close to the expected 36-element
`S3_middle x S3_full-top` action.

## Associator covariance

The six inherited support-associator generators act on the `P,Q,R` factors.
Every conjugate under all four causal generators remains in the associator
algebra up to an affine boundary-character gauge.  Thus the enlarged carrier
does not fail because a decoration or covariance factor was omitted.

## Exact observer-fork theorem

The derived representation factorizes as

```text
H_union = H_720 natural orders tensor H_216 decoration.
```

The two cap folds act on the first factor.  Incidence symmetries and the
associator act on the second.  Their commutators are therefore exactly zero.
Consequently tensoring the certified decoration cannot change the cap
principal angles:

```text
||[P_L tensor I, P_R tensor I]|| = 2 sqrt(6)/25,
lambda_min(G_--) = -1/5.
```

The negative eigenvalue is repeated 1080 times in the
decorated carrier.  No nonfactorizing joint effect can retain both exact sharp
PVM marginals, because sharp observables are jointly measurable exactly when
they commute.  Decoration can change the answer only by changing the local cap
observables themselves—an additional cap/decoration interaction, not a
consequence of incidence reachability or the certified associator.

The compatible unsharp family still begins at

```text
eta <= 5/(1+2*sqrt(6))
    = 0.847604235993,
```

but neither `eta` nor a causal measurement order is selected.

## Consequence

Within the complete decorated support tower, the observer fork is now a
theorem rather than an unfinished carrier calculation:

```text
bulk append/decoration law     derived on the certified tower
global state tau              durable state datum
overlapping observer law      independent contextual boundary structure
```

This does not complete the all-causet functor.  It changes the next question:
classify projectively consistent nets of contextual completed-region
instruments, instead of searching for a decoration that secretly fixes
overlap order or fitting `eta`.

## Gates

| test | status |
|---|---:|
| glued_incidence_rank_is_vertices_minus_one | PASS |
| cycle_basis_has_the_full_H1_dimension_nine | PASS |
| cycle_basis_is_in_the_incidence_kernel | PASS |
| carrier_has_exactly_216_distinct_records | PASS |
| every_carrier_record_has_an_exact_closed_edge_representative | PASS |
| carrier_affine_span_is_all_nine_cycle_directions | PASS |
| carrier_is_closed_under_every_causal_generator | PASS |
| causal_carrier_group_has_expected_S3_times_S3_order | PASS |
| all_associator_conjugates_close_up_to_boundary_gauge | PASS |
| cap_folds_commute_with_incidence_and_associator_actions | PASS |
| decoration_does_not_change_the_sharp_cap_incompatibility | PASS |
| forced_decorated_sharp_joint_remains_nonpositive | PASS |
| prior_unsharp_joint_exists_but_is_not_selected | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | Exact F3 ranks, affine carrier actions, and the sharp-joint theorem replace simulation. |
| 2. Observable well-defined | CLEAN | Incidence reachability, representation commutants, and joint measurability are basis-independent. |
| 3. Smuggled assumptions | CLEAN | Every product-carrier record has an explicit edge representative; factorization is exhibited, not presumed. |
| 4. Physical vs artifact | CLEAN | The full causal generator group and all carrier points are exhausted. |
| 5. Effect size | CLEAN | The obstruction remains the exact order-one eigenvalue `-1/5`. |
| 6. Simplest alternative | CLEAN | Ordinary tensor-factor independence explains why decoration cannot select an observer law. |
| 7. Falsifiability | CLEAN | Carrier nonclosure, forced cap/decoration coupling, or a positive exact sharp joint POVM would reverse the theorem. |

## Reproduction

```text
python working/support_decorated_union_carrier_observer_fork_gate.py
```
