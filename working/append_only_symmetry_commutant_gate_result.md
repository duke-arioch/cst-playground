# Automorphism/naturality commutant gate

## Decision

**Symmetry narrows the dynamics but does not uniquely select it.**

This is a useful negative result.  The previously persistent visibility or
\(\lambda\)-freedom is not a poor parametrization: it is exactly the freedom
left by the relevant operator commutant.

The gate deliberately compared multiple symmetry actions.  The finite chain
theorem does not declare one of them fundamental, so selecting the largest
convenient group in advance would have smuggled in the conclusion.

This census starts after the previously derived (S_3)-natural alternating
reduction from the 81-state closed-history ledger to the nine-state terminal
register (K).  It answers the remaining Hesse/fiducial-selection question on
that register.  It does not classify arbitrary effects that refuse to factor
through the terminal read.

## Exhaustive census

The physical ledger is (K=\mathbb F_3^2), with nine classical labels and
Hilbert space \(\ell^2(K)\).  All group elements were exhausted.

| candidate action | group operators | label orbits | diagonal-weight dimension | full operator-commutant dimension | preserves (E_H)? |
|---|---:|---|---:|---:|---|
| causal top image (k\mapsto\pm k) | 2 | (1,2,2,2,2) | 5 | 41 | yes |
| additive ledger (GL(2,3)) | 48 | (1,8) | 2 | 6 | no |
| classical affine (AGL(2,3)) | 432 | (9) | 1 | 2 | no |
| canonical magnetic translations | 9 | (9) | 1 | 9 | yes |
| magnetic translations plus top parity | 18 | (9) | 1 | 5 | yes |
| Hesse monomial affine stabilizer | 216 | (9) | 1 | 2 | yes |

The residuals establishing membership in the listed commutants are below
\(4\times10^{-16}).

## What bare CST and the Weyl ledger provide

The causal permutation action alone leaves a 41-dimensional operator space.
It is far too weak to select an instrument.

The symplectic ledger supplies a canonical magnetic action

\[
M_{(a,b)}|q,p\rangle
=\omega^{bq}|q+a,p+b\rangle.
\]

This action preserves the Hesse projector, but its commutant has dimension 9.
Adding the causal parity reduces the dimension to 5, still leaving many
inequivalent effects.  Therefore the chain complex, symplectic form, Weyl
cocycle, and causal top action do **not** derive the Hesse instrument.

Because the magnetic action is transitive on (K), every invariant diagonal
growth weight is uniform.  Any nontrivial decoration-sensitive response must
therefore use coherence, condition on additional causal data, or break this
symmetry.  It cannot be a nonuniform classical function of the terminal
\(K\)-label alone.

## The full Hesse lift

For every affine relabeling (k\mapsto Ak+t), the gate solved rather than
assumed the phase equations for a monomial quantum lift.  The result is exact:

- all 216 maps with \(\det A=1\) possess a lift;
- all 216 maps with \(\det A=-1\) fail;
- the successful lifts close projectively to
  (1.90\times10^{-15});
- their common operator commutant has dimension 2 and is exactly

\[
\operatorname{Comm}(G_H)
=\operatorname{span}\{E_H,I-E_H\}.
\]

Thus every invariant binary selected effect is

\[
F_{a,b}=aE_H+b(I-E_H),
\qquad 0\le a,b\le1.
\]

Even fixing the trace leaves one continuous parameter.  The gate exhibits two
distinct invariant effects of trace 3.3 separated by Frobenius distance
0.4243.  Symmetry therefore does not determine visibility.

There is, however, a conditional uniqueness result.  (E_H) is a rank-three
projector, and among the invariant projectors it is the unique one of rank
three.  Consequently:

> Hesse monomial covariance + sharpness + rank three selects (E_H).

Neither the Hesse monomial lift nor sharpness has yet been derived from bare
CST, so this is a narrowed target rather than a completed derivation.

## Classical and quantum naturality are different

The ordinary affine permutation representation has commutant

\[
\operatorname{span}\{I,J\},
\]

where (J) is the all-ones operator.  Averaging (E_H) over this classical
action changes it by relative Frobenius distance 0.7906.  Requiring both the
classical affine permutation action and the Hesse monomial action as fixed
symmetries leaves a one-dimensional intersection: scalar effects only.

This is not an inconsistency.  It says that a quantum phase-space symmetry is
a projective/monomial lift, not the corresponding bare permutation action.
Demanding both erases precisely the phase information one hoped to retain.

## Premortem ledger

| check | status | note |
|---|---|---|
| analytical test first | CLEAN | Every commutant is the kernel of a finite linear system. |
| observable well-defined | CLEAN | Operator commutant and invariant-effect cone are representation-invariant. |
| smuggled assumption | CLEAN AFTER CORRECTION | Nested candidate actions were compared; none was declared fundamental. |
| physical vs algorithmic | CLEAN | Complete finite groups were exhausted; no sampler or update ordering was used. |
| effect size | CLEAN | Dimensions are exact; numerical values are residual checks only. |
| simplest alternative | CLEAN | The boring explanation of \(\lambda\)-freedom—the two-block commutant—is correct. |
| falsifiability | CLEAN | A one-dimensional Hesse commutant or a unique normalized positive effect would have established symmetry selection; neither occurred. |

## Where this points next

The correct next gate is no longer another symmetry enlargement.  Enlarging
the classical symmetry scalarizes the response, while the Hesse symmetry has
already reached its natural two-block endpoint.

Instead, test whether **append/sewing composition forces repeatability or
sharpness** of a terminal read.  Algebraically, take the complete invariant
family (F_{a,b}), construct all covariant CP instruments realizing it, and
impose the physical consistency condition that rereading an unchanged closed
ledger neither changes nor randomizes the recorded outcome.  If that condition
forces (a,b\in\{0,1\}), then the nontrivial rank-three branch uniquely gives
\(E_H).  If unsharp repeatable instruments remain, sharpness is an independent
postulate and this route has reached its endpoint.
