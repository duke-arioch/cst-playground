# Common-future cross-comparison gate

## Verdict

**A SPECIFIED COMMON FUTURE CANONICALLY COMPARES INEQUIVALENT CAUSAL BOUNDARIES IN THE POSITIVE-HAAR BRANCH. THE CROSS OPERATOR K_R(P,P')=Q_P Q_P'^* IS A PARTIAL ISOMETRY: ITS RANK IS EXACTLY 3^c, WHERE c IS THE DIMENSION OF THE CYCLE INFORMATION SHARED BY THE TWO EMBEDDINGS. K IS A CONTRACTION, COMPLETES TO A POSITIVE BINARY INSTRUMENT, IS REFOLIATION/COORDINATE COVARIANT, AND IS UNCHANGED BY EVERY FURTHER COMMON APPEND. THIS DOES NOT DEFINE AN INNER PRODUCT BETWEEN ABSTRACT UNIVERSES: DIFFERENT COMMON-FUTURE COSPANS CAN IDENTIFY DIFFERENT CYCLE SUBSPACES AND GIVE DIFFERENT K.**

## Construction

For two stems `P,P'` in a specified common future `R`, C45 gives

```text
r:H^1(R)->H^1(P),
s:H^1(R)->H^1(P').
```

Define

```text
K_R(P,P') = Q_r Q_s^*.
```

This is the normalized overlap of their two affine extension fibers.  If
`p,q` are the endpoint cycle ranks and `j` is the rank of the joint map
`(r,s)`, then

```text
c=p+q-j
```

is the dimension of the cycle information shared by the two embeddings.  A
matrix element of `K` is zero for incompatible endpoint records and otherwise

```text
3^((p+q)/2-j).
```

The cross operator has exactly `3^c` nonzero singular values, all equal to
one.  It is therefore a partial isometry, not an arbitrarily normalized
overlap.  `K^*K` and `I-K^*K` form a positive outcome-complete instrument.

## Future independence

Let `R` grow further to `R+`.  C45 gives a coisometry `Q_t` with
`Q_t Q_t^*=I`.  Both endpoint maps factor through it, hence

```text
K_R+ = Q_r Q_t Q_t^* Q_s^* = Q_r Q_s^* = K_R.
```

So the comparison is independent of every later common append and every
refoliation used to build it.  It belongs to the completed cospan, not to a
distinguished terminal cap.

## Exhaustive small-causet census

| common-future events | naturally labelled causets | inequivalent incomparable stem cospans |
|---:|---:|---:|
| 2 | 2 | 0 |
| 3 | 7 | 9 |
| 4 | 40 | 274 |
| 5 | 357 | 8569 |

Across `8852`
cospans and `1040` intrinsic complexes, every
rank, singular-spectrum, exact-amplitude, contraction, instrument and common-
cap enlargement test passes.  There are
`115` cospans with at
least one nonzero endpoint cycle rank.

## Two informative controls

Two nonisomorphic incomparable stems can share one complete diamond cycle.
Then `c=1` and `K` has rank three: all three characters of that shared cycle
are compared.

A diamond (`beta=1`) and an inequivalent `K(2,3)` theta (`beta=2`) sharing
only a tree vertex have independent cycle subspaces.  Then `c=0` and `K` has
rank one.  The sole surviving comparison is the uniform/vacuum mode.  This
prevents a nonzero matrix element from being misreported as rich geometry
interference.

## The necessary limitation

The abstract endpoint types do not select a cospan.  Two abstract one-cycle
boundaries embedded as the same common cycle give rank-three `K`; embedded as
independent cycles they give rank-one `K`.  No endpoint rephasing or later
enlargement changes this distinction.

Therefore the result is a causal-cobordism comparison:

```text
(P -> R <- P')  determines K_R(P,P').
```

It is not a canonical inner product between unrelated final universes.  That
remaining problem would require a law or state summing/selecting common
futures, rather than another normalization of `K`.

## Tests

| test | status |
|---|---:|
| C45_quantum_prism_certificate_passes | PASS |
| inequivalent_incomparable_stems_exist_in_the_exhaustive_census | PASS |
| every_cross_operator_has_rank_3_to_the_shared_cycle_dimension | PASS |
| every_cross_operator_is_a_partial_isometry | PASS |
| finite_fiber_counting_gives_the_exact_nonzero_amplitude | PASS |
| every_cross_operator_is_a_contraction | PASS |
| K_star_K_and_its_complement_form_a_positive_complete_instrument | PASS |
| a_further_common_cap_does_not_change_the_comparison | PASS |
| named_inequivalent_stems_can_share_a_nontrivial_cycle_mode | PASS |
| named_inequivalent_stems_with_independent_cycles_compare_only_through_the_uniform_mode | PASS |
| endpoint_types_alone_do_not_select_the_common_future_cospan | PASS |
| comparison_is_claimed_only_for_a_specified_common_future | PASS |

## Reproduction

```text
python working/support_common_future_cross_comparison_gate.py
```
