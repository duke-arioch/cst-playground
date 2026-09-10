# Selection/backaction on the charged native interface

## Result

The fixed-interface classification has two levels:

1. **Individual branches:** state-sensitive selection is allowed by charge
   conservation. Unary and distinct-parent effects read charge populations;
   co-owned pairs additionally permit effects sensitive to coherence within
   a fixed total-charge sector.
2. **A complete native next-birth instrument:** after summing the internal
   outcomes of each candidate, every candidate effect must be diagonal in
   the individual live-charge basis. The sole co-owned pair-consuming event
   Kc has no other native candidate that can cancel its off-diagonal terms
   in the normalization equation.

The second result is an arbitrary-finite-width necessary-condition theorem,
not an extrapolation from small fronts. It does not use spectator odds,
strict positivity, a terminal cutoff, or fitted coefficients.

It does NOT say quantum mechanics disappears. Internal record outcomes can
remain coherence-sensitive; conditional backaction can mix charges within
allowed sectors; later probabilities can depend on the resulting populations
and delivered records. It does not provide a normalized, refoliation-consistent
all-depth law for that sequence.

The script passes **18 exact diagnostic checks**. No event type, carrier,
publication trigger, law coefficient, or replacement locality axiom is adopted.

## 1. Scope: what is being classified

We use the charge-only regular carriers of
[vertex signature classification](vertex_intertwiner_signature_classification.md)
and [charged delivery](charged_delivery_protocol.md), with G=F3^2. A live
carrier has nine character states. This is not the earlier three-dimensional
port and not the enlarged neutral-stamp candidate. Character charges here
are not the unsigned incidence register B_plus a.

An event acts only on its specified consumed live inputs and fresh outputs;
older archive factors, older pointers, and unconsumed live factors are
identities. Distinct input owners are actual incomparable Hasse parents for
the binary signatures. Co-owned inputs transform under one common parent
gauge, not independent fictitious gauges.

We allow linear CP event branches with gauge-neutral outcomes and no charged
reservoir. At the retained-amplitude level each branch intertwines the parent
and newborn gauge actions. Neutral outcome records, if used, are explicit
outputs; they are not erased to normalize a selected branch.

This is a **signature-preserving classification**, allowing changes to the
conditional coefficients/backaction. It does not pretend to keep the exact
old representative map unchanged: the previous
[linearity theorem](spectator_odds_provenance_audit.md) forbids informative
selection under that stronger all-input requirement. Co-owned mixing was
already a supplied possibility in [retained-pair reuse](retained_pair_reuse.md),
not a uniquely selected native interaction.

For the full-menu theorem below, candidates are exclusive event alternatives
with complete internal outcomes. Thus they define an instrument with effects
summing to identity on the full declared live input domain. Coherent alternatives
without an orthogonal event label need a different normalization analysis;
they are not ruled out by calling them an instrument here.

The enabling rule is the existing `menu` in
[native occurrence module](support_split_occurrence_normalization_gate.py):
two unary candidates per token, one Kc per co-owned unordered pair, and Ki/F
only for incomparable distinct-owner pairs. No structural alternatives are
added to make a complementary outcome into a different event signature.

## 2. General block classification

At distinct parents u_i, let the total incoming charge r_i have multiplicity
M_i(r_i). Write alpha=(r_1,...,r_m), d_alpha=product_i M_i(r_i). The outgoing
live charge t has multiplicity N(t). Independent parent and newborn gauges
force the new edge labels to be r_i and t=sum_i r_i.

Consequently every allowed Kraus amplitude L_mu has blocks

```text
B_(mu,alpha): C^(d_alpha) -> C^(N(sum_i r_i)),

L_mu = direct sum_alpha [new edge tuple alpha tensor B_(mu,alpha)],
E = sum_mu L_mu* L_mu
  = direct sum_alpha sum_mu B_(mu,alpha)* B_(mu,alpha).
```

Here the displayed edge tuple distinguishes sectors; the full map also moves
the live ownership to the newborn. The proof is direct character matching:
a nonzero matrix entry must have identical coefficients of every independent
vertex gauge parameter. Within equal-character multiplicities there is no
further restriction from that matching alone.

Trace-nonincreasing branches have 0<=E<=I. For a single Kraus amplitude,
each effect block has rank at most N(sum r_i); R Kraus amplitudes give the
bound rank(E_alpha)<=R N(sum r_i). Conversely those rank bounds permit block
factorizations. For all current native signatures N>=d_alpha, so **every
positive contraction in this block algebra is realizable at branch level**:
choose an allowed isometry V and use L=V sqrt(E).

This last formula is a realization, not a derivation of E. It changes the
conditional action unless E is scalar on the relevant domain. In general E
does not fix the backaction: different B blocks and retained environments can
have the same effect. This prevents replacing a complete instrument by an
effect table alone.

For n=|G| regular abelian charge states:

| Input ownership / native candidates | Input multiplicities | Allowed effect algebra | Real dimension of Hermitian effects |
|---|---|---|---:|
| One carrier / T or S | One per charge | Diagonal functions of q | n |
| Two distinct parents / Ki or F | One per ordered pair (q,r) | Diagonal functions of (q,r) | n^2 |
| Two co-owned carriers / Kc | n states per fixed total t | Direct sum_t M_n(C) | n^3 |

