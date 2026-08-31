# Decoration characteristic / isotropy resonance scan

## Verdict

**CHARACTERISTIC THREE IS NOT MERELY THE OBSTRUCTED CASE; IT IS THE ONLY SCANNED CHARACTERISTIC THAT CREATES THE FULLY COVARIANT COMMON QUOTIENT.**

The naive hypothesis was too simple. `p` dividing an isotropy order does not
just obstruct a split after an otherwise field-independent quotient has been
found. The quotient representation itself changes with characteristic.

| field | four anchors unique rank one | pairwise coordinate | full-symmetry coordinate | strict sections | duplicate character valid | duplicate equivariant sections |
|---|---:|---:|---:|---:|---:|---:|
| F2 | False | None | False | None | None | None |
| F3 | True | True | True | 1 | True | 0 |
| F5 | True | True | False | 1 | False | 0 |
| F7 | True | True | False | 1 | False | 0 |

## The three regimes

### F2: exponent degeneracy

The four anchor edges cease to be unique rank-one comparisons. Their
intertwiner nullities rise to three, with seven projective maps on each
anchor-type edge. Rank-one, rank-two, and rank-three maps coexist. There is no
canonical C13 coordinate to carry into the full symmetry problem. This is the
same exponent-two degeneracy family already encountered in flow bookkeeping,
real characters, and conjugation.

### F5 and F7: semisimple but no global quotient

The shared-boundary comparison construction still works and global triangle
coherence still selects exactly one strict section—from `3125` choices over
`F5` and `16807` over `F7`. But the resulting coordinate on the duplicate
filling is not a one-dimensional character of its full automorphism group.
Maschke splitting is irrelevant because there is no equivariant quotient to
split.

### F3: quotient created, section obstructed

Only in characteristic three does the pairwise-selected coordinate become a
valid character of every filling's full isotropy group. The same modular
resonance makes the duplicate representation indecomposable: its group order
is twelve and all 81 possible section vectors contain zero equivariant
splittings. Thus `F3` produces a nonsplit one-dimensional quotient.

The complex counting-Hilbert carrier then splits that quotient covariantly by
uniform-fiber adjoints. Across all `243`
tested `F3` labels over the three fillings and every automorphism, covariance
failures are zero.

## Interpretation

On this complete finite support, the structural sequence is

```text
F2:  too degenerate to select the coordinate
F3:  full-symmetry quotient exists but is modular and nonsplit
F5/F7: pairwise coordinate exists but full isotropy rejects it
C:   the F3 quotient splits naturally on the Hilbert carrier
```

This is real selection pressure for the `Z3/F3` decoration used by the model.
It is not yet a derivation of quantum mechanics: the complex orthonormal
counting carrier remains a named bridge, and only four characteristics on one
finite filling census have been classified.

## Gates

| test | status |
|---|---|
| input_F3_retract_obstruction_gate_passes | PASS |
| every_prime_rebuilds_four_dimensional_cycle_spaces | PASS |
| F3_scan_reproduces_one_unique_strict_section | PASS |
| F3_scan_reproduces_only_the_order_twelve_nonsplitting | PASS |
| prime_to_isotropy_order_controls_always_split | PASS |
| at_least_one_modular_case_nonsplits | PASS |
| F3_modularity_creates_a_full_symmetry_character_but_obstructs_its_section | PASS |
| F5_and_F7_pairwise_coordinates_fail_the_duplicate_fillings_full_symmetry | PASS |
| F3_is_the_only_scanned_prime_with_a_global_symmetry_covariant_coordinate | PASS |
| complex_uniform_fiber_Hilbert_split_is_covariant_for_every_globally_anchored_prime | PASS |
| F2_exponent_degeneracy_destroys_unique_rank_one_anchoring | PASS |
| scan_does_not_claim_characteristic_resonance_derives_quantum_theory | PASS |

Reproduction:

```text
python working/support_decoration_characteristic_isotropy_resonance_gate.py
```
