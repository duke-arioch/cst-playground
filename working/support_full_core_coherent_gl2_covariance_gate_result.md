# Full-core coherent `GL(2,3)` covariance gate

> **Subsequent D55/C58 resolution.** The minimum intrinsic joint-covariant
> carrier has 24 characters and an Abelian five-sector commutant; preserving
> the complete old tensor frame instead requires 241 characters.

## Decision

**THE C57 `M4 tensor M4` CARRIER IS NOT AN INTRINSIC FULL-CORE CARRIER.**

The 16 tensor-product character rays are faithful—they span all six dual
holonomy directions—but full decoration-basis covariance is much stronger
than faithfulness. Of the 48 internal `GL(2,3)` transformations, only two
preserve the character set even up to a common projective character shift:

```text
identity,
exchange of the two chosen F3 components.
```

All other 46 transformations fail. The best-overlap histogram is
`{3: 4, 4: 18, 5: 8, 7: 12, 8: 4, 16: 2}`. In particular, both the elementary shear
`((1,1),(0,1))` and a sign change of one component fail.

## Why this is an exact obstruction

The full holonomy group is Abelian and the 16 carrier weights are distinct.
Every weight space is therefore one-dimensional. A unitary intertwining an
internal basis change must permute the transformed characters into the
original set, possibly after one common character translation corresponding
to an overall projective phase.

Because zero is among the transformed characters, any successful translation
must be the negative of one of the 16 original characters. The gate exhausts
those 16 possibilities for every one of the 48 matrices using exact `F3`
arithmetic. No numerical tolerance or chosen Kraus completion enters.

## Correction to C57

C57 remains a correct conditional theorem **after a decoration-component
frame has been supplied**. Relative to that frame, its noncommutative
`S4` commutant, strict-refoliation obstruction, and informative center quotient
are valid.

What must be withdrawn is the stronger interpretation that `M4 tensor M4`
or its four-sector center is intrinsic to the full `F3^2` decoration. The
tensor product selected coordinate axes and scalar branch simplices that the
existing `GL(2,3)` chart principle does not preserve.

This does not prove that coherent full-core carriers are impossible. The
regular carrier on all 729 characters is an immediate covariant upper bound.
The unresolved problem is the smallest character multiset closed jointly
under internal `GL(2,3)` and causal `S4`, and the invariant/refoliating algebra
on that corrected carrier.

## Premortem verdict

Check 3 is **FLAGGED**: the direct tensor split was a modelling decision that
cannot be promoted to intrinsic physics. In accordance with the stopping
rule, the gate records the correction and does not silently build or adopt an
enlarged carrier. The other six checks are clean.

Reproduce with:

```text
python working/support_full_core_coherent_gl2_covariance_gate.py
```
