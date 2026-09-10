# Retained charged-pair reuse: a second cycle without a source reset

## Result

The retained pair supports a second prescribed cycle without replacing its
two live carriers or resetting their state. **23/23 diagnostics pass.** Old
edge factors and the first pointer remain intact; complete endpoint maps
preserve reference information. A symmetry-compatible nontrivial example
exists, not just a basis-dependent Fourier example.

There is an important distinction:

- **Identity mixing** replays the original charge label.
- **Nontrivial neutral-sector mixing** produces variable second-cycle labels
  conditioned on a fixed first label, while preserving total gauge charge.

The mixer is an explicitly supplied operation. This is a reusable finite
benchmark, not a derived interaction law, an autonomous event generator or
new quantum randomness from an empty universe.

## 1. Fixed resources and the additional operation

Continue the retaining branch of the
[charged delivery protocol](charged_delivery_protocol.md). At its last event
z, both original regular carriers A,B are present. In the neutral code their
basis is |q,-q>, q in F3^2. The first diamond already contains the matching
Fourier character state Phi_q; the connecting edge xz has trivial character.
The first optional pointer, if written, remains a distinct retained system.

The two carriers are charged representations in a **neutral total state**.
They are not the singlet representations of the earlier two-layer benchmark.
Their co-located total-zero sector has dimension nine and permits unitary
mixing within that sector without violating the vertex gauge action.

After the optional first pointer copy, apply a supplied nine-dimensional
unitary U to this neutral sector. Its action on the full 81-dimensional pair
is extended by identity on every other total-charge sector. This is a unitary
on the existing pair, with no ancilla or replacement preparation. The order
"first pointer interaction, then U" at z is specified; these are not generally
interchangeable operations. This composite event convention is not a theorem
about arbitrary channel decompositions into physical events.

The source is still the original coherent, incoherent or trivial neutral
pair. No new charged input is introduced. For a maximally mixed live neutral
pair U leaves its density matrix maximally mixed: the computation checks this
explicitly, preventing an unnoticed purification/reset interpretation.

## 2. The actual continuation

From z send A and B along independent arms to u2 and v2 using the existing
transport signature. Join at x2 retaining both outputs, then continue them
to a later optional read event z2. The total support has nine events and ten
Hasse edges: two diamond cycles connected by their one-parent continuations.

The second read uses only the delivered A carrier and a fresh blank neutral
pointer. Fresh archive factors and optional pointer factors are explicit
new outputs, so the **whole history space is not bounded**. The resource claim
is exactly two persistent charged live carriers, not fixed total Hilbert-space
dimension or absence of every fresh ancilla.

On the neutral code the complete map has the simple form

```text
|q,-q>_source
    -> sum_r U[r,q] |Phi_q>_first |Phi_r>_second |r,-r>_late
                    |R1(q)> |R2(r)>.
```

The two connecting edges, suppressed here, have trivial Fourier character.
R1(q) means q if the first read is on and a common blank otherwise; R2(r) is
defined similarly. All pointers are retained coherently. This formula is
derived from the imported sequential birth routine with explicit token names,
owners and old edges, not supplied as a substitute for checking delivery.

The second arm order commutes after named-event identification for every
(q,r) basis branch and all four read settings. Both tokens survive every
stage; no input is cloned into a second independent token. Total vertex
character coefficients vanish at every stage. The native Hasse routine
checks the final support. Older edges and first pointer values are unchanged.

Normalization follows from U*U=I and orthogonal output columns. The script
checks the full pair unitary, the complete nine-input endpoint isometry and
an arbitrary complex reference input. Earlier publication outcomes are not
postselected or erased to make reuse work.

## 3. Three mixer controls, with their symmetry prices

Let |+>_code=(1/3)sum_q |q,-q>. This is a vector in the live neutral
multiplicity space, not an independently prepared replacement pair.

| Supplied mixer | Formula on the neutral code | H(r given q), bits | Probability r differs from a fixed q |
|---|---|---:|---:|
| Identity | I | 0 | 0 |
| Fourier | U[r,q]=exp(2 pi i r.q/3)/3 | log2(9), about 3.169925 | 8/9 |
| Symmetric reflection | I-2|+><+| | about 2.153174 | 32/81 |

All three preserve the full vertex gauge symmetry. The reflection is
unchanged under all 48 GL(2,3) character relabelings (indeed, all permutations
of the neutral-code labels), including exchange q -> -q of the two carriers.
Thus nontrivial reuse need not select a nonzero charge direction.

The Fourier mixer **does not** commute with the same GL(2,3) action on its
input and output: the maximum tested residual is 1/sqrt(3). It is retained
as a useful diagnostic, not promoted to a fully decoration-relabeling-covariant
law. Full character-automorphism covariance is itself a conditional contract;
vertex gauge covariance and relabeling covariance are different tests.

The reflection has transition probabilities 49/81 on the unchanged label and
4/81 on each other label. Its choice of phase pi is not selected. More
generally I+(exp(i theta)-1)|+><+| would be a family of allowed unitary
choices; nothing here fixes theta. Symmetry permits activity but does not
supply the interaction strength or require the interaction to occur.

## 4. New conditional labels, not a new state source

For any original neutral-code density matrix rho, the joint character
statistics of the two cycles are

```text
p(q,r) = rho[q,q] |U[r,q]|^2.
```

The first archive already distinguishes q in its Fourier-character basis.
Mixing changes what later interactions can correlate with it. Identity gives
r=q with certainty. Fourier makes all nine r possible for a fixed q, including
the trivial original pair. Reflection gives the less uniform, symmetry-safe
alternative in the table.