For n=9 these dimensions are 9,81,729. Co-owned off-diagonal effects are not
forbidden by gauge symmetry: they compare different decompositions of the
same total. Conversely a two-parent join cannot test that input relative
phase using these signatures. Its new edges distinguish the separately
gauged incoming charges. Changing its outgoing decomposition does not change
that effect restriction.

The dimensional classification concerns the gauge/access contract above.
Additional symmetry axioms could restrict it further. No extra GL relabeling
axiom or nonabelian generalization is assumed in the theorem.

## 3. A coherence-sensitive complete read on the existing pair

Let P project onto the uniform neutral vector

```text
|+> = (1/3) sum_q |q,-q>.
K0 = (3/5) I + (1/5) P,
K1 = (4/5) I - (1/5) P.
```

On the full 81-dimensional pair, P vanishes outside total zero. Both operators
preserve total charge, and

```text
E0 = K0* K0 = (9/25) I + (7/25) P,
E1 = K1* K1 = I-E0.
```

Their eigenvalues are 9/25 and 16/25, so neither outcome relies on vanishing
probabilities. Composing each K_r with the native retaining map V_Kc gives
branches J_r=V_Kc K_r. With a retained two-outcome neutral record,
`W=sum_r |r>_R J_r` is an isometry. This is an explicit optional instrument
using the existing pair and an explicitly supplied record capability, not
an unrecorded collapse or a new carrier species.

The numbers are rational diagnostic choices. They select no coupling. The
same contrast exists for a nonconstant filter on P; these values simply
permit exact arithmetic. The example also respects input exchange and all
48 GL(2,3) relabelings, so no chosen nonzero charge direction is needed.

| Neutral input | Probability of read outcome 0 |
|---|---:|
| Coherent uniform split state | 16/25 |
| Incoherent uniform neutral mixture | 88/225 |

The existing uniform S map at fixed total zero can prepare the first live
state at one owner. Transporting the two arms writes their separate charges
into retained edges; reuniting them without an intervening mixer leaves the
local pair in the second state. The read acts only on the delivered pair,
not the old edges. This is a prescribed-protocol distinction, not an assigned
probability for choosing either past geometry.

Applying the same filter before a distinct-parent Ki/F violates independent
parent charge matching on its 72 off-diagonal entries. Co-location is doing
real work; we do not transfer this read to undelivered/shared-past degrees of
freedom.

Identity on old archive factors does not mean their state is unchanged
conditioned on r. For an archive purifying the live pair, the selected archive
matrix is proportional to E_r transposed. Summing the two outcomes restores
the old archive marginal exactly. No old factor is overwritten or accessed.

## 4. Full-menu theorem: aggregate candidate effects are diagonal

Fix any finite native front X and its full input tensor product. For candidate
a, sum every internal Kraus/read outcome to obtain the effect E_a on its
consumed inputs. Extend it by identity to all other live inputs. Require

```text
sum_(enabled a) E_a = I.
```

T and S effects are already diagonal by the unary classification. Ki and F
effects are diagonal by the distinct-parent classification. Only Kc on a
co-owned pair i,j could have off-diagonal matrix entries.

Take any such putative Kc entry between (q_i,q_j) and (q'_i,q'_j) of the same
total. If the entry is off-diagonal, both charges change: holding either one
fixed while preserving their sum fixes the other. Extend it to a full-front
matrix element by giving every spectator identical bra and ket charges.

Any action not consuming BOTH i and j is identity on at least one changed
factor and contributes zero to this matrix element. By the unchanged native
menu, there is precisely one candidate consuming this co-owned pair: Kc(i,j).
Ki and F require distinct incomparable owners; the current menu has no second
co-owned pair signature. Since the right side I has zero off-diagonal entry,
the Kc entry must vanish.

This applies separately to every pair and every equal-total off-diagonal
entry, at arbitrary finite width. Extra spectators, comparable owners on
other inputs, and archive-dependent scalar coefficients do not alter the
unique-support argument. The exact fixtures use incomparable distinct owners;
disabling their cross actions in other causal arrangements cannot introduce
a second contributor.

Therefore

```text
E_a is diagonal in individual input charges, for every aggregate candidate a.
p(a|rho,X) = sum_(live charge configuration q) rho[q,q] e_a(q_inputs; X).
```

Normalization reduces to a pointwise equation over those configurations:
`sum_a e_a(q_inputs;X)=1`, with nonnegative e_a. This is a necessary local-row
description, not a solution of cross-context/refoliation or all-depth growth.

### Scope of the zero

The theorem removes coherence sensitivity from the **immediate choice of
consumed inputs and native signature**, not from its internal record outcomes.
In the example above E0 and E1 each have off-diagonal terms, which cancel in
their aggregate Kc effect I. Both outcomes describe the same native signature.
Treating them as two different geometric destinations would add a new menu
distinction and require a new test; it is not an existing consequence.

