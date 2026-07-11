# Z4 causet / ledger verification suite

Numerical verification artifacts for a four-paper program on decorated
sequential growth. The papers are numbered in reading order, as chapters of a
book; the overview note `qsg_overview.tex` is the introduction.

- **Overview: Quantum Dynamics from Sequential Growth** (`qsg_overview.tex`,
  the program map; no scripts of its own)
- **I. Ledger Processes: Factorization and Positivity for Growth Amplitudes
  over Finite Abelian Groups** (`ledger_processes.tex`)
- **II. Cut Positivity and Admissible Dynamics for $\mathbb{Z}_4$ Causet
  Amplitudes** (`z4_positivity.tex`)
- **III. Consistent Quantum Sequential Growth: Decorated Histories, Matching
  Kernels, and a Conservation-Law Theorem** (`qsg_consistency.tex`)
- **IV. Non-abelian Flavor in Quantum Sequential Growth: Coherent Sectors,
  Matter Dynamics, and a Simplicial Model with an Exactly Dominant
  Clock--Qubit** (`qsg_flavor.tex`)

Every script asserts its numbers and exits nonzero on any regression, so a clean
run of the whole suite is a full reproduction of the papers' numerical claims.

## Requirements

Python 3.8+ and `numpy` (the only non-stdlib dependency). No installation step.

## Quick start

```sh
python run_all.py           # run the entire suite, grouped by paper (expect 20/20)
python template_instance.py # the tutorial: build an instance in five steps
```

`run_all.py` runs every script and exits 0 only if all pass.

## Layout

| File | Role |
|---|---|
| `z4core.py` | Shared core: one definition of the Cayley distance, face amplitude, charge cost, group Fourier transform, and the `Checks` assertion harness. Every script imports from here. |
| `run_all.py` | Runs the whole suite, grouped by paper; nonzero exit on any failure. |
| `*.py` (below) | The twenty verification scripts, grouped by paper via filename prefix. |
| `template_instance.py` | Tutorial: the five-step recipe (pick a group, build T, solve the consistency equation, read the conserved structure, ask dominance), run on Z2 (records only) and on Klein with signed S3 weights (a dominant coherent qubit). Start here to build your own instance. |
| `nonstationary_checks.py` | The non-stationary consistency theory (`qsg_nonstationary.tex`): lifting/existence, non-uniqueness, polar form and isometry chains, forward-decay exclusion, dominated-splitting convergence with the clock oscillation, the fast-direction counterexample, and the stationary reduction -- 8 checks. |
| `fastdp.py` | Library + self-checks: the poset-class-factored vectorized sector DP behind the N=8 clock measurement (canonicalization once per (parent class, ideal); all per-sector work vectorized; merging batched by child poset class). `Engine(beta, gamma).kernel(N, base)` computes effective kernels; self-checks pin sector counts and the manuscript kernel ratios. |
| `decorated_causets.py` | Library + self-checks: `DecoratedCauset` class (Z4 link decorations, derived charges, covariant weight, canonical interface `sigma()`, RS growth step, charge conjugation `J()`), causal-matrix interop with community tools (e.g. python-causets), and the decorated-Hasse matplotlib renderer (conventions of `working/decorated_hasse.tex`). Cross-validated against `dsg_rideout_sorkin.py`. |

The core exists so that the physics objects (`d4`, `face_amp`, `charge_cost`,
`fourier`, ...) have a **single** definition across all of the papers' claims,
rather than being redefined per script. The face-amplitude phase is written as
`cmath.exp(i*pi*(h%4)/2)` — the exact form that generated the manuscript figures
(see the note in `z4core.face_amp`).

## The scripts

### Paper I — Ledger Processes (`ledger_*`)

| Script | Verifies |
|---|---|
| `ledger_telescoping.py` | Telescoping over random ledgers with all five event types ($\sim$2e-16); $\sigma$-sufficiency (identical $\sigma\Rightarrow$ identical future weight, different $\sigma\Rightarrow$ different); Markov local $\sigma$-update. |
| `ledger_growth_positivity.py` | Growth-cut doubled-Gram positivity; arrow of time = non-self-adjointness (pure growth $\lVert T-T^\dagger\rVert\approx11.3$ vs $J$-paired $\approx0$); $J$-Hermiticity of the structure weights is load-bearing. |

### Paper II — Cut Positivity (`cutpos_*`)

