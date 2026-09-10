# Repeated retained cycles: classical records, quantum channel and coherent history

## Result and status

For the supplied retained-cycle architecture, a fixed neutral-sector unitary
U determines an exact character-record transition matrix

```text
P[r,q] = |U[r,q]|^2.
```

This statement holds at every finite depth by composition, not by extrapolating
a simulation. **17/17 numerical checks pass**, including explicit histories
through five cycles and 59,049 paths at the largest depth.

The record chain is not the complete quantum process. Two fully
symmetry-compatible mixers can have identical P at every depth while yielding
different coherent histories and different results under a fixed coherent
intervention. Conversely, it would be incorrect to conclude that the live
quantum channel must be non-Markovian: it too has a time-homogeneous CPTP
description. These are distinct descriptions, not competing labels for the
same data.

This is a conditional model-level theorem using elementary isometry and
finite-probability identities, not a claimed new general Markov theorem or
an autonomous quantum-causal growth law. It consolidates the
[two-cycle reuse benchmark](retained_pair_reuse.md).

## 1. Assumptions kept fixed

Use the same two regular charged carriers, co-located neutral code of
dimension nine, retaining joins, causal delivery and native archive factors.
Each cycle emits an orthonormal diamond-code vector Phi_q and preserves the
live neutral label |q,-q>. Connecting edges have trivial character. All old
edges and already written pointers persist. No old archive is an input to a
later operation.

A fixed U acts on the neutral multiplicity space between emissions, extended
by identity on the other total-charge sectors. Read/no-read choices are
predetermined optional coherent pointer copies of the delivered character.
There is no feedback from records, no adaptive choice of U, and no operation
accessing old archive coherences. The number and arrangement of cycles remain
prescribed; completing a cycle is not itself a selected occurrence law.

The live neutral code is written as |q> below, with its two physical carriers
understood. The archive code |q>_A means Phi_q, not a separately invented edge
factor or published pointer. These abbreviations suppress only fixed trivial
edge factors and unused orthogonal sectors.

## 2. The retained-interface map and induction

One cycle after its mixer is the isometry

```text
V_U = sum_(r,q) U[r,q] |r>_Anew |r>_Lnew <q|_Lold.
```

It acts on the existing live pair and fresh archive outputs. Since the r
columns on the output are orthonormal, V_U*V_U=U*U=I. The first unmixed
emission is V_I on the supplied source state.

After n cycles, for a source vector with coefficients alpha_q,

```text
|Psi_n> = sum_(q0,...,q(n-1))
          alpha_q0 product_(t=1,...,n-1) U[q_t,q_(t-1)]
          |q0,...,q(n-1)>_archives |q(n-1)>_live.
```

