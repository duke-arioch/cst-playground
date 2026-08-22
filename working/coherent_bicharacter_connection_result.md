# Coherent newborn growth and the Z3 bicharacter connection

## Motivation

The previous tests bracketed the naive dynamics:

- unrestricted CP instruments close every diamond by erasing the input;
- repeated full-memory Lüders instruments retain information but are
  path-dependent.

The minimal middle class keeps the growth pure and local.  Each birth adds its
new memory factor, applies the minimal Lüders Stinespring dilation only to
that factor, and retains the outcome record.  The ancestral memory is not
remeasured or discarded.

For a newborn factor with POVM effects `E_x(lambda)`, define

```text
V(lambda) = sum_x sqrt(E_x(lambda)) tensor |x>_record,
G(lambda) = I_ancestor tensor V(lambda)|+>_newborn.
```

The pulled-back record observable is exactly `E_x`, and `G` is an isometry.

## Product coherence control

The full-top factor is `M3` with a nine-dimensional record; the partial-top
factor is `M2` with a three-dimensional record.  The two spectator-diamond
paths are tensor products in opposite orders.  After the canonical swap of
the record-bearing newborn blocks they agree for every `lambda`.

Across `lambda=0,0.01,...,1`, the maximum residuals are

```text
record-bearing factor swap       6.94e-18
pulled endpoint effects           7.78e-16
Stinespring/path isometries        2.45e-15
record Born probabilities          5.56e-16.
```

This is the non-erasing coherent null model.  It closes exactly but contains
no interaction and leaves `lambda` free.

## Minimal top-symmetric entangling deformation

Index each full-top qutrit character basis by `f in Z3` and the two partial
carrier states by `p in {0,1}`.  Let `Z|f> = omega^f |f>`.  When a partial top
is born, apply

```text
C_P(k) = product_(full tops i already present) Z_i^(k p),
k in Z3.
```

This rule treats every full top identically.  If a new full top is born before
the partial top, it participates in `C_P`; if it is born afterwards, it does
not.  The exact interchanger between the two causal orders is therefore

```text
R_k(f,p) = omega^(k f p).
```

The three couplings are

```text
k=0: trivial product connection,
k=1: oriented bicharacter connection,
k=2: its complex-conjugate partner.
```

The repaired mixed diamond closes for all 101 `lambda` values and all three
couplings with maximum residual `1.40e-16`.  The two nontrivial interchangers
are genuinely nonidentity (`max|R-I|=sqrt(3)`).

## Coherence and causal-symmetry audits

The construction passes the following exact finite checks:

1. **Full-top permutation symmetry.**  The coupling depends on the symmetric
   sum of all full-top character labels; the two-full-top swap residual is
   exactly zero.
2. **Middle reflection.**  The causal swap acts affinely as `f -> 1-f` and
   `p -> 1-p`.  It changes `R_k` only by a product of global, full-only, and
   partial-only phases--a 2-coboundary.  Residual: `6.50e-16`.
3. **Cocycle condition.**  The extension
   `sigma_k((f,p),(f',p'))=omega^(k p f')` is a normalized `Z3^2` 2-cocycle.
   Residual: `6.50e-16`.
4. **Hexagon/bicharacter condition.**  The phase is additive in each label, so
   it sews consistently across multiple births.  Residual: `6.50e-16`.
5. **Orientation pairing.**  `R_1^*=R_2` to `6.48e-16`.

These identities show that the connection extends beyond one isolated
diamond: it is compatible with tensor-product association and arbitrary
permutations of parallel full tops.

## What is new, and what is not yet derived

This is the first tested non-erasing interacting growth rule in the funnel
that closes the mixed causal diamond.  The interaction is not an arbitrary
late unitary: it is the local comparison map forced by whether a full top is
present when the partial event couples to the symmetric full-top memory.

The result supplies a concrete amplitude-level connection over causal-growth
histories, with discrete cohomology/connection label `k in Z3`.  It also explains
why the previous full-memory Lüders rule failed: that rule repeatedly measures
ancestral factors, whereas the coherent rule measures only new degrees of
freedom and transports their relative phase.

The scope remains important:

- newborn-only locality is a modelling postulate, not yet derived from CST;
- the bicharacter family is the minimal clock-phase deformation, not a
  classification of all covariant pure instruments;
- the consistency equations do not select `lambda`;
- causal reflection preserves each `k` up to gauge, while antiunitary complex
  conjugation exchanges `k=1` and `k=2`.

## Next gate

The overlapping mixed-diamond sewing problem has now been completed.  Two
partial tops on `{m0,m1}` and `{m1,m2}`, together with a full birth, produce six
growth orders.  All nine support-coupling pairs are flat around the order
hexagon, while causal reflection leaves the three diagonal assignments
`(0,0),(1,1),(2,2)`.  Hence the nonzero classes survive but carry no curvature
in the diagonal model.

The revised next gate is support-sensitive and noncommuting: derive the
intersection pairing of the two partial cycles from the incidence data, assign
complementary Weyl actions to overlapping supports, and test the resulting
third interchanger in the colored Yang--Baxter sewing relation.

Machine source and certificate:

- `coherent_weyl_interchanger.py`
- `coherent_weyl_interchanger.json`
- `overlapping_partial_sewing.py`
- `overlapping_partial_sewing.json`
