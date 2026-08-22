# Defect fields: hardened screening, free superposition, and the informationally flat fixed point

**Script:** `working/fusion_defect_fields.py` (numpy only, 11 checks, ~2 min;
loads the engine + log of `fusion_growth_lightcone.py` at runtime — deliberate
exception to the copy convention, the two form one experimental unit).
**Status:** narrowing-programme experiment 4. NOT in the suite.

## Findings (all exact)

1. **The fixed point is informationally flat.** Connected correlators of the
   fixed-point measure vanish exactly (1e−15) for *every* pair of distinct edge
   classes — zero correlation length — except parallel classes (isotopic
   curves 12/12′, 23/23′), which are *perfectly* correlated: C = p(1−p) with
   uniform p = φ²/D², and μ(labels differ) = 0. Correlation = isotopy identity,
   never distance. The correlation metric of the exact fixed point is
   degenerate.
2. **Screening hardened.** Exact one-point screening of buried potentials
   holds at Vec_Z2 (pointed control, 1.1e−16) and at a second burial site
   ((1,5), consumed by the far flip, 8.9e−16). Smearing weights: golden
   {0, 1/φ², 1/φ, 1} at Fibonacci vs deterministic {0, 1} at Z2 — **smearing
   is a d > 1 quantum effect**. Second-site influence is a function of exactly
   that flip's five output edges (sharp cone, no proper subset).
3. **Free superposition.** Two buried fields compose exactly multiplicatively,
   v′ = (1+ε₁f₁)(1+ε₂f₂)v (9.3e−17), and one-point screening persists with
   both on.
4. **No interaction.** Cov_μ(f₁, f₂) = 0 exactly and cross-cone connected
   deviations vanish exactly — even though the two cones contain a perfectly
   correlated parallel pair (old-12 in one, 12′ in the other), the smearing
   functions close that channel. Buried defect fields on disjoint cones are
   free *and* uncorrelated.

## Verdict for the geometry fork

Emergent distance **cannot** come from buried defects at the exact fixed
point: space there is informationally flat, and defects neither correlate nor
interact. All metric information resides in the causal-cone combinatorics of
the log. The geometry problem is now precisely located: it requires boundary
(unburied) potentials, overlapping cones, or a sustained departure from the
fixed point held open across many events — the genuine h_σ RG, now with exact
scaffolding (cones, screening, free superposition) to measure against.

## Caveats

- One log, one geometry; the flatness/screening/freeness statements are exact
  *instances*; the lemma-level proofs (rank-1 scalar replacement for disjoint
  supports; tube-algebra argument for adjacent ones) are sketched in
  `fusion_growth_lightcone.md` and remain to be written out.
- "No interaction" is at the level of a single pair of disjoint cones;
  overlapping cones (sequential consumption of shared edges) are untested —
  and are exactly where interaction *should* first appear.
