# Sequential relative-holonomy acquisition

## Scope and declared comparison

This follows the [first native reader](joint_cycle_common_future_read_protocol.md).
The first reader `r` publishes the old cycle `h` into a durable record `R`.
A second reader `s` is appended above the whole existing causet and publishes
the remaining holonomy extension data. State preparation, pointer ancillas,
reader placement and both publication decisions remain conditional inputs.

The comparison is with delaying both reads to `s` and publishing the complete
two-cycle class there. We compare the **final source-and-record maps**, after
an explicit record-space identification and with no intervening operation.
We do not identify their causal record locations or intervention semantics:
the sequential route makes `h` available at `r`, the delayed route does not.

## Geometry and memory budget

Use the previous edge chart

```text
E_r = (ax,bx,ay,by,xr,yr),
h = a_ax-a_bx-a_ay+a_by,
k = a_ax-a_ay+a_xr-a_yr.
```

The second reader's precursor contains `a,b,x,y,r`. Since `r` is the unique
maximum, the only new Hasse edge is `rs`. The edge count changes from six to
seven and the vertex count from five to six; the cycle rank stays two.
Both existing cycles and the first record are in `s`'s causal past.

The new edge adds one `l2(G)` factor, prepared in `|+>`, but **no new
holonomy direction**. After the second read, both existing cycle questions
are public. New archive memory must not be mistaken for automatic renewal
of the supply of unread cycle questions.

The second pointer needs nine values relative to the retained `h`. The pair
`(R,S)` has 81 values in total. Keeping `R` and also allocating an 81-valued
full-class pointer would give 729 ambient combinations, of which only 81
are compatible. That is redundant encoding, not 729 independent facts.

## Intrinsic object and coordinate implementation

The current class `c in H^1(G_r;F3^2)` restricts to the earlier `h`.
The second output is an element of the nine-element fiber `res^(-1)(h)`.
There is no canonical zero for that fiber. In a chosen chart, write `c=(h,k)`.
Alternative charts include

```text
k' = alpha k + beta h + gamma,
alpha in {1,2}, beta in F3, gamma in F3^2.
```

At the output, the coordinate change is the reversible controlled relabeling

```text
|h>_R |k>_S -> |h>_R |alpha k + beta h + gamma>_S.
```

It leaves the first record unchanged. It is available at `s`, which can read
that record. The full intrinsic record is the compatible pair `(h,c)`, not
two independently named cycle coordinates.

In a coordinate implementation the second measurement is the ordinary
projective read of `k`, with identity on `R`. It is complete even on a larger
input space containing inconsistent records. Interpreting its output as the
restriction fiber over `R`, and comparing it with full current-class
publication, requires `R=h(source)`. The actual first instrument and the
intervening append preserve that consistency. We do not enforce it by
projecting away inconsistent inputs and renormalizing.

## Branch-map equality before computation

Let `V_r` append the two edges at `r`, `V_s` append `rs`, `P_h` read the old
cycle, and `Q_(h,k)` read the full two-cycle class. Write `P_k` for the chosen
second-coordinate projector. On the six-edge archive,

```text
Q_(h,k) = P_k P_h = P_h P_k.
```

The new edge `rs` appears in neither read, so the sequential branch map from
the four-edge input is

```text
J_seq(h,k) = (P_k tensor I_rs) V_s (P_h tensor I_xr,yr) V_r
           = V_s Q_(h,k) V_r
           = J_joint(h,k).
```

All 81 branches are retained. Summing `J^* J` gives identity. Summing only
over `k` recovers the first `h` probability for every input density matrix,
including one entangled with a reference.

The retained dilation has the same coefficients into `|h>_R|k>_S` as the
joint dilation into `|(h,k)>_T`. Their identification is an isometry of final
record spaces. Consequently equality holds for arbitrary source phases and
the complete final density matrix, not just the displayed Haar probabilities.
Both unread source channels dephase precisely the full `(h,k)` class.

This is not a way to write a joint record backwards into event `r`.
It is an endpoint comparison. An intervening operation that changes `h`,
or one controlled by the early `R`, is outside the no-intervention equality.

## Expected backaction and controls

For the original product Haar input, the 81 final branches each have mass
`1/81`. The first record still has mass `1/9` per value. The six-edge unread
source purity changes from `1/9` after the first read to `1/81` after the
second. The `xr,yr` subsystem changes from pure to purity `1/9`; its
nontrivial relative-shift coherence is removed. The fresh `rs` factor stays
pure, with its shift expectation one. Globally the fully retained dilation
remains pure.

Two controls prevent overinterpretation:

