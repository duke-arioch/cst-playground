# Consolidated append-only CST-to-quantum architecture

## Executive assessment

The project now supports one coherent finite toy architecture:

> A causal set is an append-only dependency history.  Each birth writes a
> typed relative-chain record.  Incidence gives its public boundary; compatible
> records merge by addition; homology appears only after boundary closure.
> Coarse local causal growth flows to a classical law, while quantum information
> survives in relational correlations of the durable ledger and may be read by
> collective positive observables on a closed boundary.

This is a real synthesis, but it is not yet quantum gravity.  It is currently
a classical stochastic geometry carrying a quantum relational process sector.
The decisive missing result is quantum interference or state-dependent response
between genuinely different causal geometries, with all covariance, positivity,
closure, and Bell gates still satisfied.

The latest closed-sector theorem improves the architecture by explaining why
that missing coupling should not be sought as a repeated local Hesse force.
Public off-diagonal coherence on a closed ledger is necessarily relational.

## The architecture in one picture

```text
causal birth / operation
        |
        v
append relative edge chain z_i and public boundary k_i = partial z_i
        |
        +---- open region: retain redundant local (sum, difference, bridge) records
        |                    local positive reads can remain bounded-support
        |
        v
merge by direct sum / chain addition
        |
        v
total boundary = 0  ----> closed physical sector
        |
        +---- quotient higher-overlap presentation redundancy
        |
        v
homology / alternating relational register
        |
        v
collective terminal or observer-boundary quantum effect
```

The causet is the happens-before skeleton of the log.  It is not assumed that
one fundamental event is already a point in a smooth spatial manifold.  The
database analogy is useful here: events are immutable record-forming operations,
the order is dependency, and public incidence is a materialized consistency
view.  The analogy does not supply an external clock, computer, or semantics;
those must emerge from the causal system itself.

## Layer 1: causal ontology

The fundamental geometric datum remains a locally finite partial order.  A
birth appends a new maximal event with an intrinsic precursor.  Natural labels,
birth indices, linear extensions, and implementation order are gauge or
bookkeeping data; physical amplitudes and reads must agree after the appropriate
unlabelled identifications.

The operational interpretation adds no new background structure:

| causet language | append-log language |
|---|---|
| event | irreversible typed operation |
| causal precedence | dependency / happens-before relation |
| precursor | legal read closure of the operation |
| Hasse-edge decoration | relative transaction payload |
| incidence register | public boundary / consistency view |
| cycle class | provenance invisible to the public view |

This interpretation is compatible with CST; it is not derived uniquely from
the CST axioms.

## Layer 2: decoration and conservation

### Stable rule

The fundamental decorated record is edge-first.  If \(a\) is the edge chain
and \(B\) the unoriented incidence map, the public vertex/cut record is

\[
 q=Ba.
\]

A legal microscopic change is an edge-record change

\[
 a\mapsto a+\phi,
 \qquad
 q\mapsto q+B\phi.
\]

For one changed unoriented edge, both endpoint registers shift with the same
sign.  Opposite-sign “neutral” shifts and isolated single-vertex shifts do not
stay in the reachable decorated sectors.  The conserved datum is membership in
the incidence image, not the naive sum of vertex charges.

Differences in \(\ker B\) change the hidden cycle ledger without changing the
public incidence record.  The corresponding conserved reads are characters of
the appropriate incidence cokernel/homology group.  Public incidence and cycle
memory must therefore be retained as distinct but related ledgers.

### Choice of group

The present minimal carrier is

\[
 K=\mathbb F_3^2\cong\mathbb Z_3\times\mathbb Z_3.
\]

This is a conditional minimality result, not a theorem of bare CST.  It is the
smallest tested decoration that simultaneously supports

- nondegenerate rank-two alternating incidence/Weyl structure;
- complex orientation-conjugate characters;
- distinct incidence and naive-neutral flow bookkeeping;
- a three-dimensional irreducible Heisenberg carrier; and
- the characteristic-three alternating quotient of three automorphic tops.

Exponent-two groups hide several of these distinctions.  Other odd groups are
not excluded; \(\mathbb F_3^2\) is the smallest coherent working choice under
the stated rank, orientation, and three-top requirements.

## Layer 3: durable memory and gluing

For an event-indexed local support \(S_i\), retain the relative chain and its
public cut boundary:

\[
 R_i=(E_i,z_i,k_i),
 \qquad k_i=\partial z_i|_A.
\]

Merge is chain addition:

