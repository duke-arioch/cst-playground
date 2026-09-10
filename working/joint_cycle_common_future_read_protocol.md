# Common-future publication of a jointly born cycle

## Scope

This is an experimental conditional composition on the **native edge
archive**, following the [resource audit](fresh_question_resource_audit.md).
It combines D45's new-edge preparation and C51's sharp holonomy read, with
the reader and all output registers explicitly located. It does not import
C64's fifteen-state payload, choose a growth law, or derive a publication
trigger. The prescribed reader append and the decision to publish are inputs.

## Geometry and separate resources

Two incomparable events `x,y` lie above disconnected roots `a,b`. Their
four-edge union has one graph cycle, outside either newborn's causal past.
Append `r` above all four events. The new Hasse edges are `xr,yr`; the old
edges remain. The cycle rank rises from one to two.

Fix the presentation

```text
old edges: ax,bx,ay,by;       new edges: xr,yr;
h = a_ax - a_bx - a_ay + a_by;
k = a_ax - a_ay + a_xr - a_yr.
```

Both reads have zero oriented boundary and are gauge invariant. They span
the two-dimensional scalar cycle space. `h` is the old question. `k` is one
chart for the additional cycle; using root `b` instead gives `k-h`, so it is
not declared a canonical new register. The old subspace and its restriction
are invariant even though this complementary coordinate is not.

For `G=F3^2`, the resource budget is

| Resource | Hilbert dimension | Status |
|---|---:|---|
| Old four-edge archive | `9^4=6561` | Retained input |
| Reader's two new edge factors | `9^2=81` | D45 preparation in `|+,+>` |
| Publication pointer at `r` | `9` | Separately supplied blank ancilla |

The pointer is not counted as a third independent holonomy, and is not
silently manufactured by copying unknown quantum memory. It records the old
holonomy's orthogonal value labels. The current incidence view remains
`q=B_+a`; new labels update the old endpoint rows `x,y` and the new row `r`.
No naive total-charge or frozen-old-register condition is imposed.

## Complete append/read instrument

Let `P_h` be the old-archive projector onto holonomy `h`, and let

```text
V: H_old -> H_old tensor H_new,
V psi = psi tensor |+,+>.
```

The record-resolved maps are

```text
J_h = (P_h tensor I_new) V = V P_h.
```

Every old edge column has exactly one record value. Each column of `V` has
81 distinct new-edge basis outputs with amplitude `1/9`; it has norm one,
and different old columns have disjoint output support. Hence

```text
sum_h J_h^* J_h = sum_h P_h = I_old.
```

With the pointer retained, `W psi=sum_h J_h psi tensor |h>_R` is an isometry.
This proves complete positivity and normalization for arbitrary parent
states, also with an entangled reference, not only for the Haar witness.
No branch is discarded or renormalized. Incidence remains a derived view,
not another independent factor in this map.

The equality `J_h=V P_h` is an **algebraic factorization on the completed
parent**. It does not license an earlier physical read at `x` or `y`.
The actual instrument occurs at `r`, whose precursor contains the whole
support of `h`. An event that cannot access the other arm cannot implement
this read.

## What is preserved and what is disturbed

For any old density matrix `rho`, forgetting only the pointer gives

```text
Tr_R(W rho W^*) = Delta_h(rho) tensor |+,+><+,+|.
```

Thus the old archive undergoes exactly the intended holonomy dephasing.
The reader's new edge factors remain in their prepared pure state and are
uncorrelated with the old archive and pointer, even after conditioning on a
nonzero-probability outcome. This is a property of this selected product
preparation and old-support-only instrument, not every cosmological state.

For the coherent Haar old input, all nine records have probability `1/9`;
the old unread purity is `1/9`, while the new-edge purity is one. The total
retained state is pure. Tracing the new edges and pointer therefore recovers
`Delta_h(rho)`, not the unmeasured `rho`: record-induced dephasing is not
misdiagnosed as an append inconsistency.

An independent diagnostic is the unitary that adds a nonzero `g in G` to the
new edge `xr`. It preserves `h`, shifts `k`, and commutes with vertex-gauge
translations. Its expectation on the newly prepared edge state is one and
remains one after the old-cycle read. This certifies retained coherence in
a direction changing the extra holonomy, not merely a uniform probability
histogram.

## Control: publishing everything is a different instrument

If a second pointer also records `k`, the joint pointer has 81 values. The
new edge subsystem is then dephased into nine relative-label sectors, has
purity `1/9`, and has zero expectation of the nontrivial `xr` shift. Its
holonomy histogram can still be uniform. This is a legitimate but different
publication rule; it must not be substituted for the nine-outcome old read.