These are conditional Born probabilities under a supplied unitary and
specified read basis. Their entropy is not a derivation of thermodynamic
entropy, irreversibility, cosmic randomness or a fundamental stochastic clock.
The full state evolves isometrically and may remain pure. Coherent and
incoherent uniform source controls still give the same character-record
statistics; those histograms alone cannot certify quantum coherence.

The physically useful advance over identity replay is that the **same live
resource** can support variable later native/carrier correlations. The price
is a declared interaction within its neutral multiplicity space, not a
fresh source state or an unreported environment reset. This does not select
the charged representation that makes the multiplicity space available.

## 5. Earlier records do not block reuse, but affect joint coherence

The first pointer is copied before U, if that read is enabled. Keeping it
does not change the live pair's marginal at that stage: tracing the old
archive already makes that marginal diagonal in q. Therefore every later
operation confined to the live pair has the same local statistics whether
or not the first read occurred. The script checks that the later r distribution
is unchanged for all three source controls and mixers. The first archive
marginal is also unchanged; the maximum numerical residual is below 2.3e-16.

This does **not** imply identical complete states. A diagnostic makes the
difference explicit. Use the equal-phase coherent source and Fourier mixer,
and compare the first diamond's global loop holonomy h1 with the second
character r (available on the later live pair or its written pointer).

- Without the first pointer, h1=-r with certainty. Their mutual information
  is log2(9), while each marginal is uniform.
- With the first pointer retained and excluded from that particular joint
  diagnostic, h1 and r are independent uniform variables.
- The incoherent source already gives independence, even without the first
  pointer. The trivial-source control does not show that coherent witness.

This is interference/conditioning across a retained history, not retrocausal
change of the first archive marginal. The first h1 is a **global archive
observable**, not a variable newly delivered to the final reader. No protocol
here grants that reader access to the old diamond or demonstrates local
measurement of h1. The witness is not a geometry claim or a new quantum
phenomenon; it is a useful audit that full information and local record
statistics have not been confused.

If a pointer is ignored in a reduced-state calculation, its exact Gram
factor is included: tracing R1 imposes q=q' when the first read is on; tracing
the final live pair imposes r=r'. The later pointer duplicates an already
retained r label, so it does not further dephase the archive-only restriction.
The implementation retains every pointer. No physical erasure or objective
collapse is assumed.

## 6. Premortem and scope

| Check | Status | Finding |
|---|---|---|
| 1. Analytic first | CLEAN | The complete coefficient map and complementary-output overlaps determine the comparison before numerical enumeration |
| 2. Observable | CLEAN | Conditional character entropy, local record distributions and global holonomy correlations are distinct |
| 3. Assumptions | CLEAN for benchmark | Charged pair, U, fixed support, pointer settings and event ordering are explicit choices |
| 4. Algorithm artifact | CLEAN | Both second-arm orders agree; no random trajectory or clock-index interpretation |
| 5. Scale | CLEAN | Exact two-cycle probabilities and finite information quantities, not a scaling claim |
| 6. Simplest explanation | CLEAN | Unitary neutral-sector mixing creates later correlations; no reset or spontaneous state preparation is inferred |
| 7. Falsifier | CLEAN | Lost token, changed old record, gauge mismatch, nonunitary mixer or failed reference recovery would reject reuse |

The premortem required identity replay, a symmetry-compatible mixer, mixed
and trivial source controls, and retention of the first pointer. The
documentation skill keeps "new charged resource," "new archive output" and
"new optional pointer" separate. Fourier's extra covariance claim is rejected,
not buried inside the overall passing diagnostic count.

The charged alternative now has a demonstrably reusable live interface on a
prescribed support. It still lacks a selected U, preparation law, rule choosing
joins versus other events, or a proof that the universe follows this protocol.
The old singlet/Haar benchmark is not modified. No CSG Bell ratio, continuum,
metric or autonomous quantum growth claim follows.

## 7. Next useful consolidation

Rather than enlarge the geometry sample, derive the exact repeated-cycle
update and separate what belongs to its **record process** from what remains
in the full quantum history. The two-cycle result suggests a transition matrix
P[r,q]=|U[r,q]|^2 for those character statistics; it does not make the complete
quantum state Markovian or identify all histories with classical records.
An all-depth statement should specify the retained-interface map and its
assumptions first. This would consolidate the reusable mechanism and expose
the remaining freedom in U, rather than choose another fitted parameter.

That derivation is proposed, not completed here. No law or programme mechanism
is adopted and no prediction ID is added.

## Reproduction

Run `python working/support_retained_pair_reuse_gate.py`.
[Script](support_retained_pair_reuse_gate.py) and
[certificate](support_retained_pair_reuse_gate.json).

The script checks 81 (q,r) branches in four read settings, both second-arm
orders, three mixers and three source density controls. It independently
extends the mixers to the full 81-dimensional pair and checks their symmetry.
The earlier sequential birth routine and native Hasse routine are reused;
the source certificate and dependency files are hashed. The sparse complete
map and 81-dimensional two-archive code avoid a large dense full-history
tensor. Reference recovery residual is below 1.4e-16. No large simulation or
comprehensive rerun of every upstream suite is claimed.

Follow-up: [repeated-cycle record theorem](repeated_cycle_record_theorem.md)
derives the all-finite-depth isometry and character chain, distinguishes the
live CPTP channel, and exhibits equal-record-kernel mixers with different
quantum predictions. Repetition is no longer an open numerical-depth question
for the prescribed retained-cycle architecture.