\[
 R_i\boxplus R_j
 =\left(E_i\sqcup E_j,z_i+z_j,k_i+k_j\right).
\]

It is associative and commutative up to the canonical permutation of
event-indexed factors.  A completed ledger is closed when

\[
 \sum_i k_i=0.
\]

Only after that condition is satisfied does the retained chain define absolute
homology.  This reverses an earlier instinct: local \(H_1\) is not the primitive
datatype.  Relative chains plus unresolved boundary are.

Disconnected overlaps contribute reduced-\(H_0\) cut data, and triple overlaps
impose Čech relations.  Pairwise cut charges alone overcount memory.  The chain
complex is the cosheaf-like object; homology is its closed, quotiented output.

This layer is the most mature part of the model.  Exact tests established

- basis-free homology pushforward through changing cycle rank;
- the predicted Mayer--Vietoris correction for disconnected overlaps;
- all-order and both-parenthesization agreement on four triple covers;
- exact removal of higher-overlap redundancy; and
- Bell-locality of quotient-level reads under proved spectator splittings.

## Layer 4: local growth dynamics

The kinematics do not determine a unique local kernel.  On the smallest
affine-covariant, basis-preserving append channel, the normalized CP body has
real affine dimension 26.  Its classical subcone is a one-parameter interval,
and its pure strictly natural extremal family is \(\mathbb{CP}^1\).

Conservation, discrete covariance, positivity, and register-aware Bell locality
all leave this freedom.  This is not an embarrassment peculiar to the model:
locality and symmetry normally constrain dynamics without fixing every coupling.

The first genuine dynamical selector came from a causal fork-and-join diamond.
For two incomparable fresh appends from boundary \(B\), the affine-natural join
is

\[
 k=g+h-B.
\]

Under the tested fresh-environment, homogeneous diamond blocking:

1. one diamond erases the two continuous serial invariants from the visible
   channel;
2. two diamonds send the full 26-dimensional covariant cone into the classical
   interval; and
3. its remaining contrast obeys \(s\mapsto s^2\).

Every non-copying local channel therefore flows to uniform; exact copying is the
other endpoint.  This universality is conditional on the declared diamond
blocking assumptions, but within that class it is analytic and exact.

The implication is important:

\[
\boxed{\text{the best-derived local coarse geometry is classical.}}
\]

Trying to keep quantum coherence in the visible one-event growth channel is no
longer the favored route.

## Layer 5: where the quantum information resides

The diamond dilation is an isometry, so local classicalization moves information
rather than destroying it.  With branch displacements \(a,b\in K\), define

\[
 s=a+b,
 \qquad d=a-b.
\]

The pair \((s,d)\) is an exact recoding of \((a,b)\).  The Hesse response is
recoverable by a positive, branch-symmetric joint effect on \((s,d)\), but no
fixed Hermitian effect on \(d\) alone reproduces it.  Across adjacent diamonds,
the local differences also fail to glue without the intermediate bridge sum.

The complete quantum ledger is therefore

```text
visible sums + difference/cycle fibers + interface bridge records,
```

not an independent qudit attached to every event.

On an open redundant append ledger, retaining every local \((s_i,d_i)\) keeps
regional effects bounded-support and cylindrically consistent.  Normalizing the
ledger to minimal coordinates creates growing support for at least one region.
Redundancy is thus what preserves locality of the observable algebra.

On a globally closed cover, a stronger constraint appears.  The new
closed-sector theorem proves that an operator changing one public \(s_i\) must
either leave the physical sector or change complementary records.  Canonical
dressings require a compensator, and distinct compensators are inequivalent for
every public-off-diagonal transition.  Quantum coherence survives, but it is
relational at closure.

These two statements are compatible:

- **open append ledger:** local records and local reads can coexist because
  unresolved boundary is retained;
- **closed physical ledger:** public-off-diagonal reads cannot remain strictly
  regional because the total boundary is constrained.

## Layer 6: the surviving quantum read

For three closed public records in characteristic three,

\[
 s_0+s_1+s_2=0,
\]

the alternating quotient

\[
 q=s_0-s_1=s_1-s_2=s_2-s_0
\]

is fixed by even top permutations and inverted by odd ones.  The Hesse parity
intertwiner turns this into a positive, unlabelled collective effect.  It is
chart-independent and retains the \(\pi/3\) Bargmann phase.

This establishes a concrete quantum boundary/comparison algebra.  It does not
establish that the Hesse fiducial is selected by CST.  The fiducial remains a
boundary-instrument choice transported covariantly with the decoration chart.

