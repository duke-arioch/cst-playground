# The expanding ledger: growing-tier consistency, entropy from matter, the second law from append-onlyness

**Script:** `working/fusion_growth_expansion.py` (numpy only, 13 checks, ~1 min).
**Status:** narrowing-programme experiment 2 (after `fusion_growth_clock.{py,md}`).
NOT in the suite; no paper claims.
**Fork addressed:** which consistency tier is the universe in? Stationary-exact
growth is topological (frozen rank, a clock going in circles, no accumulation);
the *growing* tier (isometry chains — the structure behind the abundance result
that falsified T6) is where a universe can have a history. This experiment builds
the minimal growing-tier fusion system and measures expansion, entropy, and the
second law from the axioms up.

## Track A — pair creation as growth (closed form, exact)

Interface = n τ-anyons on the disk; V_n = fusion-path space. Growth event =
creation of a τ pair from vacuum (coevaluation): ι: V_n → V_{n+2} with
amplitudes √(d_x/(d_τ d_c)).

1. **The isometry is exact, and its normalization is the golden identity**
   1/φ² + 1/φ = 1. Residual 0.0 — machine zero, not merely small. Append-only
   matter creation is *automatically* an isometry chain: the growing tier is
   realized by fusion data with no tuning.
2. **The Fibonacci sequence is the expansion profile**: dim V_n = 1, 1, 2, 3,
   5, 8, … The K = 𝟙 family gives exact all-stage consistency with strictly
   growing rank (1, 2, 5, 13, 34, 89, 233 along the even chain) — no truncation
   drift, unbounded growth.
3. **The second law is the append-only property.** For *any* coherent kernel
   family, K_n = T_n†K_{n+1}T_n forces rank K_n ≤ rank K_{n+1} (two-line
   theorem: the rank of a pullback cannot exceed the rank of what is pulled
   back; sampled here on random full- and deficient-rank PSD kernels). Log-rank
   entropy is monotone along growth. This thermodynamic arrow is *distinct
   from* the chiral clock arrow of experiment 1.
4. **Entropy rate = log of the quantum dimension**: S_n grows linearly with
   slope log φ = log d_τ per created pair (0.4812103 vs 0.4812118 at n = 14).
   Quantum dimension *is* the entropy of expansion.
5. **Pointed universes do not expand.** Abelian fusion is deterministic — one
   path, dim V_n ≡ 1, S ≡ 0 forever. Expansion ⟺ non-abelian matter
   (log d > 0): the *same* dichotomy that produced the clock.
6. **The clock rides the expansion.** The last-pair monodromy has the complex
   spectrum {e^{2πi/5}, e^{−4πi/5}} at every stage with Fibonacci-growing
   multiplicities — and the freshly created pair is an *exact* clock
   eigenstate: M(ιv) = e^{2πi/5}(ιv) to 2e−16. **Pair creation winds the
   clock.**

## Track B — the geometric rank ladder (Δ-complex engine, E3c lineage)

Along one append-only log: ball → refinements → self-closure (1-vertex torus)
→ twist layerings:

- **Refinements do not expand**: the 1-4 subdivided ball has *exactly* the
  base-tet state; distinct logs to the same sphere agree (rank 1).
- **Topology-change and chirality events do**: rank jumps 1 → 3 at the
  self-closure, → 4 = |Z(Fib)| after one layering, then **saturates** — a fixed
  interface has finite capacity. Unbounded expansion needs unbounded topology
  or matter (Track A).
- **Pointed control stalls below capacity**: Vec_Z2 ladder (3, 3, 3) < 4 =
  |Z(Vec_Z2)| — without dyonic matter, pointed universes cannot even fill their
  interface (the E3b/E3c mechanism, read thermodynamically).

## Programme reading

The narrowing chain now reads:

forced decorations → conserved charges → topological substrate → clock from
chirality → **expansion + second law from append-only non-abelian matter**.

New toy-level answers to "why is the universe the way it is":
- it expands because its matter is non-abelian (entropy rate = log d per pair);
- it obeys a second law because its history is append-only (rank monotonicity
  is a theorem, not a postulate);
- its two arrows of time — thermodynamic (rank) and chiral (phase) — have one
  common source, and the clock's eigenstates are the created pairs themselves.

## Caveats

- "Expansion" here is Hilbert-space (capacity) growth — the histories-space
  analogue of cosmological expansion. Geometric-volume growth and locality are
  the next fork (h_σ experiment).
- Track A creates pairs at the end of the anyon line (a positional convention);
  bulk insertions differ by braiding, which is unitary and rank-preserving, so
  the rank/entropy statements are position-independent — but this is argued,
  not machine-checked.
- The A5 second-law check samples pullback families; the general statement is
  the two-line rank inequality plus the abundance result (extensions exist);
  worth a formal write-up together with the little theorem.
- Track B pins are at one base gluing and depth ≤ 2 (saturation observed at
  the E3c-established ceiling); genus > 1 capacity growth (Verlinde ladder,
  dim V(Σ₂) = 25 for the Fibonacci double) is model-predicted but not yet
  geometrically realized — a natural extension.

## Next in the narrowing sequence

3. **h_σ locality experiment**: shape-dependent couplings (the covariant
   spatially-varying-coupling knob from the register-factorization theorem) —
   do consistency defects propagate with a light cone? This is the
   geometry-emergence fork.
4. **Category-selection theorem**: growth axioms + genuine interference +
   minimality ⇒ Fibonacci-like matter.