The contrast tests the distinction between a new cycle becoming available
and a new cycle becoming public. The same reader append can publish an old
fact while leaving its newly added cycle direction coherent.

## Covariance and limits

Both `x/y` birth orders give the same named final edge archive, after the
canonical permutation of edge factors, and the same old-holonomy branch map.
Exchanging roots or arms transforms the cycle chart and pointer labels
together. Internal `GL(2,3)` changes likewise act on source and pointer.
There is no nominated C64 anchor or preferred root hidden in the read.

The map extends as identity on an external spectator/reference. This is
not a proof for every overlapping proposed read, every possible scheduler,
or an all-causet stochastic process. The prescribed geometry has no competing
outcomes here, so the read's completeness gives no nontrivial geometry bias.

## Premortem before execution

| Check | Status | Reason |
|---|---|---|
| Analytic test first | CLEAN | Projector completeness and the old/new tensor identity are proved before enumeration |
| Observable | CLEAN | Both cycle rows have zero gauge boundary; a shift tests coherence beyond probabilities |
| Additional assumptions | CLEAN | Product Haar preparation, blank pointer, chosen reader and publication trigger are explicit inputs |
| Ordering artifact | CLEAN | Compare both arm birth orders and transform the source/pointer charts together |
| Size of effect | CLEAN | Exact finite norms, probabilities and purities; no scaling or gravity claim |
| Simplest explanation | CLEAN | Ordinary selective publication on disjoint archive factors explains the result |
| Falsifier | CLEAN | Failed support, normalization, map covariance, or changed new-edge state under the specified old read rejects the composition |

All seven checks are clean for this limited interpretation.

## Executed results and reproduction

Run `python working/support_joint_cycle_common_future_read_gate.py`.
The [machine certificate](support_joint_cycle_common_future_read_gate.json)
passes **18/18 checks**. It enumerates all 6,561 native old-edge assignments
and all 531,441 child assignments using sparse/diagonal maps, not a dense
child density matrix. The isometry's column supports and exact norm are
checked without restricting the input state. An additional non-Haar complex
input tests all nine conditioned outputs.

The largest conditioned new-edge density-matrix residual is `6.939e-18`.
Both arm birth orders agree on the named archive and pointer. The four
root/arm graph symmetries are checked on all 729 scalar child assignments;
all 48 internal `GL(2,3)` maps are checked on the native old assignments.
Gauge invariance is checked from the exact cycle boundary and all 243 scalar
vertex potentials; linearity applies the result to all cochains and both
coordinates of `G`. These are finite scoped checks, not an all-causet census.

| Chosen read at the same reader append | Pointer outcomes | New-edge purity | Nonzero new-edge shift expectation |
|---|---:|---:|---:|
| Old cycle only | 9 | 1 | 1 |
| Both old and extra cycles | 81 | `1/9` | 0 |

All eight nonzero group shifts give the same contrast. For the selected Haar
input the old unread purity is `1/9`, with trace distance `8/9` from its
unmeasured state. These changes are the expected publication backaction,
not a new growth force. Every new-edge assignment has a distinct supported
incidence increment; neither read changes the underlying assignment support
by imposing an extra charge sector.

## What this adds to the programme

The earlier resource audit located a jointly created question that neither
creator could read. This construction now gives it a legally placed reader
and complete append/read maps on the **same** edge carrier. It exhibits one
event with several compatible roles: creating edge resources, making an old
fact available, and leaving another cycle direction coherent. The fifteen-
state support payload and a duplicated unknown memory were unnecessary.

This is a real but limited assembly result. The geometry, state preparation,
ancilla and publication decision remain prescribed. No feedback into geometry,
selection of a trigger, general scheduler, or quantum-gravity claim follows.
The elementary mechanism is the old-support projector commuting with a new
product preparation; it is not presented as a new quantum identity.

The next bounded composition test would place a further reader in the causal
future, retain the first record, and publish the remaining extension data.
It should use the intrinsic holonomy restriction fiber, with charts changing
source and pointer together, rather than promote `k` to a canonical owned
register. Compare sequential acquisition with a joint read while tracking
the further reader's own new edges separately. This is a proposal, not a
second read already performed by the present gate.

Follow-up: [sequential relative acquisition](sequential_relative_holonomy_read_protocol.md)
now performs that second-read test. Its final source/record map agrees with
joint acquisition after record-space identification, but it does not equate
causal availability times. The first record remains intact, and an explicit
intermediate-intervention control breaks the endpoint equality as expected.

No prediction identifier or derived-claim count is added. The input D45 and
C51 certificate statuses and hashes are recorded; their full simulations
were not rerun as part of this gate.
