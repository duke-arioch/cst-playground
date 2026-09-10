# Vertex intertwiners: transported charge, joins and retained capacity

## Result and status

There is a nontrivial gauge-conserving interface when a carrier is **delivered
from a parent**, rather than merely assigned a charge at the newborn. The
new edge can carry the parent's character forward and the live output carries
the matching character at its successor. This changes the singlet-carrier
benchmark and its independent Haar preparation explicitly.

The classification also distinguishes a two-parent join from a one-parent
operation. Two new edges can retain two separate incoming charge labels;
one new edge cannot retain the same decomposition of a fixed total charge.
That difference sets a precise lower bound on the remaining output capacity.

**17/17 finite checks pass.** The main argument is character matching and
multiplicity counting, not an emergent-physics simulation. Simple isometries
are exhibited as representatives of allowed signatures. No carrier species,
state, interaction phases, selection law or charged growth model is adopted.

This implements the signature-table task in the
[operational system specification](operational_system_specification.md).
The [previous newborn audit](newborn_native_interface_audit.md) remains valid
for neutral carriers and independent Haar fresh edges.

## 1. Convention, access and what changes

Keep G = F3^2. Charges here are labels in its character group, written in
coordinates using the chosen pairing with G. Matter of character r at vertex
v transforms by exp(2 pi i r.phi_v/3). An edge Fourier state of character k on
u -> x transforms by exp(2 pi i k.(phi_u-phi_x)/3). Thus a local append with
input character r at u and output character t at x must obey

```text
parent u:       k = r
newborn x:      t-k = 0.
```

These character charges are **not** the native unsigned incidence view
q=B_plus a. Symmetry compatibility, native incidence-image support and live
resource accounting remain separate contracts.

Inputs are owned live systems delivered along the specified arms. The maps
act on those inputs and freshly created edge/output factors only. Older
archive factors and earlier records are identities. No operation reads an
undelivered old edge or has access to a shared past just because it is in that
past's causal future. Delivery and fresh-factor preparation are stipulated
capabilities; covariance alone does not derive their microscopic execution.

The input and output representations are different: a system whose character
was at u is replaced by a system at x, accompanied by an edge intertwiner.
This is not a unitary on a fixed star with a carrier that was already located
at x. On that latter interface, independent parent gauges still fix the edge
characters: charging only the newborn does not evade the earlier restriction.
The gate checks all nine possible newborn input characters explicitly.

## 2. General signature criterion

Suppose the actual Hasse parents of a newborn x are distinct vertices
u_1,...,u_m. All inputs at parent u_i, including any multiple co-located
carriers, have total-character multiplicities M_i(r_i). The outgoing live
system at x has character multiplicities N(t). Each new edge has one copy of
each character, as l2(G) does. No extra reference, environment or old edge is
available to carry a mismatch.

Independent parent gauges and the newborn gauge force

```text
k_i = r_i for every new edge u_i -> x
t = sum_i r_i.
```

For each fixed tuple (r_1,...,r_m), the input multiplicity is
product_i M_i(r_i), while the permitted output multiplicity is N(sum_i r_i).
Therefore a closed isometry exists exactly when

```text
N(sum_i r_i) >= product_i M_i(r_i)
```

for every tuple in the input support. Necessity is the dimension bound within
each character sector. Sufficiency follows by choosing an isometric embedding
for each sector; distinct tuples are orthogonal in their new edge characters.
Equivalently the minimal output multiplicity at total t is the **maximum**
of those products over tuples summing to t, not their sum. New edge history
already distinguishes tuples associated with different parent charges.

Co-located inputs must first be decomposed into their total-character
multiplicities at that one parent. Treating them as independently gauged
parents would overcount the provenance available in new edges. Inputs at
nonmaximal ancestor tips are outside this simple parent-only signature and
need an explicit delivery path; they are not silently covered by this formula.

This classifies blocks, not a preferred map inside each block. Even when the
minimal blocks are one dimensional there are allowed scalar phases. Some
phase freedoms may be basis conventions; their physical classification would
require composition and fixed comparison conventions. Nothing here derives
couplings or a unique law from counting blocks.

## 3. Concrete signature table