| Script | Verifies |
|---|---|
| `cutpos_amplitude_positivity.py` | Full $\mathbb{Z}_4$ amplitude is Fourier-positive over 3000 random $\beta$; dual-shift identity $\hat a(k)=\hat w_{\beta/2}(k-1)$; Cayley weight = heat kernel on $C_4$; convolution square root $m\star\tilde m = a$; $J$ necessary and sufficient for a Hermitian transfer kernel; the Gray-code Ising$^2$ route fails. |
| `cutpos_sewing_psd.py` | End-to-end $J$-doubled-kernel PSD scan (200 random complexes, min eig $\approx 0$); sharpness (a non-positive-definite factor drives min eig to $-7.2$); Gauss projector $\delta_0$ has $\hat\delta_0 \equiv 1$. |
| `cutpos_admissibility.py` | Mirror-closed transfer is self-adjoint yet has negative eigenvalues (so $T^2\succeq0$ gives the even-step Hamiltonian); null vectors factor through $\sigma$ (transfer descends to the quotient); partition function $Z$ is real. |
| `cutpos_gibbs_closure.py` | The Gibbs family $\{e^{-\beta d}\}$ is closed under sewing-convolution iff $n\le 4$ (Z2–4 closed, Z5–8 not). |
| `cutpos_orientation.py` | Full-amplitude (phase-included) closure on $\mathbb{Z}_4$, fails on $\mathbb{Z}_8$ (jaws independent); same-orientation dual $=|\hat a|^2\ge0$. |
| `cutpos_metric.py` | Cayley = heat-kernel (Villain) family iff $n\le4$; Wilson action $\equiv$ Cayley on $\mathbb{Z}_4$; invariant-metric cone $b\le2a$; $C_4$ = the 2-cube (Hamming). |
| `cutpos_generator_dependence.py` | The $C_6(1,3)$ word metric is not of negative type ($\hat f(3)>0$; min dual coeff $-0.125$ at $\beta\approx0.29$), while standard $\{\pm1\}$ generators stay positive on Z5–8. |

### Paper III — realization and growth axioms (`dsg_*`)

| Script | Verifies |
|---|---|
| `dsg_rideout_sorkin.py` | The decorated Rideout–Sorkin instance (Paper III §3): covariance (61/41/16 classes, 0 violations); interface $\sigma=(\text{causet}, \text{charges})$ on the diamond (33 continuations exact); singular non-commuting $M_e$ (sectors 1/5/41, commutator norm 1, $\sum_e M_e$ = independently computed transfer); literal RS Eqn. 17 (exact; stage-dependent control fires at 1.43%). |
| `dsg_pachner.py` | The Bell-causality propositions (Paper III §3) + Cut Positivity props: $\kappa$-covariance (7500 steps, 0 failures; 1844 diamonds, 0 mismatch; backtrack $i^0$; broken pairing $i^2$); Bell ratio form (spectator stability $\sim$2e-16; global-$\beta$ control $\sim$0.21); destruction spectators exact (50 triples); Gauss-cost read-set (star-sharing shift order unity or more, star-disjoint $<10^{-15}$); mutable-$\kappa$ holonomy $-1$; restriction form (read-closure exact, sub-closure $\sim$0.76). |

### Paper III — consistency theory (`qsgc_flow_*`, `qsgc_truncation`, `qsgc_phase_scan`)

| Script | Verifies |
|---|---|
| `qsgc_flow_fixed_points.py` | The consistency equation $T^\dagger\rho T=\lambda\rho$ (the "flow equation" of earlier drafts; filename retained) as the growth analogue of unitarity: superoperator spectrum $\{\mu_i\bar\mu_j\}$; generic case admits only rank-1 (scalar/CSG) solutions; Jordan directions excluded; symmetry ($T\otimes I_2$) yields coherent rank-2 kernels; polar form $\rho^{1/2}T=\sqrt\lambda\,U\rho^{1/2}$ with $U$ an isometry (emergent unitarity); $J$-closed Z4 slab has an exactly degenerate conjugate pair whose rank-2 kernel is a machine-precision fixed point, PSD and $J$-symmetric; fixed-point matching is truncation-independent (4e-14) where naive $\rho=I$ drifts 264%; the rank-1 $h$-transform reproduces the classical MSR normalization exactly. |
| `qsgc_truncation.py` | Naive endpoint matching on the decorated RS instance is truncation-dependent (fixed stage-2 measure ratio drifts 49.40/40.36/30.57/22.17 at $N=2..5$); the non-stationary effective kernel $\rho_2^{(N)}$ is PSD, exactly $J$-symmetric, converges in direction; sector DP (41/493/8547/203675 sectors, reproducing the enumeration kernel to 6e-17) extends to $N=6$ in-suite (and $N=7$, 6.4M sectors, offline): top-2 mass grows monotonically 0.556→0.907 while the tail decays, and the within-block ratio oscillates (1.62/1.64/1.50/1.27/1.64) — a rank-2 dominant block with internal clock rotation, inconsistent with rank-1 collapse through $N=7$. |
| `qsgc_phase_scan.py` | Classical/quantum phase structure of $J$-closed Z4 flows: canonical ensemble strictly real-leading at $\gamma>0$ (margins 13–53%); exact threefold peripheral tie at $\gamma=0$ (split ~1e-15) with a machine-precision rank-3 consistent kernel; a deformed ensemble is complex-leading at $\gamma=0.8$ (margin 64%) with a dominant rank-2 clock kernel; the R→C transition along a $J$-closed interpolation is an exceptional point at the top of the spectrum ($t_c=0.694119$, $\sqrt\epsilon$ scaling to 0.001%), where the consistent kernel collapses to rank 1. Mechanism of the $\gamma=0$ tie resolved: $J$-closure cancels half the momentum-space entries leaving a monomial transfer (deterministic momentum flow); the tied triple is the leading momentum 3-cycle multiplet with product $P = 8\hat a(1)^2\hat a(0)$; any positive charge cost breaks monomiality by dual convolution. |

