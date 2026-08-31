# Completed cap versus holonomy-read gate

## Verdict

The existing completed-region cap is **not** an actual read of the durable
holonomy archive.  It contracts the rank-two geometry/provenance carrier.  A
separate record-publication map is needed to dephase holonomy.

This is an exact separation, not a failure of the completed-region model.  For
every previously certified classical record block, there are two positive and
record-covariant quantum completions:

1. a coherent Gram completion that retains off-diagonal record terms;
2. a direct-sum completion that deletes those terms and therefore implements a
   record read.

They induce the **same cap POVM**.  Consequently positivity, cap covariance,
record covariance, refoliation consistency, and all pointwise-in-record
probabilities cannot decide between them.

## Why the earlier theorem did not decide this

The completed-region decoherence functional was constructed pointwise for a
durable record `h` and then assembled with a classical record prior.  Its
claims remain correct on that declared domain.  But the construction did not
specify the missing blocks between coherent alternatives `h` and `h'`.

Write

\[
C_h=\operatorname{diag}\!\left(\sqrt{p(h)},\sqrt{1-p(h)}\right),
\qquad
S_a(h)=\sqrt{E_a}\,C_h,
\]

where `E_a` is either outcome of a certified cap effect.  The two extensions
are

\[
D_a^{\rm coh}(h,h')=S_a(h)^*S_a(h'),
\]

and

\[
D_a^{\rm read}(h,h')=\delta_{hh'}S_a(h)^*S_a(h).
\]

Both are Gram-positive and agree exactly when `h=h'`.  The first retains
record coherence; the second is the trace-preserving conditional expectation
onto the published diagonal record algebra.  Nothing in the cap effect itself
chooses the second.

## Exhaustive finite test

The gate used all 60 certified five/six-event cap-family effects, all nine
records in `F3^2`, and all 48 elements of `GL(2,3)`.

| Quantity | Result |
|---|---:|
| minimum coherent-extension eigenvalue | `-2.06e-15` |
| minimum read-extension eigenvalue | `-2.78e-17` |
| diagonal-block disagreement | `0` |
| smallest retained coherent cross-record block | `0.3417` |
| largest read-extension cross-record block | `0` |
| maximum `GL(2,3)` covariance residual | numerical zero |
| cap/read POVM disagreement | numerical zero |
| cap-only archive-state change | `1.11e-16` |
| cap-only archive off-diagonal | `1/9` |
| explicit-read archive off-diagonal | `0` |
| cap-only Fourier Haar defect | `8/9` |
| read-then-Fourier Haar defect | `1.53e-16` |
| one-coordinate Fourier marginal after read | `(1/3,1/3,1/3)` |

The small negative eigenvalues are roundoff.

## Operational statement

Tensoring a cap Lüders instrument with the identity on the archive gives

\[
K_a^{\rm cap}=\sqrt{E_a}\otimes I_h.
\]

It leaves a coherent archive state unchanged.  The published-record instrument
instead has Kraus operators

\[
K_{a,h}^{\rm pub}=\sqrt{E_a}\otimes |h\rangle\!\langle h|.
\]

After summing over the unread record value it applies the dephasing map
`Delta_h`.  The two instruments have the same cap effects
`E_a tensor I_h`, so no cap-outcome experiment can distinguish them.

After `Delta_h`, the conjugate finite Fourier read is exactly Haar: uniform on
all nine `F3^2` outcomes and hence uniform `(1/3,1/3,1/3)` on either one-qutrit
marginal.  Without publication, the same coherent test state gives a delta
Fourier outcome.

## Consequence for the programme

The correct architecture is therefore

```text
global decorated growth with a possibly coherent durable archive
        -> completed-region cap on geometry/provenance
        -> optional named publication of the holonomy record
        -> conjugate provenance read
```

This improves the claim in two ways:

- global `Omega` need not be diagonal, so no unsupported cosmological
  superselection rule is required;
- Haar provenance probabilities are operationally derived **conditional on a
  named completed-boundary publication**, not from cap covariance alone.

The remaining foundational question is now precise: what intrinsic condition
on a completed observer boundary declares a durable record public?  That is an
instrument-selection question, not another amplitude-fit problem.

## Premortem audit

- **Analytic first:** the two explicit Gram completions decide nonuniqueness.
- **No renamed assumption:** contracting a rank-two carrier is not called a
  read of a spectator archive.
- **Exact finite scope:** every certified cap and the full finite record
  covariance group were used.
- **Simplest alternative:** the cap acts only where it was constructed to act.
- **Falsifier:** a unique positive covariant off-diagonal completion, or cap
  Kraus operators forced to resolve `h`, would reject the separation.  Neither
  occurs.

## Reproducibility

- Script: `support_completed_cap_holonomy_read_gate.py`
- Machine ledger: `support_completed_cap_holonomy_read_gate.json`

