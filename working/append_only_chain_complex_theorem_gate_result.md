# Append–descent theorem gate: result

## Decision

**PASS**, within the explicitly finite linear setting.

The algebraic theorem is proved in
`append_only_chain_complex_theorem.md`.  The machine gate is a finite proof
certificate and counterexample audit; it is not being used as a substitute
for the proof.

## Exhaustive certificate

Over \(\mathbb F_3\), the gate exhausted all 624 rank-two maps
\(\mathbb F_3^3\to\mathbb F_3^2\).

- Every boundary map had the predicted three-element closed kernel.
- Boundary additivity, all append orders, and both parenthesizations had zero
  exact residual.
- For every one of the 624 quotient presentations, exactly 9 of the 27
  linear raw reads descended.  These were exactly the reads in the quotient
  row space; there were zero classification mismatches.
- The coherent folds were coisometries to (2.22\times10^{-16}).
- Physical-effect pullback residual was (2.22\times10^{-16}).
- The lifted raw instruments were trace preserving to
  (1.33\times10^{-15}).
- Gauge-effect residual was exactly zero.

## Necessity controls

- Replacing addition by (x\star y=x+2y) produced the explicit
  parenthesization mismatch (2\ne1).
- A descended publication retained the quotient state with probability 1.
- Publishing the redundant representative coordinate retained only (1/3),
  hence leaked (2/3).
- For 40 random entangled core/spectator states, the (E\otimes I) reduction
  identity held to (1.11\times10^{-16}).
- A deliberately nonfactorized effect remained a valid effect with positivity
  margin 0.15, but changed probabilities from (0.3167) to (0.5167) for
  two states with the identical core reduction.  The resulting Bell-odds
  shift was (0.6056).

## Interpretation

This closes the finite kinematic question: append sewing, Čech descent, CP
extension, and spectator Bell locality have one common chain/quotient
explanation.  It also locates the remaining open problem precisely.  The
theorem does not select the physical effect or growth weights; that selection
must come from additional dynamics, symmetry, or a consistency principle.

## Reproduction

Run:

```powershell
python working\append_only_chain_complex_theorem_gate.py
```

The structured output is in
`append_only_chain_complex_theorem_gate.json`.

