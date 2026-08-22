# Retained-information RG

## Question

Does the uniform IR point of the canonical POVM marginal mean that quantum
information is destroyed, or does the full Bell-transparent instrument move it
into the retained causal record?

## Necessary distinction

The POVM effects do not determine the blocked instrument. Three channels must
be kept separate:

1. the canonically coarse-grained effect marginal;
2. the actual sequential Lueder channel on the surviving interface qutrit;
3. the coherent complementary channel carried by the fine-history record.

Reconstructing a new Lueder instrument from the coarse effects resets the
second and third objects. The previous tetrahedral RG correctly described the
effect marginal, but it could not decide where quantum information went.

## Construction

For effects `M_h`, use the already-derived Bell-local Kraus operators

```text
K_h = sqrt(M_h).
```

At each binary depth the actual channel is composed with itself. Fine history
is retained coherently, while the public coarse outcome receives the same
inverse-of-two `Z3` label pullback as before. A singular-value compression of
the Kraus family gives the minimal complementary environment up to an
isometry. Since the input is a qutrit, this environment never needs dimension
greater than nine.

The following quantities are measured on a reference-entangled qutrit:

- negativity of the surviving-interface Choi state;
- negativity of the coherent archive Choi state;
- coherent information of the archive for maximally mixed input;
- singular values of the interface channel on traceless operators.

An outcome-dephased history is the classical control. Its channel is
classical-output and therefore has exactly zero Choi negativity.

## Calibration

The diagnostics give

```text
identity channel:
  interface negativity  1
  archive negativity    0

completely depolarizing channel:
  interface negativity  0
  archive negativity    1.
```

Thus the complementary-channel convention passes the no-hiding calibration.

## Generic retained flow

For the representative microscopic point `scale=0.7, lambda=0.6`, from one to
256 fine events:

```text
effect distance from uniform       5.197e-1  -> 1.831e-14
largest interface traceless mode   0.919025  -> 4.090e-10
interface Choi negativity          0.758722  -> 0
coherent archive negativity        0.187374  -> 1.000000
archive coherent information      -0.405983  -> 1.098612 = log(3)
minimal archive dimension          7         -> 9
```

The archive coherent information becomes positive after four fine events and
then converges to the full qutrit value `log(3)`. Quantum information is not
merely copied into a classical outcome variable: the dephased-record control
remains at zero negativity while the coherent record becomes maximally
entangled with the reference.

A near-sharp point `scale=0.1, lambda=0.9` gives the same endpoint more slowly:
archive negativity reaches `1.000000` and coherent information reaches
`log(3)` by 256 events. The uniform-curvature sharp frame reaches it still
faster.

## Re-Luederization fails maximally

At depth zero the actual instrument and the Lueder instrument reconstructed
from its effects agree. At large depth the effect marginal is uniform, so
re-Luederization would produce the identity channel. The actual sequential
channel is instead nearly completely depolarizing on the surviving interface.
Their superoperator residual approaches

```text
1.000000.
```

Therefore repeatedly replacing a blocked instrument by `sqrt(M_coarse)` erases
the retained-history sector and reverses the information-flow conclusion. The
uniform effect fixed point is not a complete instrument fixed point.

## Fixed-point controls

- At the uniform and flat-scalar points, the interface channel is the identity;
  the qutrit information remains local and the archive is trivial.
- At the flat-sharp point, projective dephasing preserves a two-dimensional
  traceless classical algebra. Neither the interface nor archive alone carries
  reference entanglement; the phase information resides in their joint
  correlations.
- At generic curved points, the interface loses every traceless mode and the
  coherent archive asymptotically carries the full quantum qutrit.

These are distinct information phases sharing the previously classified
effect-level fixed structure.

## Causality and normalization

Across all cases and depths:

```text
worst channel completeness residual     4.01e-13
worst unread-spectator archive effect   2.22e-16.
```

The retained record may encode the event-read qutrit but remains independent
of an unread ancestral spectator, exactly as required by the register-aware
Bell rule.

## Verdict

The information-transfer gate passes:

> Canonical blocking makes local growth effects universal and uninformative,
> while the actual coherent instrument transfers the microscopic qutrit into
> a finite retained causal archive. Classicalizing the record destroys this
> transfer.

This directly supports the proposed decorated-CST escape architecture. The
Markov-looking IR marginal is what remains after the conserved coherent record
is ignored; it is not the complete dynamics.

## Constructive caveat closed

The follow-up finite-archive gate constructs the missing scale-independent
map explicitly.  For each public outcome it expands the path Kraus operators
in the fixed Weyl basis and uses the positive square root of their coefficient
Gram matrix as a canonical `M9` factor.  All five four-leaf bracketings,
`S3` covariance and an entangled-spectator control pass at machine precision.

The construction also sharpens the public bookkeeping: strict associativity
requires the unscaled total outcome together with block size modulo three.
The inverse-two canonical label is a derived two-event read, not a fundamental
binary law valid through a three-event block.  See
`outcome_resolved_archive_functor_result.md`.

## Reproduction

```text
python working/retained_information_rg.py
```

Machine-readable output is in `retained_information_rg.json`.
