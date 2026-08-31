# Public-holonomy publication uniqueness gate: result

## Decision

**PASS, with two necessary qualifications.**

Conditional on a sharp, faithful, nondemolition public record existing, its
reduced measurement channel is uniquely

\[
\Delta_{H^1}(\rho)=\sum_h|h\rangle\langle h|\rho|h\rangle\langle h|.
\]

At minimum pointer capacity, every pure dilation is the controlled copy up to
a pointer unitary and sector phases. Strict affine record covariance removes
nonconstant phases. A rank-`r` birth needs exactly `r` fresh pointer trits once
the parent record is retained.

The qualifications are:

1. probability-level Bell locality does not force channel-level locality;
2. none of these axioms forces publication to occur.

## Certificate

- Canonical controlled copies for `3`, `9`, and `27` record values are exact
  isometries, repeatable, reader-order independent, affine-translation
  covariant, and exactly dephasing after the pointer is traced.
- All `661` surjective linear restriction charts between ranks zero through
  three have uniform fibers, exact classical-label naturality, the predicted
  minimal fresh capacity, and exact absorption by the full publication
  pinching.
- Twelve Haar-random orthonormal minimal pointer bases at dimensions `3`, `9`,
  and `27` are pointer-unitarily equivalent to canonical copy below numerical
  tolerance.
- A nonconstant sector-phase dilation differs from canonical copy by
  `sqrt(3)` but gives the same traced channel to `6.21e-17`; strict translation
  covariance fails by `sqrt(3)` and removes it.
- An overlapping-pointer nondemolition control retains source coherence
  `0.305707` and has binary Helstrom error `0.300695`, proving that
  nondemolition without faithfulness does not imply publication.
- The identity/no-record control preserves the coherent state exactly.
- An outcome-dependent spectator-unitary dilation has the exact same sharp
  effects `|h><h| tensor I` as the local copy, but differs in Frobenius norm by
  `2.828427` and changes conditional spectator states by `1.414214`. It passes
  Bell probabilities and fails channel locality.

## Programme consequence

The publication mechanism is no longer a family of plausible measurement
ansätze. If a sharp public holonomy fact exists, the operational channel is
forced; with minimal memory and the declared covariance/locality, its dilation
is forced as well.

The surviving question is genuinely physical rather than algebraic:

> What makes an available closure class become public at all?

The current CST growth laws still allow the coherent identity channel, weak
partial records, or sharp publication. The theorem classifies these as
different physical regimes rather than fixing the trigger between them.

## Premortem audit

| Check | Status | Note |
|---|---|---|
| 1. Analytical test first | CLEAN | The classification follows from exact block form and pointer orthogonality. |
| 2. Observable well-defined | CLEAN | Perfectly distinguishable public records are distinguished from partial records. |
| 3. Smuggled assumptions | CLEAN | Faithfulness and channel locality are explicit hypotheses. |
| 4. Physical vs artifact | CLEAN | All declared charts and ranks are checked; proof is coordinate-free. |
| 5. Effect size | CLEAN | Capacity and defects are exact/order-one. |
| 6. Simplest alternative | CLEAN | No-publication, partial-record, phase, and spectator-twist controls are included. |
| 7. Falsifiability | CLEAN | The result names smaller-pointer, nondephasing, covariance, and channel-local counterexamples. |

## Reproduction

```powershell
python working\support_public_holonomy_publication_uniqueness_gate.py
```

- Proof: `public_holonomy_publication_uniqueness_theorem.md`
- Machine ledger: `support_public_holonomy_publication_uniqueness_gate.json`

