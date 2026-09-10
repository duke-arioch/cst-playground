# All-causet edge-Haar state and view-aware process theorem

## Status

This theorem constructs one coherent state section on the core immutable
decoration archive of every finite causet.  It then proves exactly why the
same section is not projective under bare partial trace after recomputed
incidence or holonomy views are published, and supplies the composable
restriction channel that repairs the mismatch.

It is an existence and architecture theorem.  It does not derive the choice
of coherent Haar state from CST, and it does not yet construct the stochastic
payload and measurement-record sectors of the full cosmological state.

## Setup

Let `C` be a finite causet, let `E(C)` be its Hasse edges, and take

```text
G = F3^2,
H_C = tensor_(e in E(C)) l2(G).
```

On one edge define the trivial coherent-character vector

```text
|+> = |G|^(-1/2) sum_(a in G) |a>,
```

and, once this ray has been chosen, define

```text
Omega_C^edge = tensor_(e in E(C)) |+><+|_e.
```

Natural labels are used only to present append histories.  All statements
below are invariant under causet isomorphisms.

## Theorem 1: the edge state is all-causet projective

If `i:C->D` is a causal-set growth step adding a new maximal event, then

```text
E(D) = E(C) disjoint-union E_new(i).
```

No old Hasse edge can cease to be a cover: a newly maximal event cannot lie
strictly between two old events.  Therefore there is a canonical factorization

```text
H_D = H_C tensor H_new(i),
Omega_D^edge = Omega_C^edge tensor Omega_new(i)^edge,
```

and hence

```text
Tr_new(i)(Omega_D^edge) = Omega_C^edge.
```

Every finite causet admits a natural labelling and is obtainable by successive
maximal appends.  Thus this defines a state section on every finite causet,
not only on the census supports.

## Theorem 2: refoliation and DGC

For two births spacelike over a common parent, neither newborn belongs to the
other's precursor.  Their new Hasse-edge sets are disjoint.  The two append
maps therefore differ only by the canonical tensor-factor permutation that
exchanges the newborns:

```text
V_y V_x = Swap_(x,y) V_x V_y.
```

The edge-Haar state is fixed by that permutation.  Causet automorphisms also
only permute equal edge factors, so the state descends from natural-labelled
presentations.  The geometry probabilities remain whatever positive CSG law
was independently chosen; on every independent-birth square their path
weights satisfy the usual discrete general covariance identity.

## Theorem 3: conservation is supported, but not selected

The unsigned incidence register is a deterministic linear image

```text
q = B_+(C) a.
```

Therefore the edge-Haar state has support exactly on `Im(B_+)`, and its
pushforward is uniform on that image.  Every nonzero linear cycle or relative
holonomy read is likewise Haar.  In the one-cycle parametrization this gives

```text
t = 1/3,
r = (1-t)/(2t) = 1.
```

The law/state compatibility cone consequently reduces to `0<q0<1`.

This is compatibility, not selection.  It follows after choosing the
coherent trivial-character ray; the growth law did not choose that ray.

## Theorem 4: a forgotten recomputed read destroys bare projectivity

Let a child boundary coherently copy its complete current incidence view into
an orthogonal register.  For fixed new-edge labels `b`, two old assignments
`a,a'` leave the same copied read precisely when

```text
B_+(C)(a-a') = 0.
```

After tracing the new edges and the copied child view, the old edge density
matrix is therefore Schur-dephased into the cosets of `ker(B_+)`.  If

```text
r_C = rank_F3 B_+(C),
```

then the number of read sectors for `G=F3^2` is `9^r_C`.  The resulting state
is the equal mixture of that many orthogonal coherent fiber states.  Hence

```text
purity = 9^(-r_C),
D(rho_old, Omega_C^edge) = 1-9^(-r_C).
```

The disturbance is already `8/9` at rank one and tends to one with rank.  It
is ordinary record-induced decoherence.  Calling it a failure of conservation
or an emergent gravitational effect would be wrong.

By contrast, an increment-only record depending only on the new edge labels
has no old-label dependence and gives zero disturbance.

## Theorem 5: deterministic views have a composable recovery restriction

Let `f_C(a)` be any deterministic incidence, cycle, seam, or other derived
view of the retained edge archive.  Let `U_C` be the reversible controlled-add
unitary that computes the view into a zeroed register:

```text
U_C |a>|0> = |a>|f_C(a)>.
```

For an inclusion `C->D`, define the view-aware restriction on consistent-view
states by

```text
R_(D->C)(rho)
  = U_C [Tr_(E(D) minus E(C), view_D)(U_D^dagger rho U_D)
         tensor |0><0|_(view_C)] U_C^dagger.
```

This first uncomputes the child materialized view, then forgets only the new
archive factors and the now-zero child view, prepares a zero parent-view
register, and finally recomputes the correct parent view.  It is CPTP, and

```text
R_(D->C)(Omega_D^view) = Omega_C^view.
```

For nested appends `C->D->F`, immutable-edge inclusion gives

```text
R_(D->C) R_(F->D) = R_(F->C)
```

on the consistent-view sector.  The restriction is endpoint-defined and is
therefore independent of the chosen refoliation path.

## The projectivity trilemma

A coherent all-causet state cannot simultaneously mean all three of:

1. a pure state on every materialized register snapshot;
2. orthogonal publication of recomputed full reads; and
3. bare tensor-factor partial trace as restriction.

The programme need not abandon any physical mechanism.  It must name the
correct mathematical object:

- immutable edge data form the append-only carrier;
- incidence, holonomy, and seam values are maintained deterministic views;
- actual publication outcomes are durable history records;
- restriction is a channel appropriate to the view/process, not always a
  bare partial trace of a snapshot.

This is the exact point at which the database-log analogy becomes useful.
The Hasse-edge archive behaves like an append-only event log.  `q`, `h`, and
seam coordinates behave like materialized views.  Treating both the log and
every recomputed view as independent timeless tensor factors double-counts
information and produces the projectivity defect above.  The analogy does
not replace causal or quantum structure; it identifies the bookkeeping error.

## Conditional state selection

One `F3^2` edge has nine coherent character rays.  All have uniform label
probabilities, and their density matrices are invariant under translation
conjugation.  Strict invariance of the state vector under every independent
edge translation selects the trivial character; reflection also fixes only
that character in odd order.  Thus the coherent Haar ray is unique under the
combined requirements

```text
pure + monoidal + strict independent-translation invariant + reflection fixed.
```

Those are legitimate cosmological-state axioms, but law covariance does not
imply state invariance.  The theorem therefore offers a concise boundary-state
principle without pretending it was derived from CST.

## What is closed and what remains open

Closed here:

- existence on every finite causet of the chosen coherent edge-Haar section;
- automorphism and independent-birth refoliation covariance;
- conservation support and the exact one-cycle compatibility value;
- the bare-partial-trace obstruction for recomputed incidence reads;
- a composable restriction for every deterministic archive view.

Still open:

- whether the state symmetry principle above should be adopted;
- a single all-causet process including stochastic payload instruments,
  completed-boundary outcomes, and their durable records;
- selection of the CSG geometry law or a geometry backreaction kernel;
- continuum geometry, metric response, and an Einstein limit.

Machine certificate:
`support_all_causet_edge_haar_state_gate.py` and its JSON/result artifacts.