Repeated overlapping Hesse updates are retired from the fundamental dynamics.
The selected Lüders maps did not sew; record-unitary freedom did not repair
them; and the complete census of already-derived Weyl/incidence symmetries
contained no repairing braid.  The later closed-cover test independently found
leakage, compensator dependence, and Hesse-specific noncommutativity.

Previously constructed Weyl phases, associators, and topological completions
may remain useful boundary comparison data in their certified scopes.  They are
not required components of the minimal append growth law, and none should be
promoted to a fundamental interaction merely to rescue rejected backreaction.

## Status relative to the Srivastava--Surya no-go

The original escape remains correct, but its meaning is now narrower and more
precise.

The decorated model lies outside the S&S hypotheses because

1. growth maps enlarge changing boundary spaces and are rectangular rather than
   nonsingular endomorphisms of one fixed space;
2. Bell comparisons are made after matching the full conserved decorated
   interface, not on the algebra of bare causet transitions;
3. retained incidence and cycle records create physical sectors absent from
   order-only growth; and
4. quantum comparison acts on relational ledger variables and compatible
   history fibers, not merely on scalar transition generators.

The new theorem reinforces point 3: after closure, the physical observable
algebra has relational support and does not factor as independent full regional
matrix algebras.  That is exactly the structure suppressed by a bare-transition
description.

However,

\[
\boxed{
\text{evading the hypotheses of a no-go does not derive a nonclassical growth law.}
}
\]

Our best local RG is actually classical, and the permitted quantum read is
collective.  Thus the current success is a consistent route around algebraic
inertness, not yet a demonstration of quantum spacetime dynamics.

## What arXiv:2607.00096 changed

The paper did not change the rectangular-map or conserved-interface escape from
S&S.  Its useful contribution was to separate kinematic state-space
indefiniteness from positivity of physical processes: a hidden involution,
process symmetry, and null/orthogonal sectors can yield positive observable
probabilities even when the auxiliary space is not positive definite.

The earlier finite work found suggestive analogues—charge inversion exchanging
conjugate clock sectors and protected same-clock algebras—but never completed
the required Krein metric, process projector, or null-sector proof.  That claim
must remain unmade.

The present append-only architecture uses ordinary positive Hilbert spaces, CP
maps, positive effects, and explicit quotient embeddings.  It therefore no
longer needs indefinite-metric positivity as a rescue mechanism.  The paper
remains conceptually valuable as a warning that positivity belongs to physical
processes and reads, not automatically to every auxiliary record coordinate.

## Derived, chosen, rejected, and open

| component | status |
|---|---|
| causal partial order and append of maximal events | CST starting point |
| event as typed record-forming operation | compatible interpretation, not unique derivation |
| edge-first incidence law \(q=Ba\) | derived for the decorated construction |
| incidence-image reachability and homology-character conservation | exact finite classification |
| chain addition, boundary closure, Čech quotient | theorem / exact finite tests |
| register-aware spectator locality | theorem when the read factorization is proved |
| \(K=\mathbb F_3^2\) | conditionally minimal modeling choice |
| 26-dimensional local CP cone / \(\mathbb{CP}^1\) pure family | exact classification in the stated channel class |
| diamond torsor join and two-step visible classicalization | exact under declared blocking assumptions |
| sum/difference/bridge quantum ledger | exact finite construction |
| closed-sector regional-operator obstruction | theorem for finite abelian \(K\) and \(m\ge3\) |
| alternating three-top quotient | derived from closure, \(S_3\), and characteristic three |
| Hesse fiducial/instrument | additional positive boundary structure |
| repeated Hesse growth backreaction | rejected |
| symmetry-derived braid repairing that backreaction | nonexistent in the certified symmetry family |
| faithful winding class / full quantum double | optional earlier completion, not in the minimal core |
| unique local growth coupling | not derived |
| cylinder-consistent quantum state on arbitrary causets | open |
| quantum interference between different geometries | open and decisive |
| manifoldlike continuum, dimension, Lorentz regime, Einstein limit | open |

## What the model presently explains

It gives a comprehensible structural answer to several “why” questions:

- **Why conservation?** Because an append writes a relative relation with a
  boundary; compatibility is the condition that boundaries cancel on merge.
- **Why hidden quantum memory?** Different relative chains can have the same
  public incidence; their difference is a cycle.
- **Why nonlocal quantum observables?** Closure forbids changing one public cut
  without compensating the complement.
- **Why classical local geometry?** Durable fork records act as which-branch
  environments and drive the visible diamond channel to the uniform classical
  fixed point.
