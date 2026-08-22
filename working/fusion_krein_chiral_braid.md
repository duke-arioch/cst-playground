# Chiral braid growth: the forced Krein kernel and the irreducibility no-go

**Script:** `working/fusion_krein_chiral_braid.py` (numpy only, 21 checks, ~2 s,
fully closed-form — no state-sum engine).
**Status:** Krein-arm experiment IV, the arm's terminal rung. NOT in the suite.
**Prequels:** `krein_jordan_consistency.{py,md}` (little theorem),
`fusion_krein_leeyang{,_torus,_chiral}.{py,md}` (doubled growth is self-protecting).
**Trigger:** Bateman & Turok, arXiv:2607.00096.

## The model

The doubled-growth experiments proved TV growth cannot host physical-sector
ghosts (TV = |RT|²), so chirality is the only door left. Minimal chiral growth
system: four τ anyons on the boundary disk, total charge 1, state space = the
2-dim fusion-channel space; append-only growth events = braidings of adjacent
anyons (worldline crossings in the causal log — exactly the events the TV double
cannot see). Closed-form data, validated in-script:

- F² = 1 at both categories (branch √φ′ = +i/√φ);
- R-phases from the ribbon relation: Fib (e^{−4πi/5}, e^{3πi/5}) with
  θ = e^{4πi/5}; Lee–Yang (e^{2πi/5}, e^{πi/5}) with θ = e^{−2πi/5} — the Galois
  images;
- Yang–Baxter B₁B₂B₁ = B₂B₁B₂ exact at both categories (B₁ = R, B₂ = FRF).

## Findings (all machine-verified)

1. **The consistent kernel is FORCED to be Krein.** The joint consistency
   equation for the braid events (B†ρB = λρ, both generators) has at Lee–Yang a
   solution space of real dimension 1: ρ = G = diag(1, −1), λ = 1, nothing at
   λ = −1. Hand derivation: F^H G F = G with F_LY forces g_τ = −g₁ exactly.
   First growth system in the programme whose kernel is indefinite *by
   necessity*. Fibonacci control: same dimension count, kernel = 𝟙 (PD), and the
   dynamics is honestly unitary; at LY it is non-unitary at O(1)
   (|B₂^H B₂ − 𝟙| = 4.12) yet exactly G-pseudo-unitary — Krein-unitary growth,
   the chiral counterpart of the torus experiment's metric-adjoint co-isometry.

2. **Per-event ghost parities exist** — the little theorem in action: each
   generator is diagonalizable with unimodular spectrum, so each has its own
   conserved fundamental symmetry (κ₁ = G for B₁; κ₂ = FF^H G for B₂, the
   G-orthogonal spectral-projector construction).

3. **THE NO-GO.** The commutant of {B₁, B₂} is scalar (the braid representation
   is irreducible — machine nullspace, real dim 2 = C·𝟙). The only candidate
   conserved parities are ±𝟙, and ±G is indefinite: **no conserved ghost parity
   exists for the full growth dynamics.** Schur's lemma closes the
   Bateman–Turok escape: their mechanism requires a symmetry commuting with the
   dynamics (their κ: Ω ↔ Υ commutes with the O(1,1) Hamiltonian), and braiding
   structurally leaves no room for one. Displayed: [κ₂, B₁] has norm 2.54.

4. **The physical consequence.** With ρ = G diagonal, channel readouts are
   *exactly decoherent* (zero cross terms), total measure ⟨ψ, Gψ⟩ = 1 is
   conserved along every growth word (pseudo-unitarity — B–T's "conservation of
   probability" survives), but the family has a genuinely negative member:
   min p_τ = −16.94 over words of length ≤ 5. Fibonacci control: the same
   readout family is a proper probability. Negative quantum measure with no
   protecting symmetry — the Lee–Yang non-unitarity is unrescuable in growth
   form.

5. **Tie-in:** κ = G = diag(channel sign) is conserved by the same-pair braid
   B₁ and mixed by the F-transported braid B₂ — the channel-space avatar of the
   E3c model pin ("conserved by T_double, mixed by S").

## The arm's closing dichotomy

- **Doubled (TV) growth is self-protecting:** TV = |RT|² is a built-in ghost
  parity; ghosts confined to the ambient metric; positivity emerges on-sector
  at every tested topology. No parity needed.
- **Chiral (RT-type) growth is probabilistic iff the input category is
  unitary.** For non-unitary input the kernel is forced Krein, per-event
  parities exist but cannot be shared, and readout measures go negative.
  The Bateman–Turok mechanism is available to a growth system **iff the
  dynamics' commutant contains a fundamental symmetry** (the little theorem's
  condition) — and append-only braiding, being irreducible, never satisfies it.

Programme moral: Bell-causal growth doesn't merely tolerate the Hilbert-space
axiom — in doubled form it *manufactures* positivity, and in chiral form it
*polices* it (unitary input or negative measures, no third option via hidden
parities). That is a sharper statement than the one we started the arm with.

## Caveats

- Channel-space minimal model, not a framed 3d state sum; braid events as
  causal growth events per the programme's event-sourcing frame.
- n = 4, charge-1 sector (dim 2) only; higher sectors are expected irreducible
  (the no-go should strengthen) but are not checked.
- "Braid rep irreducible" is verified for this instance; the general no-go
  statement should be phrased "whenever the realized braid rep is irreducible"
  — reducible edge cases (e.g. pointed categories, where braiding is abelian)
  fall back to the per-sector analysis, where the abelian case has definite
  1-dim sectors anyway.
- The λ-scan covers the Hermitian shells λ = ±1 (unimodular eigenvalue products
  with Hermiticity force real λ); non-Hermitian kernel families are outside the
  decoherence-functional formalism.