In the full-charge examples, a regular carrier has dimension nine, with one
copy of every character. This is **not** the old dimension-three qutrit port.
Two such incoming carriers have dimension 81, not nine.

| Signature | New edges | Minimum live output for the stated full input | Result |
|---|---:|---:|---|
| Neutral parent input, only newborn charge added | 1 or 2 | Neutral sector only if the input is neutral | No nonzero incoming edge character can be seeded |
| One regular carrier at u -> successor x | 1 | 9 | Allowed transport |
| Two regular carriers at distinct parents u,v -> one carrier at x | 2 | 9 | Allowed two-to-one fusion; separate charges retained in edge history |
| Two regular carriers co-located at u -> one minimal carrier at x | 1 | 9 is insufficient | Nine input states per total, only one output state per total |
| Same co-located pair -> retained live pair at x | 1 | 81 | Allowed; ninefold multiplicity per total retained |

The bounds assume no additional provenance output or environment. Keeping a
nine-dimensional neutral provenance factor alongside a regular output also
supplies dimension 81 and can realize the same multiplicity requirement.
Its representation, location and retained information would have to be
specified; simply forgetting it does not give the rejected isometry.

The old consuming-port fixture is used only to verify that a two-edge closure
and a subsequent one-edge birth are real geometrical cases. It is not assigned
these new carrier representations. Two-to-one fusion changes the number of
live systems; retaining two outputs is a different operation. Neither is
silently substituted into the old fixed-four-qutrit process.

## 4. Witness maps and what they preserve

With allowed scalar phases chosen equal to one, one-input transport is

```text
T |r>_u = |r>_(new edge, Fourier) |r>_x.
```

It is an isometry: different inputs remain orthogonal. For a superposition,
the outputs are entangled, not two independent clones of the input. The edge
is not independently Haar unless r=0. Tracing one output is not equivalent
to retaining the complete state.

At a genuine two-parent join the minimal representative is

```text
J |r,s>_(u,v) = |r>_(ux, Fourier) |s>_(vx, Fourier) |r+s>_x.
```

Every independent boundary gauge matches. The numerical test verifies all
729 gauge assignments on all 81 input basis columns, and checks J*J=I.
Parent exchange interchanges the input and edge factors. The representative
also respects all 48 invertible linear transformations of the character
coordinates: they preserve addition. This is a conditional covariance test,
not an assertion that every such automorphism is a required physical symmetry.

At a one-parent operation retaining both outputs, the representative is

```text
K |r,s>_u = |r+s>_(ux, Fourier) |r,s>_x.
```

It is again isometric and matches both endpoint characters. In contrast the
sum-only proposal |r,s> -> |r+s>_edge |r+s>_x maps nine orthogonal inputs of
each total to the same vector; its Gram matrix differs from identity by
entries of magnitude one. Renormalizing these columns cannot repair the
orthogonality loss. A channel with an explicit discarded system would be a
different operation, not a closed isometry.

### Complete information need not remain in the live output

For the join, entangle a reference with the nine fixed-total input states
|r,-r>. The outgoing live carrier is exactly |0>, while reference information
is retained in the two new edge factors. The gate verifies unit norm, the
maximally mixed reference marginal and exact recovery by J* on the image.
The reference is a mathematical diagnostic; a globally gauge-invariant
preparation would need its compensating boundary systems to be specified.

This is a resource-location result, not arbitrary live-memory preservation.
It explains why a join can compress the live interface without erasing global
quantum information. It does not guarantee that a later observer can access
that archived information. Physical reads still require delivery and a
declared accessible algebra.

## 5. How small can the carrier support be?

For multiplicity-free character supports A at u and B at v, the minimal
outgoing support at a distinct-parent join is A+B. Some exact examples are:

| Incoming supports | Input dimensions | Minimum output dimension | Price |
|---|---:|---:|---|
| {0}, {0} | 1,1 | 1 | No variable charge |
| {0,g}, {0,-g}, g nonzero | 2,2 | 3 | A selected charge direction |
| A=B=a one-dimensional character line | 3,3 | 3 | A selected line in F3^2 |
| A=B=all characters | 9,9 | 9 | Full regular support supplied |

Thus three is not a universal event or carrier count, and nine is not the
smallest dimension for every nontrivial example. A fixed one-dimensional
nonzero-character carrier can carry a fixed charge, but not variable charge
information; the table requires zero and an alternative where indicated.

