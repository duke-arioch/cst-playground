# Quantum dynamics from sequential growth

A research program on how quantum mechanics arises in a universe built one
element at a time — four papers, an overview, two research notes, and a
regression-tested numerical suite — written as a constructive response to
Srivastava & Surya, *Implementing Bell causality in quantum sequential
growth*, [arXiv:2603.25503](https://arxiv.org/abs/2603.25503).

Everything here is self-checking: every numerical claim in the papers is
asserted by a script that fails loudly on regression.

```sh
python run_all.py    # the whole suite, grouped by paper (expect 24/24; numpy required, scipy only for one script's minimization pins)
```

## The idea, over coffee

One serious proposal for what spacetime fundamentally *is* says the universe
isn't a smooth continuum — it's built like a growing crystal, one discrete
event at a time, with only the record of "this happened before that"
([causal set theory](https://en.wikipedia.org/wiki/Causal_sets), and
specifically the *sequential growth* dynamics of Rideout and Sorkin). That
idea handles gravity's discreteness nicely, but it has had a famous
embarrassment for twenty-five years: nobody could make it *quantum*. Every
natural attempt to add quantum mechanics to a growing universe collapsed back
into ordinary classical probability. A 2026 paper by two leaders of the field
(arXiv:2603.25503) proved a sharp obstruction: under their operator
assumptions, the natural routes force classicality.

Their theorem has a hypothesis that quietly excludes ordinary quantum
mechanics itself. Walking through that open door, this program found
that the real issue was never "can a growing universe be quantum?" It was a
requirement postulated before --- Gudder wrote consistency into his quantum
growth framework as an axiom --- but never mined for its consequences:
**a growing universe must not contradict itself.** Predictions made when the universe has a thousand pieces must agree
with the predictions made when it has a million. That sounds like
bookkeeping. It turns out to be everything.

What is *proved* (theorems in the stationary regime, with instances checked
numerically): if you demand that self-consistency, the skeleton of quantum
mechanics isn't something you add — it's what falls out.

- A self-consistent growing universe is **forced** to carry the structural
  skeleton of quantum theory: a Hilbert space of possibilities with
  (scaled-)unitary evolution and superselection sectors. How much *genuine
  coherence* it carries — beyond conserved records — is the next bullet, and
  is the program's sharpest open front.
- **How much** quantumness it can carry is counted by its conservation laws.
  A universe of bare spacetime with nothing conserved is classical in every
  formulation the no-go covers and every instance computed.
  To be quantum it needs conserved stuff in it — a mathematical version of
  *"quantum spacetime requires matter."*
- Its space of possibilities can grow but **never shrink** — a one-way arrow
  built into consistency itself.
- A universe that could run backward as easily as forward is frozen: it can
  store quantum information, but nothing ever *happens* in it. Ticking —
  time, energy, change — exists only for universes with an arrow of time.

And what is *measured*: the theory predicts that a growing universe with the
right conserved ingredients develops an internal **clock** — a piece of
quantum structure that rotates as the universe grows. Growing the standard
toy universe of the field out to a quarter of a billion configurations, the
clock is there and its rotation is measured directly, with an apparent axis
period of roughly 31 elements at the deepest computed stage. The
identification of the underlying rate is still provisional (the measurement
arc favors a steady-rotation reading over the alternatives, but the branch
is tentative and one balance parameter sits at its bound), and the clock's
phase is a relative phase between superselected branches — observable while
the universe grows, frozen in the exact stationary limit.

What has **not** been shown: this is a mathematical model family, not a claim
about our universe — nobody has derived three dimensions of space, or
electrons, from it. The theorems are rigorous; the clock measurement is real
but was made on a toy cosmos; and whether the clock stays balanced as the
universe keeps growing is an open, falsifiable question sitting just past
current compute (the note records the exact predictions a further stage of
growth must satisfy).

*One-sentence version: a universe built piece by piece has to be quantum just
to avoid contradicting itself — it can only be as quantum as its conservation
laws allow, and it only has time and energy if it has an arrow of time — and
we grew a small artificial universe and watched its clock tick.*

## From their theorem to the clock, in seven steps

Each step is forced by the failure mode of the previous one; the only genuine
choices in the chain are minimality choices, and those are argued separately
(Paper II).

1. **The no-go, at face value.** Srivastava–Surya: if every growth step is an
   *invertible* operator, Bell causality forces all operators to commute, and
   commuting operators give only scalar amplitudes — no quantum mechanics.
2. **Their own benchmark escapes it.** The target of the search — the
   decoherence functional of ordinary QM, where histories interfere only if
   they end at the same place — decomposes into *projections*. Projections
   are singular. The open door they themselves flag is where the goal already
   lives. Forced move: go singular. And singularity cannot rescue the
   operator orderings themselves: at the minimal (rank-one) singular
   dressing, both statable orderings provably fail (time-ordered at one Bell
   pair, causal-past-ordered at two; Paper III, Sec. 4); higher-rank
   dressings stay logically open but change no prediction and revive the
   parameter proliferation the authors themselves object to. So Bell
   causality moves off the operators, onto the law.
3. **Singular without parameter proliferation = scalar weights × a matching
   rule.** The only singular operators with no new parameters are rank-one
   maps between *sectors*, fully determined by scalar data — exactly QM's
   path-integral projections. But sectors need something to be sectors *of*:
   the growth frontier must carry data, and bare causal order (after
   covariance) has essentially none.
4. **Hence decorations — and hence conservation, or collapse.** Histories
   must carry local data. Decorations alone provably don't suffice: without
   a factor that *reads an accumulated quantity* — a conserved charge — the
   decoration sector factorizes away, leaving only classical records of the
   bare order — no coherence. Bare order fails by their theorem; order with inert data fails
   by product collapse; only order with read, conserved matter carries a
   Hilbert space.
5. **Hence the consistency requirement — the axiom unitarity was hiding.**
   With scalar weights and a matching kernel, every growth axiom holds
   automatically at each fixed stage. What is not automatic is that the
   stage-$N$ and stage-$N{+}1$ theories agree about stage-$n$ events. For
   growth, that is a genuine equation on the matching kernel,
   $T^{\dagger}\rho\,T = \lambda\rho$ — and it has teeth: the naive matching
   drifts by a factor of two across four stages on the first instance you try.
6. **Hence the spectral shell: dimension is counted by conservation laws.**
   The consistency equation forces $\rho$ onto a *common-modulus shell* of
   eigenvectors of the transfer operator (the shell the normalization
   selects), and the Hilbert space can have dimension $\ge 2$ *only if* that
   shell is degenerate — its dimension is the kernel's rank, at most the
   shell's. Robust degeneracy doesn't happen by accident — generically it
   must be protected by a symmetry, i.e. by a conservation law of the matter
   (fine-tuned accidental degeneracy exists but is not stable).
7. **Hence the clock — the cheapest degeneracy is free, and it costs an
   arrow.** For $\mathbb{Z}_4$ decorations the only value symmetry is charge
   conjugation $J$; a $J$-closed ensemble with a *complex* leading eigenvalue
   gets its conjugate partner exactly degenerate, automatically. That pair is
   the cheapest quantum structure a growing universe can own, its dynamics is
   $U = \mathrm{diag}(e^{i\theta}, e^{-i\theta})$ — a two-state clock — and a
   complex eigenvalue requires growth *not* closed under time reversal. The
   first quantum object available to a growing universe is a clock, and its
   phase is purchased by the arrow of time.

The empirical coda: the covariant Rideout–Sorkin process, decorated per
step 4, realizes step 7 on the nose — and the clock's rotation has been
measured directly (the non-stationary note, Section 6).

## What kind of time is that?

A clock in a theory of quantum spacetime invites a fair question: didn't we
just smuggle in a global time? No — and the details are where this program
meets the field's oldest problem.

**There is no time variable anywhere in the theory.** The "stage number" of
the growth is bookkeeping, and general covariance strips it away; the only
temporal structure is the causal order itself, which is a relation between
pairs of events — local by construction. Stronger: the program *proves* a
version of the problem of time rather than suffering from it. An exactly
consistent universe is **frozen** — every observable on its histories Hilbert
space is conserved, and nothing happens. Time is not a container the theory
sits in.

**The clock is what survives.** Every event's birth deposits a small,
locally-determined complex phase (from its own links' decorations). The
consistency requirement destroys almost every phase relationship between
histories — that destruction *is* decoherence — except the ones protected by
a conservation law. For ℤ₄ matter the survivor is the relative phase between
each history and its charge-mirror, advancing by a fixed angle **per element
added**. Since an element of a causal set is a unit of spacetime **volume**,
this clock ticks per unit of 4-volume grown — which is precisely the
*unimodular time* of quantum cosmology (the variable conjugate to the
cosmological constant, the same conjugacy behind Sorkin's "everpresent Λ"
prediction). The clock never orders spacelike events and defines no "now";
it only counts how much universe exists.

**What's standard here, and what's new.** That time must be read from
internal, physical clocks (Page–Wootters, relational dynamics) and that
volume is the natural cosmological time variable are mainstream positions —
the program adopts them deliberately. What is new is that the clock is
**derived rather than chosen**: its existence falls out of the consistency
condition (a conjugate eigenvalue pair at the top of the transfer spectrum),
it exists **only if** growth is irreversible (an arrow is necessary, not by
itself sufficient) — a time-symmetric universe is phaseless and static — and
matter coupled to it acquires a
genuine energy (a beat per unit volume) with a computable rate. One clock per
protected structure, its rate set by the local law: in a homogeneous model
the beats agree everywhere, so a single frequency emerges — the uniformity of
the clock is the uniformity of the law, not a global time.

## The documents

**Start here — [the core paper](public/qsg_core.pdf)** (`qsg_core.tex`):
the referee-first distillation. Four self-contained results with complete
step-by-step proofs and diagrams — the on-state/off-state analysis of the
operator MSR and the rank-one no-go; growth decoherence systems; the
Bell-causality normal form, order-spectator rigidity, and the
register-factorization theorem with its classical-shadow corollary; the
decorated Rideout–Sorkin model — plus a claim-by-claim verification map.
Its claim set is exactly its numbered statements; the program documents
below are cited there but are not part of its claims. The finite decision
behind the register-factorization theorem has been reproduced by an
independent from-scratch reimplementation (`working/indep_moduli_check.py`).

```sh
python core_suite.py    # just the five scripts backing the core paper (expect 5/5)
```

The program documents, numbered as chapters of a book; the impatient reader
can start at Chapter III and consult I–II as needed. All PDFs are in
[`public/`](public/).

| document                                                                      | role in the arc                                                                                                                                                                                                                                                                                               |
| ----------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Overview](public/qsg_overview.pdf) (`qsg_overview.tex`)                      | The charter and map: the subject, the four headline claims, the five-step recipe for computing, the graded research agenda. No new results.                                                                                                                                                                   |
| [I. Ledger Processes](public/ledger_processes.pdf) (`ledger_processes.tex`)   | The minimal formalism: growth with created and retired data factorizes through a finite interface, and reflection positivity yields a genuine Hilbert space and transfer operator.                                                                                                                            |
| [II. Cut Positivity](public/z4_positivity.pdf) (`z4_positivity.tex`)          | Which local weights are admissible: dual (Fourier) positivity is necessary and sufficient, the natural $\mathbb{Z}_4$ amplitude passes at every coupling, and a two-sided selection argument singles out $\mathbb{Z}_4$.                                                                                      |
| [III. Consistent QSG](public/qsg_consistency.pdf) (`qsg_consistency.tex`)     | The heart: the decorated realization (growth axioms as theorems, on the Rideout–Sorkin process itself), the no-go and its loophole, the consistency equation, the classification and conservation-law theorem, and the $\mathbb{Z}_4$ phase diagram with its exceptional-point transition.                    |
| [IV. Non-abelian Flavor](public/qsg_flavor.pdf) (`qsg_flavor.tex`)            | The search the theorem opens: the minimal carrier of a coherent qubit (Klein group, $S_3$ flavor), matter dynamics from breaking and coupling, a character-superselection no-go, and a simplicial model with an exactly dominant clock⊗qubit.                                                                 |
| [Non-stationary note](public/qsg_nonstationary.pdf) (`qsg_nonstationary.tex`) | The growing-interface theory (the program's central open problem, attacked): structure/existence/support theorems, the conditional conservation-law theorem, and the clock measurement campaigns through $N = 8$.                                                                                             |
| [Geometry note](public/qsg_geometry.pdf) (`qsg_geometry.tex`)                 | The first bridge to the field's geometric observables — corrected after external review: under the properly past-weighted quantum measure, causet-class statistics coincide with the classical ones to about one part in a thousand. **The causal order is phase-rigid** — off-diagonals large but exactly real and classical (the order partition is *not* decoherent in the technical sense) — and the quantum structure lives in charge-sector interference, not in geometry statistics at these sizes. |

## The verification suite

Twenty-four scripts; each asserts its numbers and exits nonzero on any regression,
so a clean `run_all.py` is a full reproduction of the papers' numerical
claims. `z4core.py` holds the single shared definition of the physics objects
(Cayley distance, face amplitude, charge cost, group Fourier transform).

| paper    | scripts                       | what they pin                                                                                                                                                                                        |
| -------- | ----------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| I        | `ledger_telescoping`          | telescoping, interface sufficiency, Markov property                                                                                                                                                  |
| I        | `ledger_growth_positivity`    | doubled-Gram positivity; arrow of time = non-self-adjointness                                                                                                                                        |
| II       | `cutpos_amplitude_positivity` | Fourier-positivity of the full $\mathbb{Z}_4$ amplitude; dual-shift identity                                                                                                                         |
| II       | `cutpos_sewing_psd`           | end-to-end $J$-doubled PSD sewing; sharpness of the positivity condition                                                                                                                             |
| II       | `cutpos_admissibility`        | mirror-closed transfer self-adjoint; even-step Hamiltonian                                                                                                                                           |
| II       | `cutpos_gibbs_closure`        | Gibbs family closed under sewing iff $n \le 4$                                                                                                                                                       |
| II       | `cutpos_orientation`          | phase-included closure on $\mathbb{Z}_4$, failure on $\mathbb{Z}_8$                                                                                                                                  |
| II       | `cutpos_metric`               | Cayley = heat-kernel (Villain) iff $n \le 4$; the $\mathbb{Z}_4$ selection pincer                                                                                                                    |
| II       | `cutpos_generator_dependence` | word-metric generator dependence of positivity                                                                                                                                                       |
| III      | `dsg_rideout_sorkin`          | covariance, interface, singular non-commuting operators, literal RS Eq. 17                                                                                                                           |
| III      | `dsg_pachner`                 | Bell-causality ratio/restriction propositions on decorated Pachner growth                                                                                                                            |
| III      | `dsg_qbc_nogo`                | operator QBC fails for singular rank-one dressing: TOBC dies at one Bell pair, CPOBC at two (exact obstructions 5/6 and 2/3, positive control, LI gates)                                             |
| III      | `dsg_bc_normalform`           | BC normal form: BC-constraint space = gauge × read-local space exactly (467 = 467); gregarious pairs suffice; order-spectator rigidity (factor 4.0552, characters-only, product collapse)            |
| III      | `dsg_bc_moduli`               | moduli of Bell-causal laws: register-factorization theorem decided exactly (84 = 84 on 1408 abstract classes), gauge collapses per-stage, RS couplings = shadow of normalization (dim 4)              |
| III      | `qsgc_flow_fixed_points`      | the consistency equation: classification, polar form, $h$-transform                                                                                                                                  |
| III      | `qsgc_truncation`             | the naive matching drifts; the sector DP; the emerging clock of the covariant instance                                                                                                               |
| III      | `qsgc_phase_scan`             | classical/quantum phases, the $\gamma = 0$ critical tie, the exceptional-point transition                                                                                                            |
| IV       | `qsgc_flavor_qubit`           | the Klein/$S_3$ coherent qubit, matter dynamics, tree-growth dominance windows                                                                                                                       |
| IV       | `qsgc_pachner_flavor`         | the character-superselection theorem; strict exact dominance; the $L_{\max}$ trend                                                                                                                   |
| note     | `nonstationary_checks`        | lifting/existence, non-uniqueness, isometry chains, forward-decay exclusion, the clock oscillation, the fast-direction counterexample                                                                |
| note     | `geomfp_checks`               | the corrected quantum measure of causet-class events (past-weighted, interference-inclusive, gated against brute-force enumeration): its near-coincidence with the classical measure, and the exact intra-sector phase constancy at small n, and the complex entrywise off-diagonal comparison — the causal order is phase-rigid, not decoherent |
| tutorial | `template_instance`           | the five-step recipe on $\mathbb{Z}_2$ (records only) vs Klein (a dominant coherent qubit) — start here to build your own instance                                                                   |
| library  | `fastdp`                      | the fast sector-DP engine (below), self-checked against manuscript numbers                                                                                                                           |
| library  | `decorated_causets`           | the `DecoratedCauset` class, causal-matrix interop, decorated-Hasse renderer                                                                                                                         |

## fastdp: the engine behind the deep-horizon measurements

The clock measurement needed the growth process at stage $N = 8$ —
260,031,662 sector classes, about $40\times$ beyond what history-by-history
enumeration reaches. `fastdp.py` gets there in about an hour on a laptop by
exploiting one structural fact: the number of distinct $N$-element posets is
tiny (16,999 at $N = 8$; OEIS A000112) — all the blowup is in the charge
data — so canonicalization is computed once per (poset class, growth ideal)
and everything else vectorizes over numpy arrays of sectors sharing a poset.
As a library:

```python
from fastdp import Engine
rho, count, basis = Engine(beta=1.1, gamma=0.7).kernel(N=6, base=2)
```

`decorated_causets.py` sits on top: a `DecoratedCauset` class (decorations,
derived charges, covariant weight, canonical interface, growth steps, charge
conjugation), causal-matrix interop with community toolchains such as
[python-causets](https://github.com/c-minz/Python-causets), and a matplotlib
renderer for the decorated-Hasse diagram convention (see
`working/decorated_hasse.tex`: links styled by $\varphi$, vertices colored by
charge, and charge conjugation acting as a literal mirror of the picture).

## Requirements and notes

- Python 3.8+ and `numpy`; `scipy` is used by one script
  (`dsg_qbc_nogo.py`) for its two bounded-away minimization pins, and `matplotlib` is optional, used only by the diagram renderer.
  No installation step.
- Every script that samples randomly is seeded; outputs are reproducible run
  to run. Numerical checks assert against tolerances (typically $10^{-9}$ to
  $10^{-12}$), not exact equality.
- Building the papers: `latexmk -pdf <file>.tex` routes intermediates to
  `build/` and the PDF to `public/` (per `.latexmkrc`). Build one target at a
  time.
- `working/` holds the measurement-campaign artifacts behind the
  non-stationary note: the campaign scripts, the stage-$\le 8$ kernels, and
  the refereed theorem drafts.

## Data availability

Manuscripts and suite are archived at Zenodo:
<https://doi.org/10.5281/zenodo.20671990>.
