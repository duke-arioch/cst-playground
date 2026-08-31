# Symmetric endpoint-kernel decorated CSG theorem

## Theorem

Let `A` be a finite set of durable event types, let `mu(a)>=0` be a
full-support probability state, and let

```text
p:A x A -> (0,1)
```

be a direct-selection kernel.  A newborn first receives type `b` with
probability `mu(b)`.  Conditional on `b`, it independently selects every old
event `x` with probability `p(a_x,b)` and takes the transitive closure of the
selected set as its causal precursor `P`.

Then the aggregated transition probability is

```text
Pr(P,b|C,a)=mu(b)
             product_(x in Max(P)) p(a_x,b)
             product_(y outside P) [1-p(a_y,b)].             (1)
```

It is normalized on every finite marked parent.  It satisfies matched-read
register-aware Bell causality.  It satisfies discrete general covariance on
every finite marked causet if

```text
p(a,b)=p(b,a).                                               (2)
```

Conversely, with full type support, DGC for the two-birth antichain forces
(2).  The complete history probability is therefore

```text
product_events mu(type)
product_Hasse_links p(a,b)
product_incomparable_pairs [1-p(a,b)],                       (3)
```

which depends only on the final marked causal set.

For maximal-frontier type counts `K_a`, the exact conditional update is

```text
K_a(n+1)=1[newborn type=a]
         +Binomial(K_a(n),1-p(a,newborn type)).               (4)
```

Writing

```text
r_a=sum_b mu(b)p(a,b),
```

the exact mean and stationary mean are

```text
E[K_a(n)]=mu(a)[1-(1-r_a)^n]/r_a,
E[K_a]=mu(a)/r_a.                                            (5)
```

Consequently `sum_a r_a E[K_a]=1`: one old maximal event retires per append
on average in stationarity, although the frontier width and composition depend
on the type state `mu`.

## Proof

To generate a given precursor `P`, every maximal element of `P` must be
directly selected, every event outside `P` must be unselected, and selections
inside `P\Max(P)` are redundant.  Summing each redundant Bernoulli coin gives
one, proving (1) and normalization.

A spectator lying outside both precursors in a Bell comparison contributes
the same factor `1-p(a_s,b)` to both transitions, so it cancels from their
ratio.  The newborn type is held fixed because it is part of the matched
decorated interface.

For two incomparable births of types `a,b`, every factor involving the old
parent occurs once in either order.  The only order-sensitive factor is the
absence of a relation between the newborns: the two paths contain
`1-p(a,b)` and `1-p(b,a)`.  Symmetry makes the diamond commute.  Conversely,
full support and DGC on the empty-parent two-birth diamond equate those two
positive factors and force symmetry.  Multiplying (1) over a history leaves
one `p` factor for every cover and one `1-p` factor for every incomparable
pair, proving (3).

An old maximal event of type `a` remains maximal precisely when the newborn
does not select it, proving (4).  Averaging over the independent newborn type
gives survival probability `1-r_a`; summing the geometric age series proves
(5) and the unit retirement balance.

## Minimal nontrivial `Z3` member

The certified gate uses the charge-conjugation and permutation-covariant
kernel

```text
p(a,b)=3/4  if a=b,
p(a,b)=1/4  if a!=b.
```

On the same bare two-point antichain, changing the durable parent types changes
full-versus-empty precursor odds by a factor of nine.  Changing the newborn
type state from Haar `(1/3,1/3,1/3)` to the reflection-even state
`(1/2,1/4,1/4)` changes both a precursor probability and the stationary
frontier mean exactly.  Thus the construction is not ordinary transitive
percolation with a renamed scalar coupling.

The constant-kernel subfamily is ordinary transitive percolation.  A
source-only kernel is generically asymmetric and fails the two-birth DGC
square, explaining why causal backreaction must be relational rather than an
old-tip hazard.

## Positivity and quantum scope

All transition probabilities are positive and normalized, so retaining the
newborn type, selection mask, and precursor outcome gives the standard
square-root isometric dilation.  This certifies strong positivity of the
fine-history Gram measure.  The present construction nevertheless uses only
the diagonal type probabilities `mu`; it is diagonal state-to-geometry
backreaction, not a coherent geometry superposition or a selected quantum
state.

## Relation to the conserved incidence archive

The type in this theorem is immutable provenance, not the mutable unsigned
vertex-charge sum.  Existing project certificates provide:

- an immutable incidence/homology archive;
- a branch-complete one-event provenance tower on its certified support;
- an essentially unique conditional Fourier pairing between conserved
  holonomy and provenance.

Those results make the endpoint type a concrete candidate rather than an
arbitrary color.  They do not yet construct the type functorially on every
causet, make the first resonant provenance split independent of chart data,
or select `p` and `mu`.

## Finite certificate

The machine gate audits 160,293 direct selection masks, 86,751 marked
five-event final causets, 111,573 DGC squares, and 59,976 Bell spectator
comparisons with exact rational residual zero.  An asymmetric control fails
by an order-one exact amount.

## Next bridge

Realize the symmetric kernel on the smallest certified provenance/Fourier
tower.  The required checks are anchor-chart independence, refinement by the
actual incidence-edge outcomes, preservation of the existing pseudonatural
refoliation squares, and recovery of (1) after those edge outcomes are
marginalized.  This is the point at which the abstract marked-CST theorem
either joins the conserved decoration architecture or fails.

Machine certificate:
`support_symmetric_endpoint_kernel_csg_backreaction_gate.py` and its
JSON/result artifacts.
