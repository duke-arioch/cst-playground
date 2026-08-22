# The light cone from the log: locality, screening, and pinned couplings

**Script:** `working/fusion_growth_lightcone.py` (numpy only, 14 checks, ~30 s).
**Status:** narrowing-programme experiment 3 (geometry fork; after clock and
expansion). NOT in the suite; no paper claims.
**The knob:** the register-factorization theorem's shape-dependent couplings
h_σ — a label-dependent factor (1 + ε·[σ_a = τ]) applied at one edge, one
stage, of a growth log on a two-pole sphere interface (ε = 0.2).

## The mechanism (exact, not statistical)

A local potential is a diagonal operator; a growth event's transfer constrains
retained edges by identity. Therefore the potential **commutes exactly** with
every event that does not consume its edge — and influence spreads *only* at
consumption, by exactly the consuming event's output support. Refinement
events (1-3 moves) consume nothing and can *never* propagate influence;
propagation happens only at flips and burials. **The light cone of a
perturbation is the consumption-overlap causal structure of the log itself.**

## Findings (all machine-verified, mostly exact)

1. **Geometric Bell causality** (checks 3–5): the potential commutes to
   machine zero with a far refinement AND with a far *consuming* flip;
   perturb-then-grow = grow-then-perturb through the whole far side (5.6e−17).
2. **Point support survives far growth** (check 6): after two far events, the
   influence is the original potential at (0,4) *verbatim* (fit residual
   8.5e−16; every other single-edge fit fails at ≥ 0.73), and it is visible in
   one-point functions (max deviation 0.067) while its edge is on the boundary.
3. **Propagation = consumption, with golden smearing** (check 7): the near
   flip consumes (0,4), and the influence becomes a *smeared diagonal
   potential* v′ = (1 + εf)v whose weights are exactly the golden conditional
   fractions **f ∈ {0, 1/φ², 1/φ, 1}**, with f a function of exactly the
   flip's five output edges {01, 02, 14, 24, 12′} — the cone, sharp (no
   proper subset suffices), grown by exactly one event support. No
   single-edge potential fits any more (min residual 0.68).
4. **Exact screening** (check 8, the unplanned discovery): once the
   potential's edge is buried, *every one-point function is unchanged*
   (deviations 7.8e−16) even though the state differs by 16%. The buried
   perturbation's imprint is **purely correlational and confined to the
   cone**: two-point deviations 0.0185 on cone pairs, 1.2e−15 off-cone. Bulk
   potentials radiate no one-point signal; their record lives in correlations
   on their light cone. (A no-hair-flavored statement, found by the machine.)
5. **Couplings pinned** (check 9): deforming d_τ → φ(1+ε) breaks the bubble
   identity — the engine of exactness — for every ε ≠ 0, linearly
   (f(0.05) = 0.144, f(0.1) = 0.317). The categorical values are the unique
   consistency point: coupling deformations are consistency defects — fields —
   and by 1–3 those propagate causally.

## Programme reading

The narrowing chain gains its locality link:

forced decorations → conserved charges → topological substrate → clock →
expansion + second law → **locality: the light cone is the log's causal
order, recovered exactly at the interface level.**

This is the CST premise re-emerging from the top of the tower: we put causal
order in at the bottom (append-only events) and got light cones out at the
interface — with three refinements no one ordered: only triangulation-changing
events transmit; buried sources are exactly screened from one-point
observables; and the smearing weights of propagation are golden conditional
fractions, i.e. the category's own data.

## Methodology lessons (recorded for the suite culture)

- A rank-based "∃W on the cone" certificate is **vacuous** whenever the
  state's Schmidt rank across the cone cut is full — it will happily pass any
  vector. Use explicit potential fits and function-of-labels tests instead.
- A commutation check of the form ‖T·D·v − v′‖ where v′ was *defined* via
  that same path is a tautology; the meaningful test is the non-existence of
  any local operator reproducing the influence elsewhere.

## Caveats

- One log, one perturbation site, Fibonacci only; the cone mechanism
  (retained-edge commutation) is category-independent, but the golden
  smearing weights and screening deserve a pointed-control and a second
  geometry before being called general.
- "Screening" is proven for one-point functions of the diagonal measure at
  this instance; the general statement (buried diagonal insertions are
  invisible to all single-edge marginals of the fixed-point measure) looks
  provable and is worth a lemma.
- Still not delivered: metric, dimension, curvature. The natural next fork is
  defect-field dynamics: iterate small h_σ deformations over many events and
  watch whether the induced two-point correlation structure defines an
  emergent distance (the h_σ RG / "time-is-local" test), now with the cone
  and screening results as exact scaffolding.
