# Isotropy-matched decoration-characteristic family

## Verdict

**THE QUTRIT HAS A HIGHER-RANK ISOTROPY-MATCHED DIAGONAL ANALOGUE.**

The initial one-dimensional generalization was false: comparison rank grows
with the symmetric support. The two certified diagonal cases obey

```text
quotient dimension over F_p = m - 2,  when p=m,
Hilbert retract dimension     = p^(m-2).
```

Thus `m=3,F3` gives a one-dimensional finite-field quotient and a qutrit,
whereas `m=5,F5` gives a three-dimensional quotient and a 125-dimensional
Hilbert retract inside a `5^8=390625`-label carrier.

## Exact scan

| m | field | bridge/duplicate ranks | quotient dim | full-isotropy quotient | equivariant sections | Hilbert retract dim |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | F2 | None/None | - | - | - | - |
| 2 | F3 | None/None | - | - | - | - |
| 2 | F5 | None/None | - | - | - | - |
| 2 | F7 | None/None | - | - | - | - |
| 3 | F2 | None/None | - | - | - | - |
| 3 | F3 | 1/1 | 1 | True | 0 | 3 |
| 3 | F5 | 1/1 | 1 | False | None | None |
| 3 | F7 | 1/1 | 1 | False | None | None |
| 4 | F2 | None/None | - | - | - | - |
| 4 | F3 | 2/1 | - | - | - | - |
| 4 | F5 | 2/2 | 2 | False | None | None |
| 4 | F7 | 2/2 | 2 | False | None | None |
| 5 | F2 | None/None | - | - | - | - |
| 5 | F3 | 3/3 | 3 | False | None | None |
| 5 | F5 | 3/3 | 3 | True | 0 | 125 |
| 5 | F7 | 3/3 | 3 | False | None | None |

For `m=5`, both off-diagonal odd fields retain the same rank-three comparison,
but its kernel is not invariant under full `S5`. Only characteristic five
makes it a genuine quotient, and that quotient has zero equivariant sections.
This cleanly separates comparison rank from isotropy descent.

The even controls do not yet form a parallel diagonal. `F2` destroys the
unique anchors for every scanned `m`, while `m=2` has no nonzero all-lifts
anchor at all. `m=4` over odd fields has rank-two/asymmetric comparisons but no
full-isotropy quotient. Extension fields such as `F4` were not tested.

## Interpretation

The finite mechanism now has two independent ingredients:

1. causal overlap fixes a rank-`m-2` comparison sector;
2. at the two tested matched points `p=m`, its kernel is invariant under
   `S_m` but simultaneously prevents an equivariant section.

Complex uniform-fiber completion then splits the quotient. These are two
discovery points for a modular isotropy/decoration law, not by themselves a
general theorem, a statement about all causal support types, or a derivation
of the complex metric.

## Gates

| test | status |
|---|---|
| input_single_S3_characteristic_scan_passes | PASS |
| generalized_cycle_rank_is_2m_minus_2 | PASS |
| generalized_duplicate_automorphism_order_is_2_times_m_factorial | PASS |
| m3_F3_exactly_reproduces_global_nonsplit_quotient | PASS |
| m5_F5_generalizes_to_a_three_dimensional_nonsplit_quotient | PASS |
| odd_matched_diagonal_has_dimension_m_minus_2_nonsplit_quotients | PASS |
| odd_off_diagonal_rows_do_not_create_the_same_full_isotropy_quotient | PASS |
| every_prime_to_isotropy_valid_quotient_splits_as_Maschke_requires | PASS |
| every_valid_generalized_quotient_has_an_exact_uniform_fiber_Hilbert_split | PASS |
| characteristic_two_rows_are_retained_as_degeneracy_controls | PASS |
| family_scan_does_not_claim_all_isotropy_types_or_derive_the_complex_metric | PASS |