A pointer at any chosen cycle simply appends that cycle's basis label; an
unread pointer remains blank. It does not change the displayed coefficients.
For a mixed source rho, the complete density matrix uses rho[q0,q0'] times
the unprimed product and the conjugate primed product. Nothing requires rho
to be diagonal or uncorrelated with a reference.

Induction is direct: applying I_old tensor V_U adds the next factor U and
the next archived label. Each step is isometric, so every finite composition
is normalized and preserves the complete source/reference state. The prior
local intertwiners supply gauge matching and interchange of the independent
arms within each cycle. No new all-causet refoliation theorem is inferred
from this prescribed sequence of cycles.

This is an all-finite-depth construction. No infinite-history density operator,
continuum limit or bare partial-trace projectivity including an unchanged
live boundary is asserted. The live boundary is updated, not appended as a
second untouched copy of its old state.

## 3. Exact classical character statistics

Projecting the archive labels in their character basis gives

```text
p(q0,...,q(n-1)) = rho[q0,q0]
                   product_(t=1,...,n-1) P[q_t,q_(t-1)].
```

The old archive columns are orthogonal. Therefore these diagonal probabilities
are the same whether the corresponding optional pointers were written or
not. This is a statement about potential diagonal reads and their recorded
subsets, **not** a claim that every causal occurrence has physically published
a complete classical record.

Unitarity implies both column and row sums of P equal one. Summing the final
character therefore recovers the shorter cylinder probability. Summing any
unread intermediate labels gives the statistics of the selected read subset.
For predetermined gaps of k cycles, the transition is P^k. Thus the
character statistics define a consistent classical Markov chain, and the
uniform distribution is stationary.

The source for this chain is diag(rho), not an independently postulated
classical ensemble replacing rho. The full state's phase and off-diagonal
information has not disappeared from the formula in section 2.

Fixed U and the absence of feedback are essential. Prespecified differing
U_t would give an inhomogeneous version; a history-dependent controller or
additional coherent intervention changes the assumptions and may require
an enlarged state description. Optional diagonal pointers alone do not
change the chain under the current no-feedback contract.

## 4. The live quantum channel is also exact

Tracing only the freshly emitted archive code yields

```text
Lambda_U(sigma) = Delta(U sigma U*)
K_r = |r><r| U,       sum_r K_r* K_r = I,
```

where Delta removes off-diagonal entries in the charge-code basis. This is
a time-homogeneous CPTP channel on the live interface. At the autonomous
cycle boundaries the live state is diagonal because it is correlated with
orthogonal archive labels. Restricting Lambda_U to those diagonal states
gives P exactly.

There is no contradiction between a Markovian reduced quantum-channel
description and coherent retained history: each step interacts with fresh
archive factors, which are then excluded from that reduced description.
The claim is **not** that the complete history must exhibit a particular
technical form of quantum non-Markovianity. No such diagnostic is made.

The global history remains pure for pure input when all outputs, including
coherent pointers, are kept. Replacing it by its diagonal character-record
mixture is an additional restriction, not equality of physical states.

## 5. The permitted mixer family gives an exact relaxation example

For the previously supplied symmetric family, let

```text
J = |+><+|,   |+> = (1/3)sum_q |q>
U_theta = I + (exp(i theta)-1) J
lambda_theta = 1 - (4/9) sin^2(theta/2).
```

Then direct calculation gives

```text
P_theta = lambda_theta I + (1-lambda_theta) J
P_theta^m = J + lambda_theta^m (I-J).
```

Here J has every matrix entry 1/9. The formulas are checked for several
angles, including identity and reflection, and powers through 25. They imply
exact decay of a probability vector's deviation from uniform by
lambda_theta^m whenever theta is not a multiple of 2 pi. At theta=pi the
factor is 5/9 per transition. At theta=0, every distribution is stationary:
unitarity alone does not guarantee unique equilibrium or mixing.

The Fourier mixer gives P=J and forgets the previous character distribution
in one transition, but still has its separately noted same-action GL2
covariance failure. These comparisons do not select Fourier or reflection.
For the symmetric family theta remains a supplied parameter.

Cycle count is not derived proper time, the decay factor is not a physical
clock rate, and stationary uniform character statistics are not a derivation
of a thermal state or cosmic equilibrium.

## 6. Identical record chains can represent different quantum dynamics

Take U_+ = U_(pi/2) and U_- = U_(-pi/2). Both commute with all permutations
of the neutral-code labels, hence with the tested character automorphisms
and carrier exchange. They have identical P, so the passive record laws
coincide for every source diagonal and every finite depth.

### Complete-history witness

Start with the trivial source label and consider one mixed emission after
the first cycle. The two complete states have coefficients U_+[r,0] and
U_-[r,0] on the same orthonormal archive/live basis. Their squared overlap is

```text
|<Psi_+|Psi_->|^2 = 49/81,
trace distance = sqrt(32)/9, about 0.628539.
```

These states lie in the same globally neutral sector, with fixed common
basis and source conventions. A joint projector onto one of them is a
gauge-invariant mathematical discriminator. This does not grant a local
reader access to the required old archive factors. It establishes that P
does not determine the complete quantum history.

### A coherent live-interface probe

There is also an operational channel distinction without claiming access to
old edges. Supply the fixed neutral-code probe

```text
|probe> = (|0> + i|1>)/sqrt(2)
```

to the live mixer input, then read the emitted/delivered character. Both
states in this superposition have total charge zero. On the trivial live
input this probe could be prepared by an additional declared local neutral
unitary; no purification of a mixed pair is implied.

The two resulting outcome distributions have total-variation distance 2/9.
Their q=0 and q=1 probabilities swap between 49/162 and 85/162; every other
outcome has probability 2/81. The same prepared probe and read are used for
both maps. Thus their live CPTP channels are also different on coherent
inputs, despite agreeing on all diagonal inputs.

This intervention is outside passive record-only observation. It does not
invalidate the Markov-chain formula: it changes its diagonal-boundary
premise. It also makes the phase distinction more than a claim based solely
on differently written matrix entries. No particular probe or mixer is
adopted into the programme.

## 7. Verification, premortem and limits

The gate enumerates character paths at depths 1 through 5 for five mixers
and coherent, mixed, trivial and generic density inputs. It checks path
normalization, endpoint matrix powers, cylinder marginalization, all read
subsets at depth 3, complete-map isometry, the live-channel partial trace,
the exact phase-family powers and both same-P discriminators. The proof of
arbitrary finite depth is section 2, not the finite enumeration.

| Check | Status | Finding |
|---|---|---|
| 1. Analytic first | CLEAN | Compose the retained-interface isometry and derive its diagonal statistics before testing depth |
| 2. Observable | CLEAN | Passive records, coherent live probes and complete-history observables are separately specified |
| 3. Assumptions | CLEAN for conditional theorem | Fixed U, retained archive, prescribed cycles and no feedback remain explicit |
| 4. Algorithm artifact | CLEAN | Exact formulas and bounded full path sums, not fitted trajectory statistics |
| 5. Scale | CLEAN | Finite-step decay and discriminator sizes are exact; no physical-time or continuum identification |
| 6. Simplest explanation | CLEAN | Orthogonal emitted labels give the classical restriction; amplitudes retain information absent from P |
| 7. Falsifier | CLEAN | Failure of normalization, cylinder consistency or the computed partial trace would reject the derivation |

The premortem prevented two opposite overclaims: identifying the full process
with its classical chain, and declaring the quantum dynamics non-Markovian
merely because the classical chain is incomplete. Documentation separates
the three descriptions. The debugging skill isolated an integer dtype in
the trivial-state probability control; the prior was explicitly converted
to floating point and the entire gate rerun successfully. The failed initial
run produced no accepted certificate.

## 8. Consolidation and the next boundary

This closes the repetition question for the fixed retained-cycle architecture:
there is no need for a larger depth scan to establish its normalization,
record update or source-free live-resource reuse. State and interaction
choices remain visible, and a purely record-level fit would underdetermine
the quantum operation.

The unresolved next boundary is **event structure and occurrence**, not
whether another scripted cycle works. A useful next audit would list the
smallest typed menu of enabled operations on these delivered resources and
identify its shared-input conflicts, without assigning weights or declaring
that every enabled operation must fire. That would distinguish a reusable
process on prescribed support from a candidate autonomous growth interface.
No such menu or law is installed here.

No new cosmological state principle, selected coupling, CSG Bell certificate,
geometry result or prediction ID is introduced.

## Reproduction

Run `python working/support_repeated_cycle_record_gate.py`.
[Script](support_repeated_cycle_record_gate.py) and
[certificate](support_repeated_cycle_record_gate.json).

The largest path-sum isometry residual is about 1.21e-13; the live-channel
residual is below 2.8e-17. Both are below the 1e-10 threshold. Earlier source
certificates and files are hashed; the classical path recursion and quantum
partial-trace controls are recomputed independently. No comprehensive rerun
of unrelated upstream gates is claimed.

Follow-up: [enabled-operation menu audit](enabled_operation_menu_audit.md)
separates the available T/K/F signatures and their input conflicts from an
occurrence law. Uniform menu choice fails a probability square, and the
two-live-line budget imposes width at most two; neither is promoted to a
physical law or geometric prediction.
