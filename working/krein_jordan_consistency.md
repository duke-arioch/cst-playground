# Krein-relaxed consistency: Jordan readmission and the conserved-ghost-parity dichotomy

**Script:** `working/krein_jordan_consistency.py` (numpy only, 21 checks, ~1 s).
**Status:** experiment/programme note. NOT part of the verification suite; no paper
claims anywhere depend on this.
**Trigger:** Bateman & Turok, *Escape from Ostrogradsky via Hidden Ghost Parity*,
arXiv:2607.00096 (repo copy `2607.00096v1.pdf`).

## Question

Our classification theorem (qsg_consistency `thm:class`) proves that PSD solutions of
the consistency equation `T^dag rho T = lambda rho` are supported on *geometric*
eigenspaces of `T^dag` — Jordan directions excluded — and the support lemma's proof
uses the PSD norm bound essentially. Bateman–Turok's free four-derivative theory is
exactly a Jordan/dipole system (their Eq. C3: mode pair with only off-diagonal
commutators, growing modes `1 + 2i|p|t`), made physical on a Krein space with a
generalized Born rule `Prob(A) = tr(A^dag A)` and positivity protected by a hidden
ghost parity `kappa`. So: what happens to our classification when PSD is relaxed to
nondegenerate indefinite (Krein) kernels, and does their positivity mechanism
transplant to growth consistency?

## Findings (all machine-verified)

1. **Readmission.** On a Jordan block `J_2(nu)` of `T^dag` (embedded in a d=5 model
   with generic spectator eigenvalues), the Hermitian solution space at
   `lambda = |nu|^2` is exactly 2-real-dimensional, pattern
   `rho = [[a, b], [b*, 0]]` in the Jordan basis (partner diagonal forced to zero).
   PSD forces `b = 0` — support on the geometric eigenvector only, our theorem
   reproduced. But `b != 0` gives a *nondegenerate indefinite* kernel (eigenvalues
   ±1 after normalization) whose support includes the Jordan partner. **The Jordan
   exclusion is an artifact of the Hilbert-space axiom.** The pure off-diagonal
   member has precisely the Gram pattern of the Bateman–Turok dipole doublet.

2. **Krein-unitarity.** With `G` the indefinite kernel, `V = T/sqrt(lambda)` is
   exactly G-pseudo-unitary (`V^[dag] V = 1` with the Krein adjoint
   `V^[dag] = G^-1 V^H G`) — the polar-form structure of `lem:polar` survives with
   the Hilbert isometry replaced by a Krein isometry.

3. **Ghost-parity positivity transplants.** `kappa = G` (here `G^2 = 1`) is a
   fundamental symmetry; every ghost-symmetric operator `B = kappa B kappa` has
   `Prob(B) = tr(B^[dag] B) >= 0` (300 samples), while generic operators reach
   `Prob < 0`. This is the finite-dimensional shadow of their Sec. II argument.

4. **The dichotomy (little theorem).** Call `kappa` a *conserved ghost parity* if
   `kappa^2 = 1`, `kappa G kappa = G`, `G kappa > 0`, and `[kappa, V] = 0`.

   **Theorem.** A conserved ghost parity exists iff `V` is diagonalizable with
   unimodular spectrum with respect to some positive definite form — i.e. iff the
   sector is similar to the PSD/Hilbert case.

   *Proof.* (⇒) `V^H (G kappa) V = (V^H G V) kappa = G kappa` using pseudo-unitarity
   and `[kappa, V] = 0`; so `V` is unitary for the positive form `G kappa`, hence
   diagonalizable with unimodular spectrum. (⇐) If `V = S U S^-1` with `U` unitary,
   pull back any fundamental decomposition: take `G' = S^-H J S^-1` with `J` a
   signature matrix commuting with `U`, `kappa = S J S^-1`... (in the diagonalizable
   degenerate case the construction is exhibited concretely by check D10). ∎

   Machine consequences verified:
   - **Jordan block:** commutant of `V` is `{a1 + bN}`; the only involutions are
     ±1, and `±G` is indefinite ⇒ *no conserved ghost parity exists*. Any ghost
     parity is necessarily time-dependent: `kappa_t = V^t kappa V^-t` drifts
     polynomially (checks D3–D4) — the finite-dim shadow of B–T's growing modes and
     of their time-translated homomorphism `R_t`. (Honesty check D5: `Prob` is
     constant along conjugation orbits, so the drift is about *which fixed events
     are physical*, not about probabilities leaking.)
   - **Degenerate spectator does not rescue it** (checks D6–D9): with a spectator
     direction at the *same* eigenvalue, all consistent kernels have
     (partner,partner) = (partner,spectator) = 0, and every commutant involution
     has partner column `(0, ±1, 0)^T`, so `(G kappa)_{partner,partner} = 0` —
     never PD. Exhaustive over the derived involution family
     `kappa = ±1` and `[[s,0,0],[-dc/2s,s,d],[c,0,-s]]`, `s = ±1`.
   - **Degenerate diagonalizable sector:** indefinite kernels exist *and* `kappa`
     is conserved; ghost symmetry of events is preserved under evolution and
     positivity holds at all stages (D10–D11).

5. **Reading through the conservation-law theorem.** A conserved ghost parity is
   literally a conserved Z2 charge in the commutant of the induced dynamics — the
   object `thm:charge` classifies. So in growth language: *Bateman–Turok positivity
   protection = positivity protected by a conserved charge*, and their O(1,1)
   embedding (moving the Jordan phi-theory into a diagonalizable two-field model
   where `kappa: Omega <-> Upsilon` is conserved) is exactly the move from the
   Jordan case to the diagonalizable-degenerate case of the dichotomy.

## Caveats

- Finite-dimensional toy; B–T work in QFT with distributional states, null
  asymptotic oscillators, and IR subtleties none of which are modeled here.
- The (⇐) direction of the little theorem is exhibited constructively in the
  degenerate example, not proven in generality in the script; the (⇒) direction
  (the load-bearing one for the no-go) is the three-line argument above.
- "Physicality" of indefinite consistent kernels for *growth* (measure-theoretic
  interpretation, event algebra, preclusion) is untouched here; this note is about
  the linear-algebraic skeleton only.

## Next

- Krein-GNS for growth decoherence systems: which covariant event algebras are
  ghost-symmetric? (The B–T weak ghost symmetry condition, transplanted.)
- The state-sum realization: `working/fusion_krein_leeyang.py` (Lee–Yang TV growth,
  same session) — exact bilinear consistency with indefinite ambient metric.
- Torus/multi-sector Lee–Yang: conserved-parity questions become nontrivial where
  `dim > 1`; candidate decisive test of the dichotomy in a genuine growth system.