- **Why retain redundant records?** Minimal compression converts local reads
  into long-support operators; the append log preserves bounded support.
- **Why characteristic three in the current example?** Three automorphic
  alternatives have a unique alternating quotient only in characteristic three
  among the tested prime fields.

It does not yet explain why our universe is four-dimensional, approximately
Lorentzian, governed by Einstein dynamics, or in this particular quantum state.

## Geometry-interference discriminator: completed

The first strongly positive, cylinder-consistent state test is now complete.
It uses the nonisomorphic three-chain and two-parent V, gives them the same
closed 81-state ledger and terminal Hesse quotient, and retains both geometry
flags exactly as the append architecture requires.

The result is

\[
\boxed{
\text{boundary Hesse interference}=-1/27,
\qquad
\text{geometry off-diagonal}=0.
}
\]

Both terminal outcomes form a normalized strongly positive process.  A neutral
append pulls it back with residual \(6.02\times10^{-36}\), and the geometry
off-diagonal remains zero.

The reason is a multiplicity theorem.  If \(r\) nonisomorphic fillings carry
the same derived boundary representation, then

\[
\mathcal H\cong\mathbb C^r_{\rm geometry}\otimes\mathcal H_{\rm boundary},
\qquad
A_{\rm derived}=I_r\otimes A_{\rm boundary}.
\]

The commutant contains the full \(M_r\) geometry algebra.  Boundary closure,
Čech descent, Hesse covariance, and boundary positivity cannot select a vector
or relative phase in that multiplicity.  A coherent geometry eraser can create
an order-one signal, but three equally valid cube-root phases give probabilities
\(1,1/4,1/4\).  It is unselected dynamics.

The negative result has one constructive exit.  Exhausting all 40 naturally
labelled four-event posets finds no common one-birth child of the chain and V.
Exhausting all 357 five-event posets finds one unlabelled common future after
two births.  Therefore an actual two-step growth transfer—not another boundary
operator—is the first place where the geometry multiplicity can be compared
without inserting an eraser.

That two-path transfer gate is now complete.  The common child induces a
rank-one positive parent Gram matrix with normalized visibility one for all
four positive CSG coupling families tested.  All nine linear extensions have
the same amplitude to \(1.55\times10^{-17}\); the coherent/classical pair
measure ratio is exactly two; parent rephasings change no probability; and a
neutral spectator preserves the comparison ratio to \(2.29\times10^{-16}\).

The loop holonomy is nevertheless trivial to \(2.22\times10^{-16}\).  The
chain and V arms are different natural growth slicings of one final causet.
Thus the pass establishes quantum-compatible DGC/refoliation coherence, not a
new physical phase between distinct final geometries.  Copying the slicing to
an orthogonal archive removes the overlap exactly.

The decorated holonomy discriminator is also complete for this minimal common
future.  Its Hasse graph is the tree

\[
4-1-0-3-2,
\]

so its unsigned incidence map has rank four on four edges and zero kernel.
All 6,561 edge assignments give distinct full public charge records.  There is
no hidden cycle lift and hence no Wilson/Hesse phase to test.

A naive global ordered-Weyl product does produce nonzero exponents on 3,888 of
the 6,561 decorations.  They are algorithmic: moving a spacelike write through
the natural order creates the phase, and the certified interchanger cancels
every one.  This is exactly the false positive the chain-level premortem was
designed to catch.

The topology census supplies the next valid target.  Among all 357 naturally
labelled five-event posets, the unique chain/V common future is acyclic.  Among
all 4,824 six-event posets, there are 12 unlabelled common futures and five have
nonzero Hasse-cycle rank.  The first witness has Hasse edges

\[
(0,2),(0,4),(0,5),(1,4),(1,5),(2,3),
\]

with cycle rank one.  The next legitimate gate is therefore a charge-preserving
cycle shift on this six-event common future, not another phase ansatz on the
five-event tree.

## Bottom line

The possibility space is now substantially narrower:

```text
freeze:
    edge-first incidence conservation
    append-only relative chains and public boundaries
    higher-overlap quotient relations
    register-aware locality
    classical visible diamond RG

retain as quantum:
    relational sum/difference/bridge correlations
    closed collective quotient effects

do not revive:
    repeated regional Hesse backreaction
    fitted braid/interchanger repairs
    claims that symmetry selects all local couplings

decide next:
    whether the first cycle-supporting six-event common future carries a
    nontrivial relational Wilson phase after DGC interchangers.
```

That is the shortest honest route from the present CST construction toward a
toy theory deserving the name quantum gravity.
