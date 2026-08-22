# Lee–Yang Turaev–Viro growth: exact Krein consistency with ghosts in the ambient space

**Script:** `working/fusion_krein_leeyang.py` (numpy only, 27 checks, ~5 s).
**Status:** fusion-arm experiment note. NOT part of the verification suite or the
frozen Layer-2 claim set; no paper claims depend on this.
**Trigger:** Bateman & Turok, arXiv:2607.00096 (Krein-space QFT, ghost parity);
companion abstract experiment `working/krein_jordan_consistency.{py,md}`.

## Question

E1 (`working/fusion_e1_fib_tv.py`) established exact all-stage consistency for the
Fibonacci TV growth system on the sphere sector. The Galois conjugate
`phi -> phi' = (1 - sqrt5)/2` turns Fibonacci into **Lee–Yang**: same fusion rules,
`d_tau = phi' = -1/phi < 0`, non-unitary, indefinite Grams — the state-sum world's
native "ghost theory." Does the growth system survive, and in what form?

Branch convention: `sqrt(phi') = +i phi^{-1/2}` (numpy principal branch) used
consistently in the symmetric-gauge 6j table (3-star becomes `-i sqrt(phi)`) and in
the half-density factors. All squared/bilinear quantities land back in Q(sqrt5) and
are branch-independent.

## Findings (all machine-verified)

1. **Every structural E1 property survives Galois conjugation exactly** (residuals
   ~1e-15): bubble identity (`sum ddd 6j^2 = D^2_LY`), interface count 15,
   1-4 filling equivalence, independent-move exchange, filling-independence of
   same-interface logs, transfer factorization. As predicted: these are identities
   in Q(sqrt5), and conjugation is a field automorphism.

2. **THE VERDICT: consistency survives, but it is Krein (bilinear), not Hilbert
   (sesquilinear).** On both vertex-burying shells (vertex swap, pillow return):

   - bilinear form `T^T (w_a w_a^T) T = lambda w_b w_b^T` **exact** (resid 3e-16),
     `lambda = 1/D^2_LY = 0.723606797750`;
   - Hermitian form `T^H (w_a w_a^H) T ~ w_b w_b^H` **fails at O(1)**
     (rel. residual 0.991);
   - Fibonacci control: both forms coincide and are exact (the failure is physics,
     not harness).

   **Galois-pair certificate:** `lambda_F = 0.276393...` and `lambda_LY = 0.723606...`
   are the two roots of `5x^2 - 5x + 1 = 0`; their sum is exactly 1.

3. **Ghosts in the ambient space, positive physical sector.** The ambient boundary
   metric `diag(prod_e d_e)` on the 15 admissible tet labelings is indefinite,
   signature **(5, 10)**. Yet the physical (consistent-kernel, rank-1) sector has
   positive bilinear norm:

   `w.w = 25 - 10 sqrt5 = 2.639320... > 0`,

   the exact Galois conjugate of the Fibonacci value `25 + 10 sqrt5` (checked; the
   two sum to exactly 50). **This is the Bateman–Turok mechanism realized by a
   growth system: positive probabilities on the physical sector inside an
   indefinite state space — with the positivity *emerging* on-sector rather than
   being assumed axiomatically.**

4. **Ghost parity: fundamental but not conserved.** `kappa_tau = (-1)^{# tau edges}`
   is a fundamental symmetry of the ambient metric (`G kappa > 0`). It is trivially
   conserved by the pillow composite (which is label-diagonal — all six boundary
   edges retained; not a probe), and **genuinely NOT conserved** by the vertex-swap
   composite (rel. residual 1.57): tau-parity is not a fusion grading (Fib/LY have
   trivial universal grading group). Consistent with the little theorem of the
   companion note: positivity here doesn't need a conserved ambient parity because
   the physical sector is 1-dimensional with positive norm.

## Interpretation

- The three-tier consistency story (growing / stationary / topological) extends to
  non-unitary spherical data: exactness again holds *because the sector is
  topological*, and the mechanism (bubble identity) is Galois-covariant. What
  changes is the **inner-product category** of the consistency: Lee–Yang growth is
  a Krein-consistent, not Hilbert-consistent, system — the first concrete growth
  instance living in the sector that qsg_consistency's PSD classification excludes.
- Strong positivity fails (indefinite ambient Gram) yet the physical sector is
  positive: a growth-native example of "positive on physical events without strong
  positivity" — the exact weakening Bateman–Turok argue for in QFT, relevant to the
  S–S requirement of strong positivity for the Caratheodory–Hahn–Kluvanek
  extension. (Programme-level observation only; no paper claim.)

## Caveats

- Sphere sector only; the rank-1 physical sector makes positivity questions almost
  degenerate here. The **decisive** experiment is the torus: Lee–Yang has
  |Z(LY)| = 4, sectors of dim 2, where (a) the sector Gram can be genuinely
  indefinite and (b) conserved-vs-time-dependent ghost parity becomes a real
  question (the dichotomy's growth test). Requires porting the E2 stack/closure +
  flag-iso machinery to complex dtype — next session's target.
- Half-density convention used on these shells mirrors E1 check 8 exactly and is
  valid there (vertex-burying 3-1 compositions, per the round-7 scope correction);
  the elementary-move exponent audit at LY has not been rerun.
- The bilinear-vs-sesquilinear statement is gauge-dependent in phrasing (a complex
  diagonal gauge moves phases around); the invariant statement is that the
  consistent pairing is the TV double pairing, which at LY is symmetric-bilinear
  with indefinite real form, not Hermitian-PSD.

## Next

1. **Lee–Yang torus (E2-conjugate):** sector Gram signature at rank 2; tube-algebra
   sectors vs Z(LY); conserved ghost parity on a dim-2 sector — the dichotomy test.
2. Elementary-move exponent audit at LY (does full density stay uniquely selected
   under conjugation? presumably yes, by Galois covariance of the selection zeros).
3. Krein version of the growth-decoherence GNS (which covariant events are
   ghost-symmetric) — connects back to the abstract toy.
