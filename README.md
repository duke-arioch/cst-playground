# Z4 causet / ledger verification suite

Numerical verification artifacts for three companion manuscripts on decorated
sequential growth, cut positivity, and ledger processes over finite abelian
groups:

- **Ledger Processes: Factorization and Positivity for Growth Amplitudes over
  Finite Abelian Groups** (`ledger_processes.tex`)
- **Cut Positivity and Admissible Dynamics for $\mathbb{Z}_4$ Causet Amplitudes**
  (`z4_positivity.tex`)
- **Decorated Sequential Growth: Bell Causality with a Nontrivial Histories
  Hilbert Space** (`decorated_qsg.tex`)

Every script asserts its numbers and exits nonzero on any regression, so a clean
run of the whole suite is a full reproduction of the papers' numerical claims.

## Requirements

Python 3.8+ and `numpy` (the only non-stdlib dependency). No installation step.

## Quick start

```sh
python run_all.py        # run the entire suite, grouped by paper (expect 11/11)
python dsg_pachner.py    # or run any single script standalone
```

`run_all.py` runs every script and exits 0 only if all pass.

## Layout

| File | Role |
|---|---|
| `z4core.py` | Shared core: one definition of the Cayley distance, face amplitude, charge cost, group Fourier transform, and the `Checks` assertion harness. Every script imports from here. |
| `run_all.py` | Runs the whole suite, grouped by paper; nonzero exit on any failure. |
| `*.py` (below) | The eleven verification scripts, grouped by paper via filename prefix. |

The core exists so that the physics objects (`d4`, `face_amp`, `charge_cost`,
`fourier`, ...) have a **single** definition across all of the papers' claims,
rather than being redefined per script. The face-amplitude phase is written as
`cmath.exp(i*pi*(h%4)/2)` — the exact form that generated the manuscript figures
(see the note in `z4core.face_amp`).

## The scripts

### Decorated Sequential Growth (`dsg_*`)

| Script | Verifies |
|---|---|
| `dsg_rideout_sorkin.py` | §6 Rideout–Sorkin instance: covariance (61/41/16 classes, 0 violations); interface $\sigma=(\text{causet}, \text{charges})$ on the diamond (33 continuations exact); singular non-commuting $M_e$ (sectors 1/5/41, commutator norm 1, $\sum_e M_e$ = independently computed transfer); literal RS Eqn. 17 (exact; stage-dependent control fires at 1.43%). |
| `dsg_pachner.py` | §4.3 + Cut Positivity props: $\kappa$-covariance (7500 steps, 0 failures; 1844 diamonds, 0 mismatch; backtrack $i^0$; broken pairing $i^2$); Bell ratio form (spectator stability $\sim$2e-16; global-$\beta$ control $\sim$0.21); destruction spectators exact (50 triples); Gauss-cost read-set (star-sharing shift order unity or more, star-disjoint $<10^{-15}$); mutable-$\kappa$ holonomy $-1$; restriction form (read-closure exact, sub-closure $\sim$0.76). |

### Cut Positivity (`cutpos_*`)

| Script | Verifies |
|---|---|
| `cutpos_amplitude_positivity.py` | Full $\mathbb{Z}_4$ amplitude is Fourier-positive over 3000 random $\beta$; dual-shift identity $\hat a(k)=\hat w_{\beta/2}(k-1)$; Cayley weight = heat kernel on $C_4$; convolution square root $m\star\tilde m = a$; $J$ necessary and sufficient for a Hermitian transfer kernel; the Gray-code Ising$^2$ route fails. |
| `cutpos_sewing_psd.py` | End-to-end $J$-doubled-kernel PSD scan (200 random complexes, min eig $\approx 0$); sharpness (a non-positive-definite factor drives min eig to $-7.2$); Gauss projector $\delta_0$ has $\hat\delta_0 \equiv 1$. |
| `cutpos_admissibility.py` | Mirror-closed transfer is self-adjoint yet has negative eigenvalues (so $T^2\succeq0$ gives the even-step Hamiltonian); null vectors factor through $\sigma$ (transfer descends to the quotient); partition function $Z$ is real. |
| `cutpos_gibbs_closure.py` | The Gibbs family $\{e^{-\beta d}\}$ is closed under sewing-convolution iff $n\le 4$ (Z2–4 closed, Z5–8 not). |
| `cutpos_orientation.py` | Full-amplitude (phase-included) closure on $\mathbb{Z}_4$, fails on $\mathbb{Z}_8$ (jaws independent); same-orientation dual $=|\hat a|^2\ge0$. |
| `cutpos_metric.py` | Cayley = heat-kernel (Villain) family iff $n\le4$; Wilson action $\equiv$ Cayley on $\mathbb{Z}_4$; invariant-metric cone $b\le2a$; $C_4$ = the 2-cube (Hamming). |
| `cutpos_generator_dependence.py` | The $C_6(1,3)$ word metric is not of negative type ($\hat f(3)>0$; min dual coeff $-0.125$ at $\beta\approx0.29$), while standard $\{\pm1\}$ generators stay positive on Z5–8. |

### Ledger Processes (`ledger_*`)

| Script | Verifies |
|---|---|
| `ledger_telescoping.py` | Telescoping over random ledgers with all five event types ($\sim$2e-16); $\sigma$-sufficiency (identical $\sigma\Rightarrow$ identical future weight, different $\sigma\Rightarrow$ different); Markov local $\sigma$-update. |
| `ledger_growth_positivity.py` | Growth-cut doubled-Gram positivity; arrow of time = non-self-adjointness (pure growth $\lVert T-T^\dagger\rVert\approx11.3$ vs $J$-paired $\approx0$); $J$-Hermiticity of the structure weights is load-bearing. |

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