A second distinct candidate on the SAME co-owned pair could cancel those
terms. The diagnostic checks that countercontrol explicitly, but no such
candidate is installed. A live neutral multiplicity could likewise change
the unary classification; the earlier optional stamp is not silently imported.
Allowing broader-input selection than the consumed carriers, changing the
input-domain requirement, or using coherent unrecorded alternatives also
changes hypotheses. None is a demonstrated repair.

## 5. Disjoint composition, and why this does not solve growth

For fixed local branch maps on disjoint consumed versions, both orders act
on separate factors and create separately named fresh outputs. They commute
after output identification, even for entangled inputs or a common old owner.
The script checks 26,244 full-input branch-column comparisons for two disjoint
co-owned pairs, with all edge and outcome outputs retained.

This does NOT prove that coefficients supplied separately in two contexts
X and X_c agree. An actual state-sensitive growth law must satisfy those
context-dependent map comparisons, full-menu normalization and continuation
consistency simultaneously. Normalizing each prescribed event's internal
instrument is not normalization of the entire occurrence menu.

Nor does diagonality reinstate the excluded scalar spectator-odds package.
Correlated charge populations can change conditioned odds, and conditional
post-event maps can alter future populations. The earlier crossed-join no-go
still applies to any construction that DOES retain its full scalar assumptions.

The mathematical distinction now has a useful physical reading:

- Conservation restricts what a delivered system can detect or transform.
- Retained edge records can remove locally available coherence without
  erasing the complete state.
- A co-owned read may detect surviving/recreated coherence and publish a fact.
- Complete occurrence normalization can prohibit using that read directly
  to choose a unique native signature, even while its internal outcomes are
  allowed to depend on coherence.
- Any subsequent response of geometry to the record still requires an
  explicit, consistent occurrence law. None has been derived here.

## 6. Delayed sensitivity is already permitted: do not queue a redundant test

The immediate effect theorem does not imply a classical process on charge
populations. The previously supplied reuse mixer U=I-2P gives an exact
countercontrol on the same co-owned interface. It is unitary and preserves
total charge. Let D be the later diagonal read of live carrier A having charge
zero. The native Kc continuation after U leaves that live read available and
writes only the total charge on its new edge. Thus its pulled-back effect is
U* D U, which has an off-diagonal entry -14/81 between |0,0> and any other
neutral charge pair.

For two such basis vectors |i>,|j>, consider the neutral inputs

```text
|psi_plus>  = (|i>+|j>)/sqrt(2),
|psi_minus> = (|i>-|j>)/sqrt(2).
```

Their individual-charge populations are identical. After U, the same later
charge-zero read has probabilities 25/162 and 1/2 respectively. The selected
input labels/phases are diagnostic state choices, not a selected boundary
state or a claim that these coherences survived a prior record of i versus j.
If such a distinguishing record has already made the live input incoherent,
this particular phase contrast is unavailable locally.

The current signature constraints therefore do NOT force closure of diagonal
observables under continuation. This is a permitted prescribed operation plus
a read, not a constructed occurrence law. Interpreting D as part of a future
event-selection effect still requires complete-menu normalization and all
context comparisons. The mixer is supplied, not derived by the classification.

The next substantive task is **joint instrument composition**, not adding a
second Kc-like event or checking more depths of this known mixer. Write the
operator normalization and disjoint-context composition equations together
for the classified blocks, with the new diagonality theorem enforced. Identify
whether their common solutions leave any nontrivial backaction/charge-sensitive
selection coupling, and which state or law data remain free. A local witness
alone cannot answer that question. No replacement law is adopted here.

## Premortem and reproduction

The premortem required classifying the complete menu as well as isolated
branches. This prevented a passing coherence-sensitive read from being
misreported as a coherence-sensitive geometry selector. Documentation keeps
these two levels and their assumptions separate.

| Check | Status | Finding |
|---|---|---|
| 1. Analytic first | CLEAN | Character blocks and unique changed-input support give general proofs |
| 2. Observable | CLEAN | Candidate occurrence, internal outcomes, and post-event state are distinct |
| 3. Assumptions | CLEAN for classification; FLAG for law adoption | Fixed charge-only interface and exclusive full-domain instrument are explicit; no selector is chosen |
| 4. Artifact | CLEAN | Exact fractions and matrix-unit witnesses; no fits or sampled histories |
| 5. Scale | CLEAN | Arbitrary-finite-width proof with finite controls, not a continuum claim |
| 6. Alternative | CLEAN | Multiplicity and menu normalization explain the results without new physics |
| 7. Falsifier | CLEAN | A permitted second contributor to a Kc off-diagonal entry under the same contract, or a wrong gauge block, would reject the corresponding theorem |

Run `python working/support_selection_backaction_classification.py`.
[Script](support_selection_backaction_classification.py),
[exact certificate](support_selection_backaction_classification.json).
The code reconstructs the charge algebra and structural action supports;
it does not rerun every native map or assert an all-causet instrument exists.
It checks 7,776 unique off-diagonal witnesses across representative ownership
patterns. The analytic proof, not this finite count, establishes generality.
