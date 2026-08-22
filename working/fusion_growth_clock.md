# The clock from twists: time as a property of non-abelian matter

**Script:** `working/fusion_growth_clock.py` (numpy only, 16 checks, <1 min).
**Status:** narrowing-programme experiment 1 (of the CST→QG toy-model sequence).
NOT in the suite; no paper claims.
**What it welds:** the clock-core theorem of `qsg_consistency.tex` (J-closure +
complex peripheral eigenvalue ⇒ canonical rank-2 clock; arrow of time = quantum
phase) with the E3c twist sector (`fusion_e3c_chiral.py`: Dehn-twist layerings
acting on the conserved center span with topological-spin eigenvalues).

## The measurable

Pairing a solid-torus filling with its ℓ-times-twisted partner closes the
manifold into a lens space. The normalized invariant sequence

  g(ℓ) = Σ_{i∈Z(C)} d_i² θ_i^ℓ / Σ d_i²   (g(0) = TV(S²×S¹) = 1, g(1) = TV(S³))

is the autocorrelation of the growth transfer on the conserved sector; its
frequency content is the transfer's spectrum.

## Findings (all machine-verified)

1. **Fibonacci has a clock and its tick is the topological spin.**
   g = (1, 0.2764, 0.7236, 0.7236, 0.2764), period 5 exactly; Hankel rank 3;
   recurrence roots **{1, e^{±4πi/5}}** — the doubled spin, on the nose.
   Vandermonde decomposition: g(ℓ) = 0.6·1 + 0.2·θ^ℓ + 0.2·θ̄^ℓ — a rank-1
   *frozen* sector plus a J-closed conjugate pair with equal real weights:
   exactly the clock-core structure of the consistency paper, realized by
   geometry. (Note both lens values are the two Galois branches (5∓√5)/10 —
   the same pair that ran through the whole Krein arm.)
2. **The clock survives Galois.** Lee–Yang: rank 3, roots {1, e^{∓2πi/5}},
   values swapped. A non-unitary universe still has a dial — but the chiral
   rung showed its probabilities are negative: a clock without trustworthy
   odds.
3. **Exponent-2 pointed universes are timeless.** Vec_Z2 (toric-code spins)
   and Vec_Klein: rank 2, all roots real {1, −1} — a period-2 parity, not a
   phase clock. g = (1, 1/D², 1, 1/D², …).
   **SCOPE CORRECTION (2026-08-17, `decoration_selection_prescan.py`):** the
   original claim "clock ⟺ non-pointed" was overclaimed — it was tested only
   on exponent-2 groups. Abelian groups of exponent > 2 *do* have clocks
   (Z3: period 3; Z4: period 4, roots {1, ±i, −1} — the drafting arm's Z4
   decoration is thereby clock-capable) while still not expanding.
4. **Dichotomy (corrected):** a growth universe has a clock ⟺ its doubled
   spins are complex ⟺ (abelian case) the group has exponent > 2, or the
   category is non-pointed. This is the *same* complex-spin condition as the
   E3c mechanism theorem (twist-completability of the center).
5. **Hand vs dial.** The dial is orientation-blind: g(ℓ) = g(−ℓ) exactly
   (mirror invariance of TV = |RT|²) — the *arrow* of time is invisible in
   doubled invariants. The hand lives in the chiral half: the Gauss-sum
   phases arg(Σ d_a²θ_a^ℓ) advance nontrivially at Fibonacci
   (7π/10, −3π/10, …) and are frozen in {0, π} for pointed inputs. Combined
   with the Krein-arm result (chiral growth is probabilistic iff unitary):
   **an arrow of time requires a chiral-unitary matter sector.** Fibonacci
   qualifies; Lee–Yang has a dial but no lawful arrow; pointed categories
   have neither.
6. **Geometric certification.** The layered-solid-tori family (depth ≤ 2)
   realizes exactly the model value sets as its pairing spectra:
   Fib {1, 0.2764, 0.7236} rank 4; LY same set rank 4; Z2 {1, ½} rank 3;
   Klein {1, ¼} rank 3. The growth-built conserved sector has transfer
   spectrum {1, 1, θ, θ̄} — the peripheral shell of the consistency
   formalism, built out of tetrahedra.

## Programme reading

This closes the fourth link of the narrowing chain:

  forced decorations → conserved charges → topological substrate →
  **clock from chirality**

and answers one "why is the universe like this" question at toy level:
*time flows because the matter sector is non-abelian with complex topological
spin; the tick is the spin phase; the dial is doubled (orientation-blind);
the arrow is chiral, and therefore only available to unitary matter.* The
smallest growth universe with a clock is Fibonacci.

## Caveats

- The scalar sequence g(ℓ) is the model-side (doubled modular data) object;
  its geometric realization is certified through the value sets and ranks of
  the layered family, not by an iso-canonical geometric orbit sequence (the
  flag-iso ambiguity makes single-orbit scalar sequences convention-laden;
  the value-set + rank certification is iso-invariant).
- "Arrow requires chiral-unitary matter" combines this script's checks with
  the Krein-arm chiral no-go; it is a programme-level synthesis, not a single
  theorem yet — a good candidate for formalization.
- Pointed spins taken as toric-code / χ_p(q) standard data (trivial cocycle);
  twisted (double-semion-type) pointed inputs have complex spins in higher
  groups and would be an interesting boundary case for the dichotomy.

## Next in the narrowing sequence

2. **Growing-tier cosmological toy** (rank growth = expansion, entropy = log
   rank, clock riding the growth).
3. **h_σ locality experiment** (shape-dependent couplings: do consistency
   defects propagate causally?).
4. **Category-selection theorem** (growth axioms + interference + minimality
   ⇒ Fibonacci-like matter).
