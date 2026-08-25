# Identity-boundary dynamics gate

## Verdict

The canonical finite-horizon choice (h_N=1) does produce a legitimate, parameter-free Doob-transformed growth law. It therefore supplies a clean baseline notion of “weight every present birth by all of its allowed future completions.”

It does **not**, at the horizons tested, select a stable interacting dynamics. From horizons (N=2,3,4,5), the probability that the first birth is unlinked rises

\[
0.46255,quad 0.53883,quad 0.59461,quad 0.63888,
\]

while total linked probability falls

\[
0.53745,quad 0.46117,quad 0.40539,quad 0.36112.
\]

This is finite-horizon evidence for entropic pressure toward sparse order, not a proof of the infinite-horizon limit.

Nor is the harmonic sequence demonstrably converged. Successive root distributions get closer in total variation,

\[
0.0890,quad 0.0757,quad 0.0665,
\]

but the more diagnostic stage-2 Hilbert projective distances do not shrink:

\[
0.3706,quad 0.4318,quad 0.4408.
\]

The corresponding metric condition number grows from (1) to (3.47). The canonical free boundary is therefore a well-defined finite-horizon law, but not yet evidence for a stable infinite-horizon phase.

## What is actually being selected

The result is subtler than “all decoration disappears.” The neutral-linked contribution falls from (0.46255) to (0.23128), whereas the nonneutral-linked contribution rises from approximately (0.07490) to (0.12984). Thus the completion count favors fewer causal relations overall, but among the linked histories it increasingly favors nontrivial decorations.

This is consistent with a competition between:

1. order entropy, which rewards births with fewer parent relations; and
2. decoration entropy, which rewards the additional continuations available once a relation exists.

The first wins at the coarse linked/unlinked level over the tested horizons. The second remains visible inside the shrinking linked sector.

## Exact capability boundary for phase selection

The gate also isolates a sharper obstruction. Any positive harmonic metric or entropy/action depending only on diagonal history weights can select magnitudes, but it cannot select a relative coherent phase between different geometries.

For the three (mathbb F_3) boundary erasers used in the preceding interference gate, all three have, to numerical precision:

- the same effect spectrum;
- the same entropy/action value;
- the same probability on a diagonal history density matrix; and
- valid metric-coisometry residuals below (3\times10^{-16}).

Their probability range is only (5.6\times10^{-17}). This is not a failed parameter search: it is the expected invariance of diagonal data under rephasing. A diagonal Bianconi-style or completion-entropy action cannot manufacture the missing cross-geometry comparison.

Dynamics selection therefore separates into two problems:

\[
\text{classical magnitude selection}
\quad+
\text{quantum comparison/phase selection}.
\]

The identity boundary attempts only the first. The second requires a physically justified off-diagonal comparison operator, boundary effect, or coarse-graining map that says when two different retained causets are alternative realizations of the same observable outcome.

## Consequence for the research direction

This gate rules out two tempting shortcuts as sufficient foundations:

- “take the canonical free terminal boundary and let future-completion entropy determine the dynamics”; and
- “add a positive consistency metric or diagonal entropic action and expect interference phases to follow.”

The first currently drifts toward sparse causal order and has not converged projectively. The second is exactly phase-blind.

The next justified construction is therefore **not** another entropy optimization. It is the smallest local, register-aware off-diagonal geometry-comparison operator. Its required gates are:

1. it compares only histories whose retained difference is operationally erased;
2. it commutes with disjoint spectators (register-aware Bell causality);
3. it is compatible with the incidence-flow conservation sector;
4. it is positive/completely positive when promoted to an instrument; and
5. its phase cannot be removed by independent rephasing of the compared histories.

Only after such an operator exists does it make sense to ask whether consistency, entropy, or a variational principle fixes its magnitude and phase.

## Premortem checks

| Failure mode | Check | Outcome |
|---|---|---|
| Apparent convergence caused by looking only at the root distribution | Compared successive harmonic functions projectively at stage 2 | Failed: projective distances do not decrease |
| Sparse-order trend mistaken for total loss of decoration | Split linked probability into neutral and nonneutral sectors | Avoided: nonneutral-linked mass increases |
| A diagonal metric mistaken for a quantum phase selector | Compared spectra, entropy and diagonal-state probabilities under three coherent phases | Ruled out exactly/numerically |
| Finite-horizon drift stated as an infinite-horizon theorem | Restricted conclusion to horizons (N\leq5) | Avoided |

## Reproduction

Run:

```powershell
python working/identity_boundary_dynamics_gate.py
```

Machine-readable results are in `working/identity_boundary_dynamics_gate.json`.
