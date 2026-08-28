# Completed-carrier commutant and quantum-memory gate

## Verdict

**There is a noncommutative covariant carrier algebra, but the existing
append/cap dynamics cannot activate it.**

The completed 72-state support carrier is not algebraically classical.  The
commutant of all three certified causal actions and all six associator
generators has complex dimension `60`.  Its Hermitian
part therefore has real dimension `60`.  This
splits into

```text
classical diagonal orbit reads       8
coherence-only directions            52
```

The eight diagonal directions correspond exactly to carrier orbits of sizes
`[6, 6, 6, 6, 12, 12, 12, 12]`.  An explicit coherence direction and an invariant
orbit projector have commutator norm
`1`, so the algebra is
genuinely noncommutative rather than merely a large commutative set of labels.

## What `Q_raw` does and does not remove

In the resolved-newborn gauge,

\[
 Q_{\rm raw}=\frac{1}{\sqrt5}
 [U_A\; U_F\; U_P\; U_Q\; U_R].
\]

Every completed-carrier operator `X` has the canonical domain lift

\[
 \widehat X=\bigoplus_s U_s^*XU_s,
 \qquad Q_{\rm raw}\widehat X=XQ_{\rm raw}.
\]

The maximum numerical intertwiner residual for the explicit noncommutative
witness is `0.000e+00`.  Normalized face
restriction preserves the same block lift.  Thus `Q_raw`, causal covariance,
associator covariance, and cylinder consistency do **not** force the
completed-carrier commutant to be scalar.

This is kinematic room, not yet quantum backreaction.

## Why the room is dormant

Transporting the existing `K_t` family to the common child gauge gives
exactly

\[
 K_t=\left(\frac{1-t}{5}I_5+t|\Omega_5\rangle\langle\Omega_5|\right)
 \otimes I_{72}.
\]

The tested factorization residual is
`0.000e+00`.  Existing cap effects
act on the sector factor and as identity on the internal carrier.  For an
arbitrary diagonal payload state, conditioning on either nonzero-probability
cap outcome returns the identical internal state; the worst residual is
`3.469e-18`.

Consequently none of the `52` coherence-only
directions is populated or read by the current construction.  The large raw
commutant is physically silent on the presently reachable state family.

## Recovery classification

There are two logically different meanings of “unread CSG recovery.”

1. Requiring the ordinary CSG probability for **every quantum state** on the
   completed carrier forces each geometry effect to be `p_g I`.  The response
   space is scalar, of dimension `1`.
2. Requiring recovery only for all currently allowed orbit-diagonal payload
   states fixes the eight diagonal orbit values but leaves
   `52` off-diagonal directions.  A
   positive binary effect of the form `I/2 + epsilon H` exists with the
   displayed test `epsilon=0.25` and spectrum
   `[0.25,
   0.75]`.

That effect changes an optimally coherent carrier state's probability by
`0.25`, while changing every
diagonal payload probability by at most
`0.000e+00`.  But selecting `H` from a
52-dimensional family and preparing a state that detects it are both new
physical choices.  Neither follows from `Q_raw` or `K_t`.

## Consequence

The earlier binary forecast—“scalar commutant or unique backreaction”—was too
optimistic.  The actual answer is a third case:

```text
noncommutative carrier algebra exists
        +
current states and caps factorize across it
        =
latent but operationally inaccessible quantum memory.
```

Within the frozen architecture, quantum-boundary/classical-bulk behavior is
therefore still forced operationally.  Escaping it requires a canonical map
that transfers sector/history coherence into the internal carrier, or a new
preparation/effect law on that carrier.  Choosing an arbitrary commutant
direction would only rename the underselected feedback problem.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Monomial pair orbits classify the commutant exactly; no optimizer is needed. |
| Observable well-defined | CLEAN | Discarded sector multiplicity and completed-carrier operators are separated. |
| Smuggled assumptions | FLAG | Choosing one of 52 dormant coherence directions as a growth effect is new dynamics. |
| Physical vs algorithmic | CLEAN | Dimensions are invariant commutant dimensions, not enumeration coordinates. |
| Effect size | CLEAN | A positive order-one witness exists, but its effect on reachable states is exactly zero. |
| Simplest alternative | FLAG | The large algebra reflects inaccessible carrier coherence unless a transfer mechanism is supplied. |
| Falsifiability | CLEAN | A nonfactorizing existing cap-to-carrier channel would activate the witness and reverse the operational conclusion. |

The premortem flags stop the programme from installing the witness as a new
kernel.  The classification itself is the result.

Reproduction:

```text
python working/support_completed_carrier_commutant_gate.py
```
