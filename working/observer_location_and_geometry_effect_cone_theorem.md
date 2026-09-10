# Observer location and geometry-effect cone theorem

## Status

`D53 derived_contract`, with an exact local cone classification and an
all-depth analytic non-scalar existence construction, corroborated through
five events.

The construction uses two transitive-percolation laws only as independently
valid comparison witnesses. It does not adopt CSG or select either witness as
fundamental dynamics.

Assembly-audit clarification: the all-depth witness is controlled by a
formally available central sector, and its spectator identities are checked
sector by sector. It does not locate that control in every emitted event's
precursor or prove the corresponding sector-forgotten Bell identity. See
`geometry_effect_assembly_audit.md` for exact controls. The local effect cone
and sector-controlled normalization/refoliation results remain valid.

## 1. Where observers are

There is no external observer in the model's ontology. The external analyst
who computes probabilities is not a physical subsystem of the causet.

An internal observer is an operational triple:

1. a carrier supported in a causal region;
2. a durable orthogonal record produced by a physical instrument;
3. the algebra of reads implementable in the record's causal future.

It need not be a single event or a permanently distinguished worldline. A
completed region can act as the source of a record, and one or more later
causally connected regions can be readers. Repeatable copying is available
for classical durable records; arbitrary unknown quantum states are not
broadcast.

The current observer architecture therefore has four layers:

| layer | present status |
|---|---|
| causal subsystem / completed region | derived from the causet support |
| durable incidence, holonomy, seam, and schedule registers | constructed on certified supports |
| CP instruments and future read algebras | derived once the instrument is specified |
| rule triggering publication | conditional new law data |

This last distinction is essential. The programme knows what a faithful
holonomy record is, its minimum capacity, its unique sharp dephasing channel,
and how disjoint readers copy it. It has not derived the physical rule saying
that every newly available holonomy must be published.

## 2. Public and coherent observer algebras

On the completed diamond, the relevant record is

`H in F3^2`.

After publication, the ordinary internal observer algebra is the diagonal
algebra of functions of `H`. Under `GL(2,3)` covariance, its invariant part is

`span{P_0,P_nz}`,

where `P_0` asks whether `H=0` and `P_nz=I-P_0` asks whether `H!=0`.

Before publication, the global archive may retain operators off diagonal in
`H`. Such coherence is not accessible to an observer restricted to the
classical record algebra. Accessing it requires a coherent comparison or
full-record quantum-eraser instrument. This is an operational restriction,
not a claim that the global state has collapsed ontologically.

## 3. Exact all-child effect cone

The completed diamond has six legal maximal appends. Its automorphism
exchanging the two middle events groups these into five geometry orbits with
sizes

`1,1,1,1,2`.

Let orbit `i` carry the effect

`E_i=a_i P_0+b_i P_nz`.

Parent-automorphism covariance makes the effect equal on children in the same
orbit. Positivity and completeness are exactly

`a_i,b_i>=0`,

`sum_i |O_i| a_i=1`,

`sum_i |O_i| b_i=1`.

Thus the complete observer-readable `GL(2,3)`-invariant diagonal effect set at
this parent is the product of two weighted four-simplices. It has:

- affine dimension eight;
- 25 extreme points;
- five fibre-blind extreme points;
- 20 non-scalar extreme points.

The scalar/fibre-blind face is therefore a proper lower-dimensional subset.
The current observer algebra permits backreaction abundantly; it does not
force it away.

## 4. Global non-scalar existence theorem

Let `K_0(D|C)` and `K_nz(D|C)` be any two positive normalized growth laws that
each satisfy the desired projectivity, DGC/refoliation, and spectator-ratio
contracts. Then

`E_(C,D)=K_0(D|C)P_0+K_nz(D|C)P_nz`

is a positive complete geometry instrument on the public record algebra.

Because `P_0` and `P_nz` are orthogonal central projections in that algebra,
every normalization, path-equality, and spectator identity holds sector by
sector. The family is non-scalar whenever `K_0!=K_nz`.

This proves that global consistency does not force the local cone onto its
scalar face.

For an explicit witness, take transitive-percolation comparison laws with
parameters `1/3` and `2/3`. The exact audit finds:

- zero normalization failures;
- zero failures on 268 independent-birth squares;
- zero failures on 3,645 spectator-ratio cases;
- diamond sector geometry TV `11/27`;
- five-event unlabelled geometry TV `13133/19683`.

The order-one signal confirms that this is not a numerically invisible
freedom.

## 5. Nonselection theorem

The same construction proves nonselection. Every admissible pair
`(K_0,K_nz)` gives another solution; swapping the two laws gives another; and
convex combinations yield continuous families. The observer algebra,
positivity, completeness, DGC, and tested locality do not choose a pair.

The observer therefore has three possible relationships to backreaction:

1. it can read a record on which an independently specified law conditions;
2. the branch instrument itself can publish the record while coupling it to
   geometry, if such a trigger is added;
3. it can condition predictions on an already recorded outcome.

None makes the observer's knowledge the cause of the law. The coefficients
remain physical dynamics or state data.

## 6. Symmetry fork

Vertex gauge invariance and `GL(2,3)` covariance preserve the distinction
between zero and nonzero holonomy. Full physical translation

`H -> H+g`

acts transitively on `F3^2`; a diagonal effect invariant under every such
translation must be scalar. Hence:

- with only the established gauge/GL symmetries, non-scalar backreaction is
  allowed but unselected;
- adding holonomy translation as a physical symmetry forbids this
  backreaction.

The latter is a possible axiom, not a consequence of the current incidence
construction.

## 7. Consequence and scope

The hoped-for scalar-only no-go is false for the formally central-controlled
family. Its normalized non-scalar existence is established. Selection remains
open, but for the physically located internal-observer programme, causal
implementation and current-parent assembly are also still to be established.

What has been classified completely is the one-step diagonal cone at the
diamond. The analytic controlled-pair construction proves all-depth existence
but does not classify every all-causet effect family. Coherent off-diagonal
geometry effects, overlapping publication contexts, and a selected all-causet
amplitude functor remain open.

The next conceptual decision is therefore sharp: either identify a physical
principle selecting a pair or extremal face, accept the effect family as part
of the law, or impose the stronger translation symmetry and accept
fibre-blind geometry dynamics.

## Reproducibility

Run:

`python working/support_observer_geometry_effect_cone_gate.py`

Machine-readable output:
`support_observer_geometry_effect_cone_gate.json`.

Human-readable certificate:
`support_observer_geometry_effect_cone_gate_result.md`.