### Paper IV — Flavor (`qsgc_flavor_*`, `qsgc_pachner_*`)

| Script | Verifies |
|---|---|
| `qsgc_flavor_qubit.py` | The candidate conserved structure: Klein-group ($\mathbb{Z}_2^2$) decorations, whose value-symmetry group Aut $=S_3$ is non-abelian. S3-invariant slab: exact multiplicity-2 doublet carrying the standard irrep (characters 2/0/−1), fixed-point space = full 2×2 algebra (coherent, cross-dyad passes at 5e-15). Signed weights (J-Hermiticity on Klein forces real, not positive) beat Perron: a **dominant** coherent qubit with 21% margin and scalar core isometry (all qubit observables conserved). Covariant Klein-RS growth: kernel commutes with S3 exactly, doublet **exactly** degenerate at every stage (no asymptotics), subdominant at positive couplings. Composite $G=\mathbb{Z}_4\times\mathbb{Z}_2^2$: dominant 4-dim core = clock pair × qubit doublet (product prediction to 3e-14). Matter dynamics from decoration coupling: flavor-only cost breaking splits the doublet dissipatively (0.185δ, levels stay real); a unimodular clock–flavor coupling splits it dispersively (phase beat 0.1665η rad/step — an energy), verified in the full 256-state coupled composite; both vanish in the symmetric (frozen-qubit) limit. The cyclic-orientation coupling ($S_3\to\mathbb{Z}_3$) reaches quality factor 5.3 (beat 0.69η vs decoherence 0.13η, 27× better); exact decoherence-freeness is obstructed (J-Hermiticity forces Z4-odd phases; no antiunitary in $J\times S_3$ pins the sector moduli). Finite-stage covariant flavor dominance at N=5 with birth-flux + pairwise reads (exact top doublet, zero trivial component); in **originary** growth (gregarious channel removed) the dominance window deepens to N=4–6 with growing margin (+0.096/+0.136/+0.159 vs −0.13 for full RS at N=6) before the trivial mode retakes at N=7 (−0.22, 840k sectors, offline) — the gregarious transition is *a* flavor-decoherence channel (causally verified), not the only one; the Pachner instance is the essential test of the every-move-reads conjecture. |

| `qsgc_pachner_flavor.py` | The simplicial (disk boundary-growth) flavor test, where asymptotics are EXACT (finite necklace interface, D4 frontier locality). Character-superselection no-go: pure-holonomy face reads conserve the dual-character word (verified 0 word-changing amplitude), so $r_{\rm std}\le r_{\rm triv}$ always — equality is the flavor-condensate (spontaneously broken) phase, verified as an exact sixfold multiplet with flavor-polarized eigenvectors. Mixed reads (per-edge link factors) break the superselection (word-changing amplitude 1.125) and, with separate pitch/cap couplings, deliver **strict exact dominance of the coherent flavor sector**: r_std/r_triv = 1.2102 at LMAX=5, sign irrep subdominant, peripheral set = 8 = (±)×(clock pair)×(qubit doublet) with each value at exact multiplicity 2 — an emergent clock⊗qubit as the global leading sector (clock frequency 0.26 rad/step). The L_max trend, exact in-suite at 5/6/7 via dihedral orbit-quotient compression (validated against the full space): at the LMAX=5-optimized couplings the margin runs 1.2102/1.0438/0.9602 — a dominance **window** in the frontier bound — while re-optimized couplings (−0.6174,−2.9718,−1.837,−0.125,0.425) are strictly dominant at ALL of LMAX=5,6,7 (1.1158/1.0907/1.1161) with the same clock⊗qubit peripheral structure: the dominant-flavor **phase region** persists as the bound grows; its boundary moves. |

## Notes

- **Determinism.** Every script that samples randomly is seeded, so outputs are
  reproducible run to run.
- **Tolerances.** Numerical checks assert against tolerances (typically
  $10^{-9}$ to $10^{-12}$), not exact equality. A couple of figures are
  intentionally qualitative because they are heavy-tailed or ill-conditioned
  (e.g. the Gauss-cost star-sharing shift, and the global-$\beta$ control), and
  the scripts assert the robust claim rather than a fragile magnitude.
- **Building the papers.** `latexmk -pdf <file>.tex` routes intermediates to
  `build/` and the PDF to `public/` (per `.latexmkrc`). Build one target at a
  time.

## Data availability

These scripts are archived at Zenodo: <https://doi.org/10.5281/zenodo.20671990>
(DOI: 10.5281/zenodo.20671990).