If one additionally requires a carrier's character support to contain zero,
contain a nonzero character, and be closed under all GL(2,3) transformations,
all nine characters are necessary. The gate verifies that the eight nonzero
characters are one orbit. This is a conditional support bound, not a derived
nine-dimensional matter species. It does not classify all quantum channels,
projective representations or nonabelian replacements.

## 6. Native history, records, enabling and occurrence

The maps prepare new edge factors coherently from incoming charges. They do
not mutate old edge factors or earlier records. Every resulting edge state
still admits the same derived incidence view q=B_plus a; no vertex-charge-sum
law is inferred. The **chosen independent Haar state section** is what changes,
not the edge basis or the definition of incidence-image support.

No measurement or named publication pointer is required for T, J or K. A
nonselective channel obtained by ignoring an output has a different accessible
state and must keep that output in the global accounting. No erasure,
postselection, terminal contraction or neutral reservoir is hidden here.

The signatures specify what can happen to given delivered resources. They do
not decide which signature occurs, whether a join is selected over transport,
when the source supplies charged states, or how competing consumers are
weighted. Full disjoint-event interchange, continuation through a complete
protocol and optional read behavior remain next-step obligations. The current
tests are not a CSG Bell certificate or a quantum growth law.

## 7. Premortem and next bounded step

| Check | Status | Finding |
|---|---|---|
| 1. Analytic first | CLEAN | Character matching and sector dimensions give the criterion before numerical witnesses |
| 2. Observable | CLEAN | Isometry, boundary characters and retained reference information are specified; no gauge-variant charge read is declared public |
| 3. Assumptions | CLEAN for alternative audit | Charged representations, delivered ownership and changed fresh preparation are explicit, not adopted |
| 4. Algorithm artifact | CLEAN | Exhaustive finite sectors and gauge assignments, not trajectory fits |
| 5. Scale | CLEAN | Exact nine-to-one multiplicity failure and exact finite isometry successes |
| 6. Simplest explanation | CLEAN | Character conservation and placement of decomposition information explain the result |
| 7. Falsifier | CLEAN | A sector-dimension deficit, wrong gauge phase or non-isometric witness would reject the stated signature |

The premortem keeps newborn-only charge separate from transported charge,
and forces the one-parent control. The documentation skill follows the
operational specification's separation of input type, access, output,
retained resources and still-unspecified occurrence law.

The next worthwhile test is one **complete short protocol**: supply a neutral
correlated pair at a common source, transport its two components along
separate arms, join them, and test a later optional character read. Check both
orders of independent arm transport and retain every output and reference.
Compare the minimal one-output join against a join that retains both charged
live outputs. The minimal join leaves only a neutral live carrier on this
input and cannot deliver the archived relative character to a later detector.
The retained-pair variant must actually transport its outputs to the read
event; the detector is not granted access to old join edges. This tests the
operational cost of the two output signatures rather than calling their equal
global information content equal later accessibility.
The initial neutral-pair state and prescribed support must remain supplied;
a nontrivial result would not mean charge fluctuations or geometry were
generated from nothing. In particular, compare a coherent neutral-pair state,
a diagonal mixture and the trivial pair, rather than selecting only the
input that produces activity.

That protocol would test whether these signatures genuinely connect, not
merely whether an isolated matrix is legal. It is proposed here, not executed
or installed in this round. No new prediction ID or programme mechanism added.

## Reproduction

Run `python working/support_vertex_intertwiner_signature_gate.py`.
[Script](support_vertex_intertwiner_signature_gate.py) and
[certificate](support_vertex_intertwiner_signature_gate.json).

The previous interface certificate, actual fixture code and operational
specification are hashed. The sector enumeration and witness maps are
constructed independently in this gate; no full upstream suite is rerun.
Isometry and phase-matching residuals are zero for the chosen sparse maps.
The largest displayed floating error is 2.23e-16 in the live marginal test.

Follow-up: [charged delivery protocol](charged_delivery_protocol.md) composes
the prescribed neutral source, two arm transports, both output signatures and
a genuinely later optional read. It distinguishes globally retained quantum
information from the label actually delivered to that reader.