1. Dropping the first record and pretending that `k` and `k-h` are the same
   named standalone output fails. Their individual Haar histograms are both
   uniform, but their source/pointer correlations differ.
2. A test-only translation of `bx` between reads changes the current `h`
   while leaving the historical `R` fixed. It makes final historical-record
   correlations distinguish sequential from delayed publication. This is
   not an added dynamics rule; it checks the limit of the endpoint equality.

## Premortem before execution

| Check | Status | Reason |
|---|---|---|
| Analytic test first | CLEAN | Commuting projector refinement gives the branch-map identity before enumeration |
| Observable | CLEAN | Use the full restriction class and source/record channels, not just uniform marginals |
| Added assumptions | CLEAN | Both triggers, fresh edge state and pointer ancillas remain prescribed |
| Ordering artifact | CLEAN | Compare the same causal endpoint and transform fiber charts with retained records |
| Scale | CLEAN | Exact finite counts and purities, without a continuum or rate interpretation |
| Simplest explanation | CLEAN | Ordinary compatible measurement refinement explains the equality |
| Falsifier | CLEAN | Failure of branch equality, normalization, retained-record covariance, causal support or untouched fresh-edge memory rejects this protocol |

All seven checks are clean for this scoped comparison. No new prediction ID,
law selection, or arbitrary-growth claim is intended.

## Executed results

Run `python working/support_sequential_relative_holonomy_read_gate.py`.
The [certificate](support_sequential_relative_holonomy_read_gate.json) passes
**17/17 checks**.

The gate compares the sequential and joint branch labels on all 531,441
native six-edge assignments. Exact column weights account for the additional
nine-valued `rs` edge without constructing a dense seven-edge density matrix.
It also constructs complete complex-valued dilations in one field coordinate
for Haar and nonuniform phase-bearing inputs. The two-field Haar diagnostics
follow by the explicit coordinate product; the all-input native statement is
the branch-map identity, not an extrapolation from a product-state sample.

For a non-Haar native input, the largest discrepancy between summed final
branch probabilities and the first-record probabilities is `3.567e-15`.
The explicit complex endpoint dilations agree exactly. Both arm birth orders
reach the same second-reader causet. The 54 affine fiber charts, each checked
on all 81 class values, have zero failures and preserve the first record.

For the selected Haar input:

| Quantity | After first read | After second read |
|---|---:|---:|
| Public compatible class values | 9 | 81 |
| Six-edge unread archive purity | `1/9` | `1/81` |
| Purity of the first reader's `xr,yr` factors | 1 | `1/9` |
| Nontrivial `xr` shift expectation | 1 | 0 |

The second reader's `rs` edge remains pure, with shift expectation one for
every nonzero group shift. Both existing cycle classes are now public, but
the new tree-edge factor has introduced no further holonomy question.

If the first record is omitted from the comparison and `k` is identified
with the standalone label `k-h`, the Haar source/pointer joint distributions
differ by total variation `8/9`, despite equal uniform pointer marginals.
This is why retained context matters. It is a comparison on the same source
chart without the compensating controlled record relabeling, not a failure
of the intrinsic fiber construction.

The test-only intermediate translation gives total variation one between
the historical-record/current-source correlations of the sequential and
delayed protocols. The ordinary second measurement remains normalized, but
the old record is no longer a record of the current restriction. The
endpoint-equality hypothesis has been intentionally violated, not repaired
by erasure or postselection.

## Programme consequence and stopping point

The native construction now supports **accumulating compatible relational
facts without replacing earlier records**. The extra outcome is indexed by
the retained context, and its publication has the same complete endpoint
backaction as reading the full class jointly. Availability in the causal
history is nevertheless different. This separates endpoint consistency from
the timing of observation.

No new quantum identity is claimed: these are commuting-projector refinement
maps, implemented with actual causal appends and an explicit memory budget.
That closes this two-reader assembly task, not geometry dynamics. The
triggers, prepared state, and chosen appends remain inputs, and nothing here
forces branching or further cycle production.

Repeating another fixed compatible read would add little. A subsequent
decisive question should concern a genuine alternative geometry controlled
by these native records, with its locality and eligibility assumptions
stated explicitly. That is a proposed change of task, not a geometry-response
kernel implemented here. No C64 payload, scalar-capacity weighting, CSG
selection axiom, or new prediction count has been introduced.

The next finite composition is now tested in
[native_record_geometry_cycle_protocol.md](native_record_geometry_cycle_protocol.md):
the located first record controls a chain/fork choice, the second record is
retained, and reconvergence supplies one unread cycle only in the fork.
Its 24 checks pass. The protocol menu and response remain conditional;
the geometry statistics have a classical-feedback explanation.
