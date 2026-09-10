# Decorated-append support/fiber gate

## Decision

**PASS (clean support-nonselection theorem).** Under the established edge-first `F3^2` archive, conservation does not remove any legal undecorated causal-set append from support.

## Exact factorization

For every maximal append `C -> D`, old Hasse edges persist and the only new Hasse edges form a star from the maximal elements of the precursor to the newborn event:

`E(D)=E(C) disjoint-union E_new`.

If `k=|E_new|`, restriction of the child archive to the parent has fiber

`res^(-1)(a)=G^k`, hence `|res^(-1)(a)|=9^k`.

It is never empty: setting every new edge label to zero is a canonical extension. The exact census checked 5231 legal appends through 5 parent events and found 0 empty core fibers.

The new-star incidence map is injective because its old-source rows contain an identity matrix. Thus this is not a hidden degeneracy: each new-edge assignment gives a distinct public incidence increment.

## Probability is separate from support

The D45 normalized Haar preparation gives each of the `9^k` assignments weight `9^(-k)`, so every geometry child's conditional decoration mass is exactly one. Unequal fiber cardinalities therefore do not bias geometry.

If raw cardinality is instead adopted as a weight, the diamond control shifts a uniform geometry prior by exact TV `92/177`. But this is the explicit endpoint factor `9^(Delta |E|)`—a choice of measure, not a consequence of conservation. Its unnormalized path product is refoliation independent across 3645 tested squares, with 0 failures; row-normalized dynamics would still require the D48 harmonic condition.

## Stronger controls

- Requiring every old incidence charge to remain fixed forces all new labels to zero, yet still leaves one extension for every geometry child.
- Requiring the naive total unsigned charge to remain fixed leaves `9^(k-1)` extensions for `k>0` and one for `k=0`; again no geometry child is removed.
- Supplying a nonzero newborn charge does remove isolated births (`k=0`), but that target charge is new state/law data rather than something derived from the archive.
- The fresh graph-cycle rank is exactly `k-c`, where `c` is the number of parent Hasse-graph components touched by the new star. Cycle-closing and non-cycle-closing births both retain nonempty fibers.

## Consequence

The core decorated conservation law is a surjective lift of vanilla CST kinematics, not a selector of geometry support. A parameter-free backreaction cannot come merely from asking whether decorations extend: they always do. Any support-level geometry coupling must add a physical exclusion principle—such as a selected charge sector, nonzero-flux requirement, bounded resource, or another compatibility condition—and that principle must be justified independently.
