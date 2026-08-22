# Lee–Yang torus: Galois-invariant superselection and Krein co-isometric growth

**Script:** `working/fusion_krein_leeyang_torus.py` (numpy only, 31 checks, ~30 s).
**Status:** Krein-arm experiment II (E2-conjugate). NOT in the suite; no paper claims.
**Prequel:** `fusion_krein_leeyang.{py,md}` (sphere). **Sequel:** `fusion_krein_leeyang_chiral.{py,md}`.

## Findings (all machine-verified)

1. **Superselection is arithmetic.** Interface 50, support 34 at both Fibonacci and
   Lee–Yang, with *identical zero sets sigma-by-sigma* — a nonzero algebraic number
   conjugates to a nonzero one, so the meridian-holonomy superselection pattern is
   Galois-invariant. Conserved-charge structure is field-theoretic bookkeeping that
   does not care about unitarity.

2. **Rank 2 with a positive definite sector Gram.** The 12 Aut(B0)-orbit fillings
   span rank 2 ≤ |Z(LY)| = 4, exactly as at Fib. Nonzero Gram eigenvalues are
   `6(1 ∓ 1/D²)`: {4.342, 7.658} at Fib, {1.658, 10.342} at LY — **both positive**,
   inside an ambient interface metric of signature **(25, 25)** ((18, 16) on the
   34-dim support). Galois certificates: the S³ entries 1/D² are the two roots of
   `5x² − 5x + 1` (sum 1); paired eigenvalues satisfy `6(1−s_F) + 6(1−s_LY) = 6`.

3. **Uniform Krein consistency: the metric-adjoint form.** The new load-bearing
   formulation found this session:

   `T^T M_a Z_a = M_b Z_b`, with `M = diag(∏_e d_e)` the bilinear TV boundary metric

   holds **exactly** (residual ~1e−16, c = 1: no vertex buried) on BOTH the pillow
   shell and a genuinely label-mixing **2-2 boundary flip** shell, at Fib (M ≻ 0:
   Hilbert co-isometry) and at LY (M indefinite: **Krein co-isometry**; the flip
   transfer has max |Im T| = 1.27, so sesquilinear pairings are gauge-fragile and
   the bilinear metric-adjoint statement is the invariant one). This subsumes the
   E1/E2 half-density statements: scope controls confirm the half-density kernel
   form still passes on the pillow (where T is real and consumes nothing — bilinear
   and Hermitian coincide) and fails both ways on the flip (round-7 scope: half
   density is 3-1-only). **Conjecture worth a general proof: full-density growth
   transfers are always metric-adjoint co-isometries up to D^{-2} per buried
   vertex, for any spherical (not necessarily unitary) input category.**

4. **Methodology lesson** (caught mid-session): the pillow composite endomorphism
   is label-diagonal (all boundary edges retained), so it trivially conserves any
   diagonal parity — parity-conservation probes need transfers that mix labels
   (the vertex-swap or flip shells).

## Reading

The torus physical sector at LY is PD, hence Hilbert-similar (little theorem of
`krein_jordan_consistency.md`): conserved ghost parity exists trivially on-sector;
the ghosts live entirely in ambient directions. Why the physical sector keeps
landing in the positive cone is answered structurally by the chiral sequel.
