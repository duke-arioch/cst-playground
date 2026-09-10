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

## First cyclic common future: Wilson memory survives but factorizes

The six-event cyclic witness has now been tested at the chain level.  Its
Hasse edges are

\[
(0,2),(0,4),(0,5),(1,4),(1,5),(2,3),
\]

and its unsigned incidence map over \(\mathbb Z_3\) has rank five on six
edges.  Thus it has one scalar kernel generator and, for
\(K=\mathbb Z_3^2\), nine hidden lifts of every public charge record.  The
cycle flow

\[
(0,t,-t,-t,t,0)
\]

preserves every public vertex charge and is resolved exactly by the Wilson
coordinate

\[
h=e_{04}-e_{14}+e_{15}-e_{05}=t.
\]

This sector passes the quantum-consistency gates.  All 48 \(GL(2,3)\)
transformations preserve the character pairing under the dual action; cycle
reversal conjugates the phase; the Hesse \(O_6\) translation kernel is positive
semidefinite of rank six; and the aggregate newborn-event writes vanish, so
the phase is independent of natural growth order without a fitted
interchanger.  This is the first genuine decorated Wilson memory in the
chain/V common-future line.

In the boundary-neutral tail sector it does not couple to the geometry
multiplicity.  The two paths create events 5 and 4 on opposite sides of the
extra tail \(0\to2\to3\), but use the same precursor \(\{0,1\}\), core
\(0\to5\leftarrow1\), core charges, and new edge labels.  With zero interface
flux, all 18 opening/closing reads agree.  Register-aware Bell locality then
forces an arbitrary stage-independent cycle kernel \(\kappa(h)\) to be shared,
giving

\[
A_{\rm joint}=A_{\rm geometry}\otimes\kappa,
\qquad
G_{\rm joint}=G_{\rm geometry}\otimes G_{\rm Wilson}.
\]

The computed joint amplitude has Schmidt rank one.  An arm-dependent
character control raises it to rank two immediately, but only by assigning
different dynamics to identical Bell-local reads.  A chain-versus-V Wilson
phase is also reproduced unchanged between two decorations of the chain arm,
so it labels decoration rather than shape in this neutral slice.

The qualification is essential.  A general decoration \(a\) on edge
\(0\to2\) deposits cut flux in the shared event-0 register.  The chain-first
path sees that register before the two cycle births; the V-first path sees it
only after them.  Exhausting all 81 \((a,h)\) pairs gives equal two-step reads
in the nine \(a=0\) cases and different reads in all 72 \(a\ne0\) cases.
Nonzero tail flux is therefore register-adjacent, not an unread spectator.

The exchange-square premortem corrected the first candidate.  The dot product

\[
\omega^{a\cdot h}
\]

is not canonical when both labels transform in the defining incidence
representation: only eight of the 48 \(GL(2,3)\) transformations preserve it,
and there is no nonzero untwisted invariant bilinear form.  The already-derived
Weyl carrier instead supplies the alternating phase

\[
\chi(a,h)=\omega^{p_a f_h-p_h f_a}.
\]

The full exchange-square gate is now complete.  Strict scalar DGC rejects
\(\chi\): 48 of the 81 \((a,h)\) squares have nontrivial cube-root holonomy,
and state rephasing cannot remove it.  The later tail move cannot supply the
compensation through an ordinary local kernel because the closed cycle has
zero public boundary and hidden \(h\) is absent from its causal read.

Braided DGC passes exactly.  The certified conjugate-orientation Weyl doublet
obeys

\[
D_aD_h=R(a,h)D_hD_a,
\qquad
R=\operatorname{diag}(\chi I_3,\bar\chi I_3).
\]

Exchange sewing, both bicharacter hexagons, the three-move braid, positivity,
and normalization all pass below \(1.4\times10^{-15}\).  The alternating form
is unique up to scale under \(SL(2,3)\); determinant-reversing transformations
conjugate it and swap the two orientation sectors, restoring full
\(GL(2,3)\) covariance.

This is genuine quantum structure but not derived backreaction.  Treated as a
raw controlled gate on independently fixed \(a,h\) registers, \(R\) is
maximally entangling with Schmidt rank nine and entropy \(\ln9\).  In this
common-future diagram, however, the two arms are natural growth slicings of
the same final decorated causet.  Their states and observables must be
transported together.  The commutant of every mark-dependent arm transport
has dimension two and contains only arm-diagonal effects.  A fixed coherent
arm eraser breaks covariance with residual \(\sqrt3/2\) and produces the
chart-dependent probability range \([1/4,1]\); a transported eraser sews but
returns the constant probability one.

This cleanly separates two previously entangled ambitions:

- decorated append-only growth supports nontrivial topological quantum memory;
- that memory does not automatically supply geometry selection or
  backreaction.

The timelike census is now complete at six events.  The 271 naturally labelled
common futures reduce to 12 isomorphism classes.  Five have graph cycles, but
only three have nonzero unsigned-incidence kernel; this corrects the earlier
use of graph cycle rank as a proxy for conserved Wilson support.  None places a
complete incidence cycle in the strict causal past of another event.  The
result is unchanged under all 2,160 relabellings of the three incidence-cyclic
representatives.  Six events support Wilson memory, but only at the final or
spacelike-exchange level.

Seven events suffice.  Append a cap event 6 above the two tops of the first
Wilson square.  Its strict causal past is

\[
P_6=\{0,1,4,5\},
\]

whose Hasse graph is \(K_{2,2}\) and whose incidence kernel has dimension one.
The nine \(\mathbb Z_3^2\) Wilson ledgers have one common zero public boundary
but remain nine distinct durable precursor records.  Every one of the 50
linear extensions places the complete cycle before the cap.  The old tail
\(0\to2\to3\) can occur before or after the cap and lies outside its precursor.

Two nonisomorphic cap continuations make the branch geometric rather than a
pair of tags on one birth.  The **core cap** lies above the Wilson square while
the old tail remains incomparable, leaving two maximal events.  The **full
cap** lies above the entire six-event parent, leaving one maximal event.  Both
precursors contain the complete Wilson cycle.

A minimal binary continuation instrument on these two moves now exists.  As a
transparent witness, take

\[
p(h)=
\begin{cases}
3/4,&h=0,\\
1/4,&h\ne0.
\end{cases}
\]

The diagonal selected/complement Kraus pair is positive and normalized,
invariant under all 48 \(GL(2,3)\) transformations and all four causal
automorphisms of the square, and has zero Bell-ratio change under every tail
label.  Nonzero tail labels are visible cut flux rather than unread spectators;
the instrument passes by being independent of that additional available
register.  On a coherent Wilson input, retaining the geometry-branch record
gives Schmidt rank two.  This is the first legal timelike geometry-memory
backreaction in a normalized two-move append-only sector.  It is not yet a
normalization over every causal-set birth allowed from the six-event parent.

The result is existence, not uniqueness.  Linear covariance distinguishes the
orbits \(\{0\}\) and \(K\setminus\{0\}\), leaving two free probabilities.  If
all cycle translations were imposed as gauge symmetries, a binary geometry
effect would scalarize; a covariant nine-outcome decoration read would survive,
but would not select causal geometry without a new bridge rule.

The present architecture favors treating cycle translations as physical state
changes: Wilson characters measurably distinguish them.  Quotienting them as
gauge would discard the durable quantum memory already certified.  The next
gate should therefore provisionally retain the general zero/nonzero response
and embed the two caps into a normalized census of every legal birth from the
six-event parent.  Repeated caps, cylinder consistency, and coarse-graining
come after that embedding.

The first all-birth embedding supplied a useful one-step witness.  The
six-event parent has 17 legal ideals, reduced by its two automorphisms to 14
transition orbits and 14 distinct unlabeled children.  Splitting a fixed
core/full pair total kept the denominator Wilson-independent and produced an
absolute geometry shift of \(1/17\).  The eight-event cylinder premortem,
however, rejects its **uniform labelled-ideal baseline** as fundamental.

The obstruction is exact.  The core-cap intermediate has 20 ideals and the
full-cap intermediate has 18.  Normalizing uniform weights separately gives

\[
\frac{P(A\to B)}{P(B\to A)}=\frac{18}{20}=0.9.
\]

This 10% defect is independent of Wilson memory.  It is ordinary inconsistent
normalization, not quantum backreaction.  The uniform baseline is therefore
retired despite passing the one-step gate.

The correct baseline is the already-established CSG family.  For a precursor
ideal \(I\),

\[
w_{\rm CSG}(I)=\lambda(|I|,m_I)
=\sum_{k=m_I}^{|I|}
\binom{|I|-m_I}{k-m_I}t_k,
\]

and the exhaustive ideal sum is \(\lambda(n,0)\) for every parent.  Across the
original parent and both seven-event intermediates, this identity holds to
\(1.42\times10^{-14}\) for all four positive coupling families tested.

Now redistribute only the unchanged CSG total \(B\) of the core/full pair:

\[
w_A(h)=B p(h),
\qquad
w_B(h)=B[1-p(h)].
\]

The marked precursor signatures are unchanged by the peer append, so \(B\) is
identical on both routes.  The resulting all-birth kernels are positive,
normalized, isometric, parent-automorphism invariant, and leave every
nonreading ratio Wilson-independent.  The two peer orders reach exactly the
same eight-event causet after exchanging newborn labels, with maximum
probability residual \(2.17\times10^{-19}\), coherent amplitude residual
\(6.94\times10^{-18}\), and visibility one.  No fitted phase is required.

Thus the Wilson-conditioned response survives its first cylinder, while the
exploratory baseline does not.  This peer square cannot select \(p_0,p_1\):
the factors \(p(h)[1-p(h)]\) commute and cancel between routes.

## Constant-total decorated CSG extension theorem

The finite mechanism now has a theorem-level formulation.  Partition some
legal births into intrinsically selected responsive blocks
\(\mathcal B_\alpha(X)\), retain each block's undeformed CSG total

\[
W_\alpha(X)=\sum_{e\in\mathcal B_\alpha(X)}w_X(e),
\]

and redistribute it with a positive, normalized response
\(r_{\alpha,X}(e\mid h)\).  Constant total is necessary and sufficient for
preserving the parent normalization when all weights outside the block are
fixed.  It is not sufficient for the rest of the growth axioms.

Writing \(F_X(e)=\widetilde w_X(e)/w_X(e)\), register-aware Bell causality
requires spectator-natural multiplier ratios,

\[
\frac{F_{sX}(se)}{F_{sX}(sf)}=\frac{F_X(e)}{F_X(f)},
\]

and every independent-birth diamond requires the multiplicative cocycle

\[
F_X(e)F_{X+e}(f_e)=F_X(f)F_{X+f}(e_f).
\]

These conditions are exact: dividing the deformed Bell ratios or diamond
products by their valid CSG counterparts proves necessity and sufficiency.
Automorphism-equivariant block selection removes natural-label dependence,
and every positive normalized response has a retained-record isometric
dilation, hence finite-history Gram positivity.

The executable theorem gate passes 19/19 tests.  Its adversarial controls show
that the distinctions are real: a model can preserve the transition total at
every parent yet give diamond products \(1\) and \(3/4\), and equal path
probabilities can still hide a cube-root amplitude holonomy.  In the actual
Wilson/CSG peer square the block-total drift is zero, the probability cocycle
residual is \(2.17\times10^{-19}\), the coherent residual is
\(6.94\times10^{-18}\), every nonreading ratio is Wilson-independent, and all
responsive ideals pass the parent-automorphism test.

This is a conditional finite-history theorem.  It does not derive the response
\(p(h)\), prove that the core/full block has an intrinsic continuation on every
causet, or certify all diamonds, nested caps, overlapping cycles, or global
history loops.

The full local diamond census is now complete.  The six-event parent has 17
legal births and 153 unordered commuting diamonds with repetition.  All 153
reach the same final relation under newborn exchange and satisfy baseline CSG
DGC.  The response touches 33 of them, reduced to 27 automorphism orbits and 27
unlabelled final causet types.  Across all nine Wilson sectors and four
positive CSG coupling families, the durable core/full activation archive has
zero failures on those diamonds and zero failures in 18,972 spectator-natural
Bell multiplier comparisons.  Its maximum probability and amplitude
residuals are \(8.67\times10^{-19}\) and \(6.94\times10^{-18}\).

The archive-free control is decisive.  Recomputing the binary block from the
Wilson core and the current bare parent still normalizes every parent, but all
1,116 nontrivial responsive-square instances fail DGC and all 18,972 Bell
comparisons fail.  The largest probability defect is \(2.74\times10^{-2}\),
not roundoff.  Two intermediate parents possess bare automorphisms that move
the archived block, and in one case even preserving the Wilson-cycle support
does not fix the old full precursor.

Therefore the consistent state is not merely \((C,h)\) with \(C\) a bare
causet and \(h\) a scalar Wilson value.  It includes a durable activation
context:

\[
\text{state}=(\text{causet},\ \text{incidence/Wilson ledger},\
\ \text{activation archive}).
\]

This is the event-sourced/database-log interpretation in mathematical form.
The archive is physical relational memory, because deleting or recomputing it
changes Bell ratios and growth holonomy.  The next issue is how such an archive
is created without a preferred natural time and whether a causally nested cap
can reuse it coherently.

The archive-genesis/descent gate now answers the first half negatively for a
single snapshot.  The six-event parent has 32 linear extensions.  Activating
when the Wilson cycle first becomes readable produces the core archive on 4,
the five-event intermediate archive on 10, and the full archive on 18.  Fourteen
of 57 adjacent spacelike swaps change that choice.  Across all 17 peer parents,
all remain ambiguous and 836 adjacent swaps change their first-read archive.
Deleting a peer spectator always descends correctly, so the rule is a
consistent log of a serialization—but the serialization is not DGC-invariant.

Nor can one merely switch on the old pairwise response when a chosen archive
becomes legal.  All 72 family/Wilson genesis Bell controls fail, with multiplier
residual up to 2.27, even though normalization remains exact.  The new peer
event is outside the core precursor and cannot locally change its transition
ratio.  A full-context seal event fails for a separate exact reason: every
later precursor reading it must contain its entire causal past, so no core-only
branch remains.

The surviving archive object is not one snapshot but the monotone family
\(\mathcal A(C)\) of all order ideals containing the Wilson support.  At the
root,

\[
\mathcal A(C)=\{\{0,1,4,5\},\{0,1,2,4,5\},
\{0,1,2,3,4,5\}\}.
\]

This family is independent of natural order, covariant, and its old members
survive every peer append.  In that limited exact sense the CRDT analogy is now
real: update is monotone set union rather than agreement on a mutable latest
snapshot.  But the two nontrivial archive responses overlap at the core.
Applying them as independent binary redistributions is order-dependent in all
36 controls, with maximum normalized defect 0.0335.  A single joint
constant-total kernel and a bounded sufficient statistic are now required.

The joint-kernel gate resolves the overlap but not genesis.  One three-archive
kernel preserves their combined CSG total, assigns a Wilson-dependent fraction
to the core-equivalent geometry class, and distributes the rest among the two
nontrivial archives in baseline proportions.  With the family already durable,
it passes all 1,728 DGC instances and all 27,540 Bell comparisons; maximum
probability and amplitude residuals are \(1.73\times10^{-18}\) and
\(1.39\times10^{-17}\), and the geometry-memory amplitude rank is two.

The same construction fails when the eligible family is recomputed from the
current parent: 1,584 DGC and 26,928 Bell instances fail.  Tuning \(p\) cannot
repair the binary class comparison because \(p/(1-p)\) cancels while the
baseline class odds change under every tested parent/family extension.

There is also an exact strict-genesis result.  With nested readable archives
\(A_0\subset A_1\subset A_2\), local deformations supported only on readable
moves and fixed unreadable weights obey

\[
\begin{pmatrix}1&0&0\\1&1&0\\1&1&1\end{pmatrix}\delta=0.
\]

The matrix has determinant one and nullity zero.  Thus no nontrivial scalar
Markov response can switch on through those stages while keeping every parent
normalized and treating archive-completing appends as matched-interface Bell
spectators.  If those appends instead write a physical interface register,
the comparison changes—but the write must be localized and sewn explicitly.

Finally, two archive-class totals are not an exact bounded CRDT state.  The
same summary pair represents both duplicate and distinct singleton merge
inputs, whose union totals differ.  Exact convergence needs archive identity
or overlap metadata (distributed bounded payload per event may still be
possible, but fixed total state is not), a disjoint-atom restriction, or an
approximation.

## Common-past retained-record genesis audit

The explicit rectangular record write has now been sewn to peer CSG growth on
the minimal \(K_{2,2}\) Wilson cycle.  Across 24,948 instrument/CSG diamonds it
has zero failures and maximum residual \(3.47\times10^{-18}\).  Immutable
event-keyed provenance is an exact compatible join, while aggregate totals
retain the duplicate/distinct collision.  The correct boundedness claim is per
event, not total.

Once a complete three-archive family is present above the write, the mature
joint kernel transfers: 972 DGC instances and 8,640 Bell comparisons have zero
failures, and the geometry-record amplitude rank is two for all four CSG
families.  The mature two-record-orbit/two-geometry-class tangent has dimension
two; quotienting the record-blind redistribution leaves one physical
backreaction contrast.

The write does not by itself solve response genesis.  If the three geometry
options become legal successively, the post-write scalar constraints are again
unit triangular and have nullity zero.  The certified instrument writes the
Wilson outcome but no geometry-choice carrier.  Its uniform outcome marginal
also fails to select uniquely between the two nontrivial coherent-overlap
orbits.  The separately classified decorated cylinder is compatible with a
common old record—different records remain orthogonal while later alternatives
within one record can interfere—but that overlap is not derived by the write.

The remaining construction obligation is therefore a covariant future-geometry
carrier in the rectangular write, or an explicitly cylinder-level coherent
process.  Another scalar activation rule cannot meet it.

## Minimal future-geometry carrier classification

The mature three-output Wilson block has conditional amplitude rank two for
each fixed CSG coupling law.  Its exact factorization is a two-state predictive
carrier followed by an isometric three-output decoder.  Dimension one is
excluded by a best rank-one error of 0.4775; the rank-two reconstruction and
\(GL(2,3)\) covariance residuals are at roundoff and zero respectively.

This algebraic carrier does not give an ordinary causal-geometry genesis law.
Above a common maximal cap, one future birth has only one causal type.  The
first choice is a two-event chain versus fork.  Fork events are spacelike peers
with the same immutable causal read.  Bell naturality therefore makes their
local effect independent of how many peers already exist.  The peer-count
difference operator has only constant sequences in its kernel; imposing zero
effect after a finite quota forces zero effect from the start, in every carrier
dimension.  The explicit minimal chain/fork redistribution normalizes but
fails all 36 Bell controls, with residual up to 1.55.

The rank-two carrier also cannot act as a consumable quantum coordination
token.  Its two orbit states overlap by \(\sqrt3/2\), so exact broadcasting
would require the false identity \(s=s^2\).  Branches can regenerate it from
the orthogonal Wilson record, but then it is unlimited shared data and still
cannot count spacelike peers.

Therefore a finite future carrier is either an internal decoration or a bond
used once at a common future comparison.  The remaining viable construction is
a bond-two cylinder with a physical final cap.  Unbounded exchangeable peer
growth remains compatible with Markov locality, but it is not the certified
finite mature response.

## Bond-two cap/refoliation covariance classification

The physical-cap construction has now passed its internal checks at every
chosen cap in the exhaustive five/six-event census.  Across 15 embedded chain/V
cap pairs and four positive CSG families, the cap effect, its complement, and
the induced carrier kernel are positive to roundoff; $GL(2,3)$, basis rephasing,
and DGC residuals are at roundoff or zero.  Positivity is mostly by construction
for the normalized rank-one effect; cap covariance is the discriminating gate.
Moving a cap forward by adjoining a universal top is projectively covariant.

The stronger headline gate fails.  A representative completion gives a common
cap ray to $4.01\times10^{-16}$, but the raw coherent sum over every completion
has distance 0.7038 from the five-event reference and full cap-set diameter
1.1297.  If the chain and V arms have
representative amplitudes $a_C,a_V$, their cap row is

\[
r_F\propto(N_C(F)a_C,N_V(F)a_V),
\]

and the relative completion multiplicity varies across cap geometries.  DGC
identifies representatives inside an orbit; it does not choose the physical
measure of refoliation orbits.  Representative, raw, and square-root weighting
therefore disagree.

Under the pre-registered interpretation rule, the present cylinder is a
positive **final-boundary-condition construction**, not yet a derived local
measurement at arbitrary reconvergence.  This does not establish that a final
boundary is fundamental: if natural labelings are gauge copies, a derived
groupoid quotient may restore the local reading.  But that quotient and its
measure are now the load-bearing missing theorem; adopting representative
weight by convention would beg the question.

## Refoliation-groupoid measure classification

The missing orbit-measure theorem has now been tested.  Every one of the 28
completion-order swap groupoids in the five/six-event cap census is connected,
so DGC makes the arm amplitude constant on a single orbit.  An invariant
contraction is therefore

\[
L_N(x)=\mu_N\sum_i x_i,
\qquad q_N=N\mu_N,
\]

and independent gluing imposes only $q_{mn}=q_mq_n$.  The exact log-linear
system through multiplicity 36 has one free generator per prime.  On the monoid
generated by the observed counts 2 and 3, the exact nullity is two: $q_2,q_3$
remain free.  Strong positivity does not reduce this family.

Three familiar contractions are therefore inequivalent additional principles:
Morita/presentation invariance gives $q_N=1$, invariant-ray isometry gives
$q_N=\sqrt N$, and counting additivity gives $q_N=N$.  All glue and remain
positive.  Only the first is cap covariant.

Indeed every pair $(N_C,N_V)\in\{1,2,3\}^2$ occurs.  Cap covariance therefore
forces $q_2=q_3=1$ exactly, not merely within the power family $N^\alpha$.
Thus a genuine amplitude-level Morita gauge principle would derive the local
measurement.  DGC, gluing, and positivity alone do not: using cap covariance to
choose Morita weight without independently justifying presentation invariance
would assume the desired interpretation.

The foundational question has consequently narrowed again.  The next gate is
whether an unlabeled Morita amplitude cylinder can preserve parent normalization,
CSG/Bell transition ratios, two-birth composition, and strong positivity.  That
tests whether unlabeled CST ontology really supplies the missing gauge axiom or
whether standard sequential path counting favors the terminal-boundary reading.

## Unlabeled amplitude-cylinder classification

The Morita compatibility gate has now been completed on every naturally
labelled causet through five events: $(1,1,2,7,40,357)$ labelled states and
$(1,1,2,5,16,63)$ unlabeled classes.  The fine labelled CSG square-root map is
an isometry to $2.22\times10^{-16}$, while the unlabeled stochastic cylinder
normalizes and composes to $1.11\times10^{-16}$.

Standard orbit normalization selects $q_N=\sqrt N$.  It reproduces the CSG
probability columns to $5.55\times10^{-17}$, and the corresponding normalized
orbit contractions compose through every tested depth.  They are not isometric:
the maximum residual is 0.6162 and as much as $2/3$ of the norm enters the
discarded provenance sector.  More importantly for the interpretation gate,
this is the same square-root weighting whose bond-cap diameter is 0.7049.

The actual Morita weight $q_N=1$ has the complementary behavior.  Its bond cap
is positive and covariant to $4.68\times10^{-16}$, but its growth columns fail
normalization by as much as 0.6701 and quotienting after each birth disagrees
with quotienting once at the final causet by 0.5392.  Parent-dependent
normalization preserves representative within-parent ratios, but changes the
CSG probabilities by 0.3184 and breaks DGC from three events onward, reaching a
relative residual 1.4287.

Nothing is wrong with the fine dynamics.  Retaining the incoming parent-stem
class $([D],[C])$ restores the one-step isometry to
$6.66\times10^{-16}$.  The obstruction is exactly the attempt to coherently
erase provenance while also treating that erasure as ordinary normalized
growth.

Therefore standard CSG currently favors the distinguished-cap/boundary reading:
Morita contraction is a valid boundary operation, not a derived causet-only
Markov law at every reconvergence.  One principled rescue remains.  A genuine
groupoid convolution should insert inverse cardinality/stabilizer weights when
composing correspondences.  If one coupling-independent positive intermediate
weight makes direct and staged Morita quotients agree, the local reading becomes
categorical rather than ad hoc; if no such weight exists, the terminal reading
is structurally fixed for this model.

## Categorical Morita-convolution no-go

The last object-local rescue has now failed analytically.  From the one-event
causet, the pure three-antichain channel forces weight $w_A=1$ on the
two-antichain intermediate, and the pure three-chain channel forces $w_C=1$
on the two-chain.  The one-link-plus-isolated final causet has one refoliation
through each intermediate, while direct Morita contraction counts the complete
history once.  Functoriality therefore requires $w_A+w_C=1$.  The complete
system is

\[
w_A=1,\qquad w_C=1,\qquad w_A+w_C=1,
\]

an exact $1+1=1$ contradiction independent of the coupling law.

The full census confirms the obstruction.  Universal signed least-squares
residuals at intermediate sizes 2, 3, and 4 are 0.2114, 0.1664, and 0.1716;
each design has full column rank.  Per-family intermediate weights fail,
source-dependent but coupling-independent weights fail, and labelling or
automorphism cardinality candidates fail.  Direct history kernels remain DGC
and relabelling invariant to $5.56\times10^{-17}$.

The reason is structural.  Refoliation relates whole histories passing through
different intermediate causets; it is a 2-morphism between factorizations, not
an automorphism of either intermediate object.  An object-local Markov measure
cannot identify the channels before learning that they reconverge.  An
endpoint-dependent split can, but is precisely a boundary/history rule.

The stop rule is therefore reached for automatic local coherent erasure in
standard CSG.  The minimal retained architecture is decorated CSG bulk with
incidence and provenance, followed by a Morita quotient and positive bond-two
instrument on a completed observer/region boundary.  “Final” denotes the
boundary of the completed comparison region, not necessarily the end of the
universe.  A genuinely local alternative would have to promote provenance and
refoliation 2-morphisms to higher-categorical physical state; that is a new
non-Markov theory.

## Completed-region decoherence functional

The surviving pieces have now been assembled into one finite operational
model.  For every durable record $h\in\mathbb Z_3^2$, a two-component carrier
$c_h$ weights the retained chain/V provenance alternatives.  If $E$ is the
positive bond-two cap effect, the boundary outcomes define

\[
D_{\rm yes}(h)=\operatorname{diag}(c_h)^*E\operatorname{diag}(c_h),
\qquad
D_{\rm no}(h)=\operatorname{diag}(c_h)^*(I-E)\operatorname{diag}(c_h).
\]

Their sum is exactly $\operatorname{diag}(|c_h|^2)$.  Conditioned outcomes
therefore have genuine chain/V interference, of magnitude 0.3946--0.4312 in
the tested families, while forgetting the outcome cancels the off-diagonal
terms exactly and restores the classical decorated-CSG diagonal.

The exhaustive five/six-event cap census contains 60 cap-family and 540
cap-family-record instances.  Strong positivity and normalization pass to
$3.4\times10^{-16}$, cap-shape covariance to $4.7\times10^{-16}$, neutral
region enlargement and disjoint exterior pullback to $2.8\times10^{-17}$,
and DGC to $1.4\times10^{-17}$.  The whole-history Morita contraction is
bounded with norm at most one.  Record covariance is exact in the census.

This is a positive result, but its logical weight must be stated carefully.
Positivity and unread recovery follow algebraically from $0\le E\le I$ and
using the complementary outcome; they are not a derivation of the instrument.
What the census establishes is simultaneous compatibility with the already
certified CST, record, cap, enlargement, and exterior structures.  The result
is a finite CST-based quantum toy model, not yet a continuum theory or a
derivation of gravity.

The interpretation is now coherent: fine append-only bulk growth remains
classical/stochastic with durable incidence and provenance records; a completed
observer or comparison region supplies a physical boundary at which histories
can be contracted and conditioned.  “Completed” need not mean the end of the
universe.  It means that the physical comparison event is present.  Automatic
erasure at every reconvergence remains excluded.

## Two-region operational composition

The first composition gate passes after making its one new axiom explicit.
A cap effect fixes probabilities but not post-outcome state update.  Requiring
a recorded result to be durable under neutral future extension selects the
Lüders instrument in the certified rank-one sector, up to irrelevant outcome
phases.

Every cap effect is projective to $1.1\times10^{-16}$ and neutral extension
returns the same effect to $2.2\times10^{-16}$.  Across 540 nested record
instances, opposite successive outcomes therefore have probability at most
$3.3\times10^{-16}$.  Both one-region marginals, direct/staged reads, and
reversed order agree within $5.6\times10^{-16}$; forgetting both results
restores the classical diagonal within $7.8\times10^{-16}$.

The state-update axiom is load-bearing.  A reset instrument with exactly the
same one-region effects flips the carrier ray.  It passes the effect check to
$4.4\times10^{-16}$ but makes a neutral second read disagree with the first
with probability essentially one, and changes a direct marginal by 0.4312.
Single-region positivity therefore did not predetermine the composition pass.

The disjoint gate covers every cap through its certified family representative
and all 81 record pairs, for 4,860 instances.  Joint kernels are positive and
normalized to roundoff, one-region marginals are recovered to
$1.1\times10^{-16}$, and spacelike order independence is exact.  A shared
durable record creates only small common-cause correlation:
$1.25\times10^{-5}$--$9.12\times10^{-3}$ bits.  Conditional factorization and
independent-record controls pass to roundoff, so this is not a Bell or quantum
entanglement claim.

The finite operational architecture is consequently composable for neutral
nested reads and disjoint observers.  What remains underived is propagation
between genuinely different boundaries.  The next carrier map must come from
ordinary intervening decorated growth, not from inserting an arbitrary qubit
unitary or reset channel.

## Non-neutral inter-boundary transfer

The standard-CSG transfer gate is consistent but dynamically trivial.  Once
the chain and V provenance arms have reconverged to the same causet $X$, a
legal birth reads only $(X,P)$, where $P$ is its precursor ideal.  The minimal
positive square-root lift therefore acts on the retained two-state fibre as

\[
K_P=\sqrt{p(P\mid X)}I_2.
\]

All 11 legal births of the minimal five-event parent, including nine
non-neutral ones, and all 700 two-birth family paths were checked.  The
instrument is CPTP to $2.2\times10^{-16}$, its Choi matrix is positive, its
unread action is identity to $1.1\times10^{-16}$, and direct/staged cylinders
agree to $5.6\times10^{-17}$.  Cap drift, completion DGC, and marked-endpoint
DGC are all below $2.3\times10^{-16}$.  Every one/two-step carrier operator
has exactly zero non-scalar component.

Non-neutral growth can still create structure: the parent Hasse cycle rank is
zero and some children have rank one.  But old edges and all nine retained
record blocks persist, and standard CSG supplies no coupling from the new
structure to the old provenance carrier.

Nor do CSG probabilities and DGC uniquely select the identity lift.  The
intrinsic control

\[
\widetilde K_P=\sqrt{p(P\mid X)}
\operatorname{diag}(1,\omega^{|P|+2m(P)})
\]

preserves every CSG effect, respects marked one/two-step DGC to
$3.1\times10^{-17}$, and composes, yet reduces coherence to 0.266--0.433.
It is an underdetermination witness, not proposed dynamics.  Any nontrivial
relative phase necessarily adds a law not contained in standard CSG.

The model is therefore, at present, a nontrivial quantum boundary theory over
a classical stochastic bulk.  This is a coherent finite theory, but not yet
derived quantum bulk dynamics.  The next search must classify all physically
read-local decorated Kraus laws rather than fit another preferred phase.

## Read-local Kraus tangent classification

That classification is now complete within the certified decorated Markov
state.  $GL(2,3)$ covariance reduces the Wilson record to the zero and nonzero
orbits, and the durable archive has two geometry classes.  Constant-total
normalization on the resulting four class totals has rank two and nullity two.
After quotienting the record-blind redistribution, exactly one physical
probability direction remains:

\[
(1,-1,-1,1).
\]

It is not merely infinitesimal.  At $\epsilon=\pm0.05,\pm0.10$, across all
four CSG families and all nine records, it has positive transition weights,
passes 6,912 DGC instances to $1.7\times10^{-18}$, passes 110,160 Bell
comparisons exactly, and remains compatible with the completed cap to
roundoff.  This is the one genuine local Wilson-record/geometry backreaction
coupling.

The coherent phase answer is zero.  The complete 17-birth independent-diamond
complex has

\[
(V,E,F)=(154,289,136),
\qquad
\operatorname{rank}\partial_1=153,
\qquad
\operatorname{rank}\partial_2=136.
\]

Hence closed phase cochains and endpoint coboundaries both have dimension 153,
so $H^1=0$.  The ranks agree over $\mathbb R$ and over
$\mathbb F_2,\mathbb F_3,\mathbb F_5$.  Every DGC-flat read-local scalar phase,
including the preceding gate's intrinsic phase control, is therefore a gauge
choice.  The result applies componentwise to linearized matrix phases; adding
an unavailable local qubit would not create cohomology, and in any case the
earlier carrier-genesis gate excluded that qubit under the same assumptions.

This is the stopping theorem for local Markov quantum-phase repairs.  The
current finite theory has a decorated stochastic bulk with one physical
backreaction contrast and a positive quantum completed-boundary functional.
It does not have derived coherent quantum bulk geometry.  Timelike processes,
non-Markov whole-history laws, and higher-categorical state are explicit escape
clauses because they change the hypotheses rather than evade the rank count.

## Finite boundary-quantum/classical-bulk dichotomy theorem

The accumulated gates have now been consolidated into a cross-ledger theorem
with eight independently certified lemmas.  Under standard CSG Markov growth,
durable state $(X,h,\mathcal A)$, register-aware Bell locality, independent-
birth DGC, constant-total response, no inserted future carrier, and a physical
completed-region comparison:

1. the decorated stochastic bulk is consistent;
2. exactly one record-sensitive probability contrast survives;
3. the complete local phase cohomology is zero;
4. the algebraic rank-two predictive carrier is not locally generated;
5. automatic local Morita erasure cannot normalize and compose;
6. standard inter-boundary CSG transport is identity and does not select a
   coherent lift;
7. a strongly positive completed-boundary decoherence functional exists; and
8. durable completed boundaries compose operationally.

The finite conclusion is therefore exact:

```text
bulk:
    decorated classical stochastic growth
    + one physical Wilson-record/geometry response coupling

completed boundary:
    normalized strongly positive quantum interference
    + classical recovery when the boundary outcome is unread

not derived:
    coherent read-local quantum bulk geometry
```

This sharpens the relation to the S&S obstruction.  Decorations and completed
history operations genuinely leave its order-only/fixed-local setting, and the
surviving contrast proves non-inert geometry response.  But violating a no-go
hypothesis is not itself quantum dynamics: within the remaining Markov-local
sector, every flat phase is gauge.

The theorem is explicitly finite.  It does not cover arbitrary causets,
timelike processes without a reversed diamond, non-Markov whole-history
measures, higher-categorical state, or the continuum.  Those are escape clauses,
not loopholes inside the rank calculation.

## Minimal non-Markov whole-history escape

The first explicit test of one escape clause passes as an existence result and
fails as a selection result.  Above the certified five-event completed future,
the complete two-birth census has 11 first births, 175 legal histories, 123
non-neutral histories, and 114 completed endpoint classes.  Real symmetric
zero-diagonal perturbations invariant under the available history symmetries
have 8,680 orbitals.  Exact recovery of the first-birth cylinder imposes rank
66, leaving an **8,614-dimensional** extension space.

A deterministic witness in this space gives two distinct kernels

\[
D_\pm=\operatorname{diag}(w)\pm\epsilon H
\]

for each of four CSG families.  Both signs are strongly positive, preserve the
exact fine-history CSG diagonal and first-cylinder marginal, pass symmetry,
normalization, exterior spectator, grade-2, and completed-cap checks, and have
nonzero cross-first-birth coherence.  The perturbation acts on 7,503
non-neutral witness pairs and changes the completed-endpoint kernel by norm
$2.07\times10^{-4}$.

This does not contradict the local stopping theorem.  The coherence is a
relation between whole histories, not a read-local Markov edge phase.  It can
cancel at the first-cylinder marginal and reappear under completed-endpoint
coarse graining.  Consequently the intermediate cylinder must be interpreted
as an unmeasured cut, not an irreversibly read classical archive.  Durable
causet events do not by themselves constitute a measurement of which complete
history occurred; an actual read must decohere the corresponding alternatives.

The large nullity is the main result.  Positivity, grade-2 additivity, product
spectators, and cap composition certify compatibility but do not select a
law.  The non-Markov route is therefore viable at finite depth but radically
underdetermined.

### Three-cylinder projective/refoliation result

The first nontrivial extension test also passes.  The complete three-birth
space contains 4,018 histories.  Both adjacent conditional independent-birth
swaps, together with the parent symmetries, generate a history action of order
12.  There is a fixed-diagonal strongly-positive \(D_3\) invariant under this
full action whose last-birth cylinder is nonclassical and whose first-birth
cylinder remains exactly classical.

This test required an important correction.  Arbitrary interior-birth deletion
is not a canonical CST cylinder map and was rejected.  Moreover, ordinary
last-birth projective extension is analytically automatic: any positive
\(D_2\) can be refined by distributing each parent Gram vector according to
the child probabilities and adding a zero-sum orthogonal noise simplex.  The
genuine constraint is covariance under refoliations that exchange the second
and third births.

That constraint does not kill the construction.  A 2,500-orbital invariant
sector has constraint rank 74, proving an extendible-family dimension of at
least **2,426**.  A separate target-guided sparse solve over 34,335 orbitals
reproduces the saved two-cylinder witness itself with maximum residual
$6.05\times10^{-13}$, exact DGC invariance, certified positivity for both signs
and all four CSG families, and a nonzero isomorphism-invariant eight-event
endpoint effect.

The non-Markov route is therefore projectively viable through the first new
refoliation level, but still dramatically underdetermined.  Repeating the same
finite-depth extension at four births is unlikely to distinguish dynamics from
generic global PSD freedom.

### Bounded predictive-memory precheck

The first compression test is positive.  Full decoherence-matrix rank was
rejected as a memory observable because even the classical diagonal has one
orthogonal record per history.  Instead, histories were grouped by their exact
current unlabeled causet, and third-birth actions were classified exactly under
the automorphism group of a canonical endpoint.  The resulting response tensor
has rows indexed by past-history pairs within one physical endpoint fiber and
columns indexed by physical future-action pairs.

There are 114 two-birth endpoints: 59 singleton fibers, 49 fibers of size two,
and six fibers of size three.  The automatic prefix lift has coherent response
rank one in every nontrivial fiber.  The exact refoliation-invariant extension
has rank one in 30 size-two fibers, rank two in 19 size-two fibers, and rank
three in all six size-three fibers.  Its full operator-Schmidt rank is at most
three for both signs and all four CSG families, with positive coarse response
kernels.

Thus the visible causet alone is not predictively sufficient, but the tested
latent response fits linearly in one qubit: a qubit operator space has dimension
four.  This is genuine compression relative to the history fibers, and it is
the first indication that the whole-history law might admit small internal
memory.

This is not the locally generated qubit excluded by the earlier carrier-genesis
gate.  It compresses non-Markov distinctions between whole histories that have
merged to the same public causet, so it changes that gate's Markov-local
hypothesis.  Whether this latent compression has a causal operational
realization is precisely the remaining CP-instrument question.

The result is a precheck, not yet a dynamics.  Operator-Schmidt rank does not
guarantee that the factors form a completely-positive trace-preserving
instrument, and only one cylinder cut has been tested.  The rank also belongs
to the selected minimum-norm exact extension, not the minimum over the entire
projective family.

### CP/separability correction

The physicality gate reverses the quantum reading of that compression.  The
ordinary instrument condition was first separated from projective
coarse-graining: an unmeasured history cut sums both future action indices,
whereas a physical read retains only equal indices.  Kraus completeness alone
is therefore not the CST cylinder equation.

All 440 exact endpoint-fiber kernels (55 fibers, two signs, four CSG families)
are positive, have zero negativity, and are invariant under left partial
transpose to $1.55\times10^{-18}$.  Of these, 392 have operator-Schmidt rank at
most two and 48 lie in $\mathcal M_3\otimes\mathcal M_n$ with rank three and
left-PT invariance.  The applicable low-rank theorems certify every instance
as separable.  A DGC-covariant entanglement-breaking realization therefore
exists by symmetrizing a separable ensemble over the finite refoliation group.

Thus the qubit-sized bond is only linear capacity.  The selected extension
does not require a carried quantum bit; classical latent memory plus local
coherent preparation suffices.  This leaves the completed-boundary quantum
functional untouched but removes the claimed quantum bulk-memory mechanism
for this witness.

### NPT-nullspace gate: boundary locking

The follow-up distinguishes witness-specific separability from a broader
finite-depth obstruction.  Exact action-preserving refoliation symmetry induces
the full parent permutation group on all 49 size-two endpoint fibers, forcing
left-partial-transpose invariance there.  Only the six size-three fibers remain
eligible for NPT behavior; each retains identity plus reversal rather than the
full symmetric group.

Inside the deterministic 2,500-orbital invariant sector, the cylinder and
first-cylinder constraints have rank 74 and leave a nullity lower bound of
2,426.  Of 353 initial null directions, 73 have a genuinely PT-odd endpoint
response.  Nevertheless, none becomes NPT before the full $D_3$ loses its
certified positivity.  Perron/Collatz balancing and 72 deterministic local
refinements reduce the best rigorous threshold ratio to
$\epsilon_{\mathrm{NPT}}/\epsilon_{\mathrm{PSD}}=1.026474$.  A sign-specific
Lanczos diagnostic reaches $1.003770$ but remains above one: the global PSD
boundary is encountered first.

This is stronger than saying that the original witness happened to be
separable.  Quantum directions exist algebraically, but in the tested
fixed-diagonal three-cylinder sector they appear locked to the boundary of the
positive decoherence cone.  It is not yet a theorem over the full 2,426-
dimensional nullspace or the full orbital space.  The appropriate next gate is
therefore an analytical positivity-preserver test on the six exceptional
fibers, not a larger undirected scan.

### Positive-map counterexample: the classical diagonal is load-bearing

The analytical test falsifies the unrestricted positivity-preserver
conjecture.  Start from a vector supported on only two three-birth histories,
with equal coefficients, and average its rank-one Gram kernel over the complete
12-element refoliation group.  The resulting $D_3$ is PSD and DGC invariant by
construction.  Its two- and one-cylinder coarse-grainings are congruences and
are therefore PSD and exactly projectively consistent.

On the exceptional endpoint fiber $(66,67,112)$, the normalized kernel has the
only active block

$$
K=\frac1{24}
\begin{pmatrix}
1&1&0\\
1&2&1\\
0&1&1
\end{pmatrix},
$$

which is a positive Gram matrix.  Partial transpose moves its two coherences
onto a disjoint zero-diagonal block

$$
K^\Gamma_{\rm NPT}=\frac1{24}
\begin{pmatrix}
0&1&0\\
1&0&1\\
0&1&0
\end{pmatrix},
$$

whose minimum eigenvalue is exactly $-\sqrt2/24$.  Thus endpoint partial
transpose is not positive on the full DGC-invariant, cylinder-consistent cone.
The preceding boundary locking cannot follow from refoliation and projective
consistency alone.

The counterexample changes the microscopic singleton diagonal.  Mixing it
continuously with the classical CSG diagonal shows that this need not be a
large change: for the percolation-1.4 family, NPT begins at quantum mixture
fraction $0.001151$, with global diagonal $L^1$ deformation $0.001725$.  The
selected endpoint has only $0.005342$ classical mass, so this is an existence
and mechanism result rather than evidence for a large macroscopic correction.

This isolates a load-bearing assumption: keeping every fine-history singleton
measure equal to its classical CSG probability prevents the quantum direction
from entering the positive cone.  Once that microscopic equality is relaxed,
strong positivity, DGC, and cylinder consistency already permit temporal
entanglement.  The narrowest next question is whether the fine diagonal can
move while the *coarse visible-causet diagonal* remains exactly CSG.  A pass
would preserve classical public growth statistics while allowing quantum
interference among hidden append histories.

### Coarse-diagonal quantum growth: exact public CSG, hidden NPT

That narrow gate passes.  The two-history Gram seed first requires an
off-diagonal refoliation orbital to cancel its visible D2, D1, and normalization
shifts.  There are 138 one-orbital exact corrections in the deterministic
sector.  Every single correction, and 685 affine mixtures between them, remains
exactly boundary-locked: $\epsilon_{\rm NPT}=\epsilon_{\rm PSD}$ to machine
precision.  The missing freedom is precisely the declared one—a fine-history
diagonal redistribution lying in the common nullspace of both public cylinder
diagonals.

Adding the targeted DGC-invariant diagonal-null direction opens a strict
positive/NPT interval for all four CSG families while preserving

$$
\operatorname{diag}D_2=p^{\rm CSG}_2,
\qquad
\operatorname{diag}D_1=p^{\rm CSG}_1
$$

to residuals $3.60\times10^{-16}$ and $6.27\times10^{-16}$, respectively.
The normalization residual is $2.14\times10^{-15}$ and DGC residual is exactly
zero.  The threshold ratios are

$$
\frac{\epsilon_{\rm NPT}}{\epsilon_{\rm PSD}}
=0.9442,\ 0.1425,\ 0.2841,\ 0.4051
$$

for percolation parameters $0.2,0.7,1.4$ and the generic-positive family.  The
global whitened perturbation decomposes into six $3\times3$ connected blocks
plus isolated diagonal entries, so these PSD thresholds come from direct block
spectra rather than a sufficient norm bound.  At the chosen percolation-1.4
point the endpoint PT eigenvalue is $-4.76\times10^{-6}$, the global whitened
minimum remains $0.467$, and the hidden fine-diagonal $L^1$ deformation is only
$5.11\times10^{-4}$.

This realizes the precise database-log intuition without identifying causal-set
elements with database operations.  The public causet and its CSG probability
law remain unchanged; what interferes are alternative append histories—the
hidden log paths—that lead to the same public causet.  Classical visible growth
and genuinely quantum predictive memory are therefore compatible at three
cylinders.

The result is still finite-depth and existential.  It does not select the
diagonal-null direction dynamically, show a continuum limit, or prove that the
kernel extends indefinitely.  Four-cylinder projective extension with the same
public-diagonal invariants is now the load-bearing durability gate.

### Four-cylinder durability: linear pass, positive-covariant gate open

The complete four-birth census has 132,283 histories and 21,595 relative
endpoint orbits.  Exact enlarged DGC is imposed by the three adjacent-swap
generators on local history-pair orbits; closing them as one global permutation
group is both unnecessary and combinatorially misleading because dependency
sectors realize different swap relations.

An exact public-null projective lift of the three-cylinder perturbation exists.
Using 96,234 invariant orbitals, the sparse solve recovers (H_3) with maximum
residual (2.91\times10^{-13}), while the new endpoint probability and DGC
residuals are exactly zero.  This proves linear projective durability.

The minimum-Euclidean exact lift is not strongly positive at the inherited NPT
scale.  For percolation-0.7 its balanced certified threshold ratio is 13.699;
a sign-specific 240-step Lanczos diagnostic gives 12.033.  Both place (D_4)
PSD loss well before the (D_3) endpoint becomes NPT.

The opposite canonical construction exposes the tradeoff.  The conditional
lift (H_4=L H_3L^\mathsf{T}), with (L_{a|h}=p(a|h)), has exact cylinder
recovery and preserves the full nonzero whitened spectrum, hence the favorable
(D_3) ratio 0.1425.  But it fails enlarged DGC by
(9.87\times10^{-4}) and changes a new public endpoint probability by as much
as (5.90\times10^{-3}).

Thus four-cylinder durability is neither disproved nor established.  The
remaining problem is precise: minimize the adverse whitened eigenvalue over
the affine cone of DGC-invariant, endpoint-null lifts with cylinder image
(H_3).  This is a constrained operator-extension/SDP problem.  The outcome
will decide whether the hidden quantum log memory is a genuine growth law or a
three-cylinder phenomenon.

### Conditional-reference D4 primal: feasible, but still outside positivity

The first targeted primal construction starts from the conditional lift
$H_4=L H_3L^\mathsf{T}$, which has the desired spectrum but violates enlarged
DGC and new endpoint nullity, and searches toward it within the exact sparse
DGC/public-null affine sector.  Pair-orbit coefficients are weighted by the
CSG-whitened Frobenius metric.  Because that weighted solve is ill-conditioned,
it reached its 6000-iteration cap; a separate unweighted 4359-iteration polish
then restored exact feasibility.  Accordingly this is an admissible
conditional-reference primal, not a certified nearest point.

The polished lift recovers $H_3$ with maximum residual
$3.18\times10^{-15}$; its D4 public-endpoint and generator-covariance
residuals are exactly zero.  The sign-specific Lanczos calculation is fully
converged at the reported edge of the spectrum, with
$\lambda_{\min}=-4557.7445$.  For percolation $0.7$ this gives
$\epsilon_{\rm PSD}=2.1941\times10^{-4}$ and threshold ratio
$\epsilon_{\rm NPT}/\epsilon_{\rm PSD}=8.3729$.  That is a 30.4% improvement
over the minimum-Euclidean lift's diagnostic ratio $12.0331$, but remains far
from the required ratio below one.

This scoped negative result is informative: closeness to the
spectrum-preserving conditional lift in a global quadratic norm does not
control its most adverse direction.  It does not establish a D4 no-go, because
neither the Frobenius projection nor the adverse-eigenvalue problem has been
globally optimized over the full affine sector.  The next useful calculation
must target the extremal eigenvector itself (or produce a dual lower bound),
not try another generic norm-minimizing lift.

The minimal direct follow-up optimizes that eigenvalue on the exact affine line
joining the minimum-Euclidean and conditional-reference feasible lifts.
Because the minimum eigenvalue of an affine Hermitian family is concave, this
one-dimensional problem has a controlled global maximum.  It occurs at
$\alpha=1.44893034$, where $\lambda_{\min}=-4272.43427$ and the threshold
ratio is $7.848736$.  Exact cylinder recovery is inherited with conservative
residual bound $1.35\times10^{-13}$, while DGC and endpoint-null residuals
remain zero.  This improves the original ratio by 34.8%, but the entire line
still misses the required threshold by nearly a factor of eight.  The next
step cannot be further interpolation among these canonical lifts; it requires
a new nullspace direction selected by the adverse eigenvector or an SDP dual
certificate.

### Projective-intertwiner applicability: certified cocycle does not transfer

The proposed alternative—dress the conditional lift with the previously
certified support interchanger/associator and then use Schur multiplicities—
fails its analytical applicability gate.  The present non-Markov cylinder
model starts from the five-event completed chain/V carrier.  Its Hasse graph
has four edges, width two, no three-element antichain, and trivial
automorphism group.  The support-cocycle carrier has six Hasse edges, width
three, a distinguished three-middle antichain, and automorphism group (S_3).
An exhaustive five-vertex comparison finds zero carrier isomorphisms.

The mismatch is not repaired by going to four births.  Of the 132,283 D4
histories, 14,641 have four pairwise-independent newborns, but their records
still contain only precursor ideals.  They do not carry the intrinsic
(F,P,Q,R) support types, (mathbb Z_3) support charge, or orientation sector
on which the certified cocycle is defined.  Assigning those labels would be a
new decoration and support-frame choice, not a consequence of the current
model.  Consequently projective actions (U_3,U_4) are not induced, and a
Schur census would classify assumed representation data rather than derive it.

There is also a direct cylinder obstruction.  If (q_{a|h}>0) are the
conditional probabilities, a phase-dressed spectrum-preserving lift has

\[
H_{4;(h,a),(k,b)}=q_{a|h}q_{b|k}
e^{i(\phi_{a,h}-\phi_{b,k})}H_{3;h,k}.
\]

Its coherent cylinder image multiplies (H_{3;h,k}) by
(s_h\bar s_k), where
(s_h=\sum_aq_{a|h}e^{i\phi_{a,h}}).  The triangle inequality gives
(|s_h|\le1), with equality only when all positive-weight phases in a child
fiber agree.  Exact recovery on the connected H3 support then makes the
remaining parent rephasing trivial.  Thus unit-modulus phases do not cancel
under this cylinder map; they would cancel under a partial trace, which is a
different coarse-graining law.

The representation-theoretic route remains legitimate only for an explicitly
extended decorated model.  Such a model must first define a canonical
support/register functor on these histories and specify whether that register
is retained or traced during cylinder coarse-graining.  Until then, neither
phase dressing nor projective Schur counting is an available repair of the D4
positivity obstruction.

### Support-carrier record tower: the cylinder exposes an inter-object gap

The proposed rebuild on the associator's own (F,P,Q,R) carrier has now been
tested at its first analytical cylinder.  The four incomparable births have 24
natural orders, all ending at the same certified four-birth object.  Deleting
the last birth is a bijection onto 24 three-birth prefixes.  The prefixes form
four marked sectors of size six; after the carrier's (S_3) quotient they
still form two nonisomorphic causal shapes: the six prefixes containing three
partial tops and the eighteen containing one full plus two partial tops.

A rank-one phase-dressed D4 congruence with nonzero amplitudes therefore pulls
back to a D3 kernel with a nonzero entry between every pair of prefixes.  In
the uniform normalized test, all 216 ordered cross-nonisomorphic-shape entries
have magnitude (1/24), and removing them changes the kernel by Frobenius norm
(sqrt{3/8}=0.612372).  This conclusion is independent of the unit phases:
the cylinder fiber contains one history, so destructive phase cancellation is
impossible.

The retained-record fork is exact.  Dephasing by the parent-shape record gives
a PSD rank-two D4 kernel and removes the cross-shape D3 terms exactly;
dephasing by the marked last-birth record gives rank four and four exact D3
blocks.  But either policy promotes information about the natural growth route
to a durable record not intrinsic to the final four-birth causet.  Retaining
the complete outcome trajectory produces a rank-24 diagonal history kernel,
with zero off-diagonal coherence and no phase sensitivity.

Thus the decorated record does not automatically rescue the cylinder tower.
The coherent branch requires a physical comparison map between distinct D3
objects; the orthogonal-record branch is consistent but erases the desired
history interference as more of the trajectory is retained.  The support
associator continues to compare legal orders of one final object exactly, but
it does not supply inter-object morphisms across a cylinder cut.  The missing
datum is the same boundary/coarse-graining functor already isolated by the
operational geometry-interference gate: it must say which buried geometric
differences are screened, which append facts are broadcast, and how the
physical inner product compares the surviving fillings.

### Minimal boundary comparison: existence without selection

The first direct classification of that missing comparison map has now been
performed in the reduction most favorable to uniqueness.  Give each of the
two nonisomorphic D3 support shapes only the common irreducible qutrit already
forced by the support cocycle.  The qutrit Weyl commutant is scalar, but the
incoming boundary contains two equivalent copies.  The complete covariant
intertwiner space therefore has complex dimension two, with exact normal form

\[
Q=[aI_3,\,bI_3].
\]

Coisometry imposes $|a|^2+|b|^2=1$.  The 6:18 cylinder multiplicities fix
$|a|=1/2$ and $|b|=\sqrt3/2$, but they leave their relative $U(1)$ phase.
This modulus survives projective qutrit covariance, positivity, completion by
an orthogonal outcome, a neutral spectator, and reflection (which merely sends
$\phi\mapsto-\phi$).  It is not gauge: on a coherent shape control the selected
boundary probability ranges from $1/4$ to $1$.  The phases $0,2\pi/3,4\pi/3$
give respectively $1,7/16,7/16$.

The stronger equation $Q|w\rangle=|\mathrm{boundary}\rangle$ selects
$\phi=0$, but it is not implied by the record or metric data.  It is precisely
a filling-independence/evaluation axiom, or equivalently the choice of a
positive coherent boundary state.  Thus the fusion/TV arm identifies the right
kind of missing object and can calibrate it, but its evaluation cannot yet be
claimed as a CST derivation.

This is a lower-level obstruction, not a classification of every raw support
map.  The actual D3 carriers have dimensions 24 and 36 and the D4 carrier has
dimension 72; the present support package supplies no rectangular append
isometries between them.  Those maps could add constraints, but inventing them
for this gate would merely relocate the missing boundary datum.

### Cross-context composition pins the boundary comparison phase

The apparent $U(1)$ freedom above is a single-context freedom, not yet a new
physical parameter.  Resolve the 6:18 split into its four marked missing-birth
sectors $F,P,Q,R$, each of size six, and require one normalized comparison law
on every binary aggregation.  If $z=e^{-i\phi}$, the two three-block growth
routes have multiplicity coefficients proportional to

\[
(1,z,z)\qquad\hbox{and}\qquad(1,z,z^2).
\]

Projective equality fixes the common output phase from the first component and
then gives $z=z^2$.  Since $|z|=1$, the only solution is $z=1$, or
$\phi=0\pmod{2\pi}$.  A common output unitary or scalar associator cannot
repair a nonzero phase; the first block fixes it as well.  A branch-dependent
repair would be new inter-object comparison data.

The exhaustive control checks all 120 permutations and planar binary trees of
the four sectors.  At phase zero the maximum projective cross-context residual
is $2.54\times10^{-16}$ and every $Q$--growth composition square closes
exactly.  The phases $2\pi/3,4\pi/3,\pi$ fail by order one.  Unequal positive
sector weights $(1,2,3,5)$ give the same verdict, so the pinning is caused by
additivity and naturality rather than the equal counts.

Within the minimal no-record coisometric branch this constructs the evaluation
map.  The normalized positive 24-history vector descends first to
$(1/2,1/2,1/2,1/2)$ on the marked sectors and then to

\[
Q=[(1/2)I_3,(\sqrt3/2)I_3]
\]

on the two shape sectors.  Its Gram kernel is rank-one positive, is fixed by
the multiplicity reflection, and has a positive reflected quadratic form.
More generally, positive history weights give
$\Omega_h=\sqrt{p_h/\sum_kp_k}$; additivity makes the comparison compose.

Reflection positivity does not, however, select maximal coherence by itself.
For the same fixed diagonal weights,

\[
K_t=(1-t)\operatorname{diag}(p)+t|\sqrt p\rangle\langle\sqrt p|,
\qquad 0\le t\le1,
\]

is an entire reflection-invariant positive segment.  The $t=1$ endpoint is
selected only after choosing the minimal no-record coisometric branch; $t=0$
is the retained-record state.  The cross-context gate therefore removes the
relative phase as new physics but does not erase the remaining global choice
of growth weights and coherent-versus-recorded completion.  If later laws do
not fix that choice, *that* is the honest discrete Hartle--Hawking datum.

### Raw-carrier lift: the append law requires the newborn payload

The phase-zero comparison has now been lifted from the common-qutrit reduction
to the full support carrier

\[
M_3(A)\otimes M_3(F)\otimes M_2(P)\otimes M_2(Q)\otimes M_2(R),
\qquad \dim=72.
\]

A fixed pure insertion does not define the fundamental raw map.  Neutral-label
insertion respects every nontrivial associator generator exactly but fails the
affine causal actions with residual one.  Uniform cone insertion respects the
causal actions after closing the top-swap orbit, but fails the associator with
residual approximately $0.399$.  The conditioned four-sector versions also
fail the $A\leftrightarrow F$ provenance test because the missing-$A$ sector is
absent.  Their frame-normalized accessible ranks are 66; adding that sector
raises a fixed-state lift only to rank 68.

The obstruction disappears when a birth is represented correctly.  Do not
preselect its carrier value: include the bounded newborn label in the append
domain.  For each missing birth, parent carrier times newborn label is then a
full 72-dimensional copy of the child carrier.  Closing the five-sector orbit
$(A,F,P,Q,R)$ gives a tight raw comparison

\[
Q_{\rm raw}:\mathbb C^{360}\longrightarrow\mathbb C^{72}.
\]

It is an exact coisometry.  Its residual is zero for the middle rotation,
middle reflection, full-top swap, and all six generators of the two conjugate
nontrivial associators.  Conditioning its newborn register on either the
neutral or cone state recovers the already selected reduced map

\[
Q=[(1/2)I_3,(\sqrt3/2)I_3]
\]

to numerical residual below $4\times10^{-16}$.

This resolves the law/state confusion.  The append law accepts a finite event
payload and is fully covariant; neutral, cone, or mixed choices are states on
that register.  In the database-log analogy, an event is therefore closer to
a typed append with a bounded payload than to a directly observed spacetime
point.  No unbounded trajectory archive is required.

The coherent-versus-recorded family survives the raw lift.  For

\[
E_t=(1-t)E_{\rm recorded}+tE_{\rm coherent},\qquad0\le t\le1,
\]

the controls $t=0,1/2,1$ are all positive and commute exactly with every
tested causal and associator action.  Their ranks are respectively
$360,360,72$.  Composition and covariance thus select the raw law but not the
global state.  The remaining freedom has exactly the expected cosmological
form rather than being an unfixed local coupling.

### Exact durability: the cylinder preserves the global state coordinate

The deferred durability question has now been answered on the correct
carrier.  The old 132,283-history chain/V D4 harness remains inapplicable: its
carrier was proved nonisomorphic to the F/P/Q/R support carrier.  The relevant
cylinder is normalized restriction of the five-sector raw object to each of
its four-sector faces, followed by the two possible routes to every
three-sector face.

In branch gauge, for $n$ available sectors and uniform weights the raw state
effect is

\[
E_t^{(n)}={1-t\over n}I_n\otimes I_{72}
 +t|\Omega_n\rangle\langle\Omega_n|\otimes I_{72}.
\]

Its two eigenvalues are

\[
\lambda_\parallel={1+(n-1)t\over n}quad(\text{multiplicity }72),
\qquad
\lambda_\perp={1-t\over n}quad(\text{multiplicity }72(n-1)).
\]

Thus $t=\lambda_\parallel-\lambda_\perp$ is a basis-independent spectral
observable.  Restricting to any $m$ sectors and dividing by their retained
mass $m/n$ gives exactly $E_t^{(m)}$.  The finite audit confirms this for
$t=0,1/4,1/2,3/4,1$, all five one-step faces, all ten three-sector targets,
and both restriction orders for every target.  Maximum path residual is zero;
the largest displayed normalization residual is at roundoff.  Unequal weights
$(1,2,3,5,7)$ pass the same test.

The all-stage positivity intersection is also exact.  At fixed $n$, negative
correlation down to $t=-1/(n-1)$ is possible, but requiring extension through
arbitrarily many sectors leaves precisely

\[
0\le t\le1.
\]

For example, $t=-0.1$ first fails at $n=12$, while $t=1.1$ fails already at
$n=2$.  Hence the previously identified segment is the complete all-stage
exchangeable cone, not an artifact of three sample points.

This exactly classifies one part of the state/law separation.  The resolved
newborn $Q_{\rm raw}$ is the compositional law.  Cylinder consistency preserves
$t$ exactly and cannot select the recorded endpoint, the coherent endpoint,
or any mixed interior state.  This parameter is therefore a durable global
state coordinate—a discrete Hartle--Hawking datum—not a free local coupling.
It does not by itself imply that every other law or state coordinate has been
selected; the positive-history classification below addresses that separate
question.

### Positive-history weights: derived branches, unselected laws and states

The positive-history gate separates three objects that were previously denoted
too loosely by $p_h$.

First, weights of natural orders conditional on one fixed final causet are
forced.  The adjacent-swap graph of the five births $(A,F,P,Q,R)$ has 120
vertices and constraint rank 119; the conditioned $(F,P,Q,R)$ graph has 24
vertices and rank 23.  Discrete general covariance therefore leaves one
normalized weight, respectively $1/120$ and $1/24$.  Counting the possible
last births gives five raw sectors of weight $1/5$, four conditioned sectors
of weight $1/4$, and the reduced shape weights $1/4,3/4$.  Hence the entries
$1/2,\sqrt3/2$ of $Q$ are derived square roots of history multiplicities.

Second, this conditional uniqueness does not select the CSG growth law.  The
full and partial supports here have weights

\[
 \lambda(4,3)=t_3+t_4,
 \qquad
 \lambda(3,2)=t_2+t_3.
\]

Every order of the completed object has the same numerator
$(t_3+t_4)^2(t_2+t_3)^3$, so its conditional distribution is uniform for any
admissible sequence.  But positive transitive-percolation laws $t_k=x^k$
give full/partial ratio $x$, proving that Bell causality and covariance retain
local coupling freedom.  Constant-total decorated response-kernel orbit
values remain local law data for the same reason.

Third, causal covariance does not select a unique positive newborn
preparation.  The three certified affine causal actions divide the 72-point
carrier into eight orbits of sizes

\[
6,6,6,6,12,12,12,12.
\]

The carrier has only the zero translation stabilizer, so these affine lifts
are unique.  Positive diagonal invariant states form a seven-dimensional
normalized simplex; an explicit unequal-orbit control commutes with every
action exactly.  This is bounded payload-state freedom, not an independent
coupling for each history.  General quantum density states lie beyond this
diagonal classification.

The corrected conclusion is therefore precise.  Once a CSG coupling sequence,
decorated response rule, and payload preparation are fixed, the probabilities
of individual histories are products of transitions rather than new free
parameters.  The comparison law, relative phase, branch multiplicities, and
the durability of $K_t$ are derived.  The current axioms nevertheless retain
the CSG/response law family, bounded payload-state moduli, and the global
$K_t$ coordinate.  The phrase "one free cosmological state" would currently
be too strong.

### Cosmic renormalization: functional attraction without constant selection

The established post-induced CSG transformation

\[
(M^Nt)_k=\sum_{\ell=0}^N {N\choose\ell}t_{k+\ell}
\]

has now been applied directly to the surviving support ratio.  For a
transitive-percolation ray $t_k=s^k$, it gives

\[
(M^Nt)_k=(1+s)^N s^k,
\]

so every $s$ is fixed projectively.  Exact controls at four distinct rates and
four post sizes have zero residual; the full/partial support ratio remains
exactly $s$.  The map has selector rank zero on this fixed line.

It nevertheless has a genuine basin of functional-form attraction.  For a
finite positive mixture $t_k=\sum_a w_as_a^k$, the normalized weights become

\[
w_a(N)={w_a(1+s_a)^N\over\sum_b w_b(1+s_b)^N}.
\]

Thus every component below the largest existing rate is exponentially
suppressed.  Distinct mixtures with the same largest rate converge to the same
ray, while mixtures with different largest rates converge to different rays.
An allowed positive alternating perturbation is also erased exponentially.
This is universality of functional form, not selection of a numerical
coupling.

Nor is the basin the full positive CSG cone.  The admissible sequence
$t_k=k!$ has an unbounded positive moment representation; its effective first
ratio grows from approximately $N$ at post size $N$, and its support ratio
diverges.  Hence no universal finite attractor exists without a tail condition
that would itself be additional input.

The ordinary post map supplies no decorated analogue.  Adding tree-like
ancestors below the support carrier adds one edge per vertex and leaves its
cycle rank seven; every old cycle extends by zero, so the canonical
spectator-natural action on the eight payload-orbit masses is the identity.
A decorated post with retained past-cycle memory would require a new
archive-to-payload channel not specified by CSG.

Cosmic renormalization therefore removes much microscopic CSG detail but
cannot eliminate the surviving rate, response values, payload state, or the
global $K_t$ coordinate.  Its role in this programme is now classified and
should not be revisited as a numerical selector.

### Extracted minimal model and its robust failure boundary

The accumulated architecture has now been written as the explicit
three-input family $\mathcal M(s,\mu,\tau)$.  It chooses a
transitive-percolation fixed ray $t_k=s^k$, the eight-orbit invariant positive
payload state $\mu$, the durable evaluation coordinate $\tau$, and zero
decoration-to-geometry backreaction.  The last choice is the smallest model
consistent with the rejected repeated Hesse/cycle forces; it is a definition,
not a claim that every decorated response is forbidden.

The generative law, edge-first incidence and relative-chain ledgers, resolved
append coisometry, cylinder state, physical read classes, and parameter ledger
are stated in `minimal_append_quantum_ledger_model.md`.  A robustness sweep
over six rates, three payload states, five evaluation states, uniform and
unequal branch weights, and every branch restriction confirms that DGC path
independence, $Q_{\rm raw}$ coisometry, positivity, cylinder durability, and
payload/geometry decoupling are parameter-independent to roundoff.

The same sweep makes the physical boundary stark.  Geometry ratios vary with
$s$, resolved payload reads vary with $\mu$, and history coherence varies with
$\tau$.  More decisively, every fixed $s>0$ has ordering fraction tending to
one.  The minimal model is therefore an internally coherent classical CST
geometry with a relational quantum process sector, but not a manifoldlike
quantum spacetime.

The endpoint-crossing construction has now been completed on the support
tower.  The correct alternatives are not inequivalent final boundary
conditions; they are histories containing nonisomorphic D3 causal shapes that
reconverge at one certified D4 physical boundary.  On the four marked sectors,

\[
E_{\rm yes}=Q_{\rm raw}^\dagger Q_{\rm raw},
\qquad E_{\rm no}=I-E_{\rm yes},
\qquad D_y=K_\tau\circ E_y^T.
\]

The Schur product theorem gives strong positivity.  Coarse-graining the marked
kernels to the one-full/three-partial shape partition gives

\[
D_{\rm yes}^{\rm shape}
={1\over16}\begin{pmatrix}1&3\tau\\3\tau&3+6\tau\end{pmatrix},
\quad
D_{\rm no}^{\rm shape}
={1\over16}\begin{pmatrix}3&-3\tau\\-3\tau&9-6\tau\end{pmatrix}.
\]

Their unread sum is exactly $\operatorname{diag}(1/4,3/4)$.  For every
$\tau>0$, the cross-nonisomorphic-shape entry is $3\tau/16$ and its
probability contribution is $3\tau/8$.  Outcome normalization and grade-2
additivity are exact; payload and disjoint-spectator pullbacks hold below
$5.6\times10^{-17}$; the inherited phase, growth-square, and face-durability
gates remain closed.

This is finite completed-region quantum causal geometry.  It does not alter
unread local CSG growth, compare different asymptotic boundary conditions, or
select the global state $\tau$.

Composition of several such caps is now classified on the five-sector tower.
Each omit-one-sector cap is a rank-one projector $P_x$; distinct face rays
overlap by $3/4$, and therefore

\[
 \|[P_x,P_y]\|={3\sqrt7\over16}.
\]

The sharp instruments repeat nondestructively on the same cap and commute
exactly on disjoint tensor factors.  Distinct overlapping sharp caps do not
possess an order-independent joint POVM with both sharp marginals.  Sequential
sharp use is still a valid ordered quantum experiment, but it is contextual:
the first cap disturbs the second.

Order-free joint measurement can be restored with

\[
 A_x(\eta)={1-\eta\over2}I+\eta P_x,
 \qquad
 \eta\le {4\over3+\sqrt7}.
\]

An explicit positive four-outcome POVM has exact cap marginals and exact unread
CSG recovery for all tested $\tau$.  At maximal compatible sharpness it retains
$70.85\%$ of the single-cap interference amplitude, giving probability
contribution $0.2656865$ at $\tau=1$.  This is not a fitted repair: it is the
exact binary joint-measurability boundary.  Nevertheless, neither $\eta$ nor
the choice between ordered sharp and order-free unsharp observation follows
from the axioms presently frozen.

More generally, two omit-one-sector caps in an $n$-sector raw tower have

\[
 \eta_\ast(n)={n-1\over n-2+\sqrt{2n-3}}.
\]

Thus causal-overlap combinatorics determines the allowed quantum measurement
resolution once an order-free reading is demanded.

That face-overlap calculation is not yet the same as overlapping physical
regions.  The latter has now been constructed explicitly.  Glue two copies of
the nine-event support causet along the root, middle triangle, and four tops
$F,P,Q,R$, leaving exclusive full tops $A_L,A_R$.  Both support copies and
their overlap are past closed.  Conditional on the common middle stem, the
union has $6!=720$ top-order presentations.

The local DGC folds are rank-six conditional expectations.  Their orbit-basis
overlap matrix is

\[
 C={J_6-I_6\over5},
\]

so their invariant intersection is the rank-one union fold and their five
nontrivial principal cosines are $1/5$.  Hence

\[
 \|[P_L,P_R]\|={2\sqrt6\over25}.
\]

The union fold is the canonical candidate for the sharp yes/yes effect.  With
both sharp local marginals, the other effects are forced; the no/no effect has
minimum eigenvalue exactly $-1/5$.  The physical common completion therefore
does not resolve the incompatibility or induce a sharp joint observer.

A chosen cap order supplies an ordinary sequential Lüders instrument and
disturbs the second cap by $2\sqrt6/25$.  Equal mixing of the two orders halves
but does not remove the marginal disturbance.  An order-free unbiased joint
POVM exists for

\[
 \eta\le {5\over1+2\sqrt6}=0.8476042\ldots,
\]

with exact unread CSG recovery and positive $K_\tau$ outcome kernels.  The raw
union fold still does not choose $\eta$.  Thus the earlier $0.7085$ face
threshold and the new $0.8476$ regional threshold are both valid but concern
different observables.

This is an architectural result: bulk append-and-fold determines comparisons,
not a unique rule for jointly measuring incompatible comparisons.  The result
is exact in the natural-order multiplicity sector.  The natural enlarged
decorated carrier has dimension $3^3 2^3=216$, and has now been certified.

The union graph has ten vertices, eighteen edges, and cycle rank nine.  Its
supported carrier is the product of three triangular qutrit axes for
$A_L,F,A_R$ and three binary axes for $P,Q,R$.  It is affinely closed under
middle rotation/reflection and the generated $S_3$ action on the full tops.
The resolved $Q_6$ is covariant with zero residual under those generators and
all six inherited nontrivial associators.

Both overlapping five-sector restrictions recover their certified $Q_5$ maps
to $5.6\times10^{-17}$.  Those two face equations give a stronger theorem.
Writing the transported union comparison in six blocks, the left face fixes
five blocks up to output unitary $W_L$ and the right fixes five up to $W_R$.
Their four shared full-rank blocks force $W_L=W_R$.  Therefore

\[
 Q_6=\langle\Omega_6|\otimes W
\]

and the face-compatible nonfactorizing comparison space has dimension zero.
An explicit sector-controlled $\mathbb Z_3$ phase remains a coisometry but
fails the corresponding local face by $0.7746$.

The decoration route is therefore closed inside the frozen architecture.
Only a new union-only mixed associator could reopen it, and no such datum is
supplied by CST, incidence conservation, or either local region.  Adding one
would be a new observer law rather than a derivation.

This also changes how the residual freedom should be described.  The theory
need not select one POVM any more than ordinary quantum dynamics selects which
detector an experimenter builds.  Ordered sharp instruments and compatible
finite-resolution joint instruments are allowed operations.  Their selection
is neither a bulk coupling nor the cosmological state $\tau$.

### Smallest cyclic contextual net

The next overlap is not another independent pair.  Use three completed
support regions whose omitted full tops are $A_L,F,A_R$.  Their cap projectors
live in the same 720-dimensional natural-order space.  Although each has rank
six, the combined active carrier has exact rank sixteen; the other 704
directions and all 216 incidence-decoration states are spectators.

Every pair separately admits the canonical unsharp law through

\[
 \eta_\ast={5\over1+2\sqrt6}=0.847604\ldots .
\]

Global extension introduces one free Hermitian triple-correlation operator
$Z$.  The eight effects are

\[
 G_s={1\over8}\left(I+\sum_i s_iX_i+
 \sum_{i<j}s_is_jC_{ij}+s_1s_2s_3Z\right).
\]

The exact symmetry reduction is

\[
 \mathcal H_{\rm active}=\mathbf1\oplus
 (\mathbb R^5\otimes\mathbb R^3).
\]

Permutation averaging reduces $Z$ to two real parameters on the standard
block. Two scalar minors bound those parameters from below, and the most
favorable remaining mixed-sign determinant vanishes at

\[
 \eta_c=0.819630042192028\ldots .
\]

This is the unique root in $(0.8,0.82)$ of the certified quartic over
$\mathbb Q(\sqrt6)$, equivalently a degree-eight algebraic number over
$\mathbb Q$. The threshold effects are positive; above it the determinant is
negative through $\eta_\ast$. Hence the exact contextuality gap is
$0.027974193801$. The earlier balanced PSD Farkas witness at $\eta_\ast$
independently cross-checks this theorem. The simpler operator Boole
inequalities remain positive there, so the obstruction is genuinely
three-context and was not inferred from a weak necessary test.

Existence of a global observer law nevertheless passes.  Choose one compatible
cap pair uniformly, retain that scheduler branch, apply its joint instrument,
and fair-sample the third output.  This produces an $S_3$-covariant global CP
instrument at effective strength

\[
 \eta_{\rm global}={2\over3}\eta_\ast=0.565069\ldots .
\]

All pair and single instruments are then classical coarse-grainings of one
branch-resolved instrument, not separately postulated Lueders updates.  The
induced pair law differs from the independently imposed canonical law by
operator norm $0.05508$ while preserving every one-cap marginal.  Hence the
finite cyclic observer net exists, but the local data and decoration do not
select its correlations.  The all-causet problem is now extension and
coherence among many such cycles, not existence on the first one.

### Two cycles sharing one physical pair

The first higher-descent carrier has four full-support tops $A,B,C,D$ and the
same partial tops $P,Q,R$. Its four completed regions omit one full top each,
so the cycles $(A,B,C)$ and $(A,B,D)$ share the literal regions $A,B$. The
causet has eleven events, 21 cover edges, cycle rank eleven, and $7!=5040$
top orders. Its active cap carrier is

\[
 \mathbf1\oplus(\mathbb R^6\otimes\mathbb R^4),
\]

while the natural spectator decoration is $M_3^4\times M_2^3$ of dimension
648 and affine dimension eleven.

For this seven-position geometry, pair compatibility reaches

\[
 \eta_{\rm pair}={6\over1+\sqrt{35}}=0.867543\ldots,
\]

and an isolated triple reaches $\eta_3=0.847041\ldots$. The two threshold
triple parents agree on every shared $AB$ effect to $2.3\times10^{-16}$.
Nevertheless their standalone Lueders $AB$ channels differ by $0.283537$;
the output-state trace-distance witness is $0.125443$ while the outcome
probability is unchanged.

The stronger effect-level square also fails. Within the shared $AB=++$
branch, a four-cap parent would require one binary joint effect $X$. The
optimal common positivity margin is $-0.000323273$. A balanced PSD Farkas
witness has balance residual $2.0\times10^{-14}$ and negative objective
$-0.000323257$, excluding every $X$. Thus the two maximal triple POVMs cannot
be faces of one four-cap POVM despite exact agreement on their intersection.

This is not a blanket obstruction. Uniformly schedule one of the six cap
pairs, retain the scheduler branch, apply its compatible instrument, and
fair-sample the other outputs. The resulting $S_4$-covariant global
instrument has effective cap strength $0.433771745$, positive effect floor
$0.000699823$, and exact single marginals. Higher descent therefore demands a
resolution-versus-context tradeoff: local laws must be restrictions of the
larger overlap law, not independently maximized and glued afterward.

### Optimal symmetric four-cap resolution

The scheduler is far from the optimal global completion. Requiring one
$S_4$-covariant parent to reproduce all six canonical pair laws at a common
strength reduces without loss to the complete six-parameter commutant: four
parameters for a representative triple correlation and two for the invariant
quadruple correlation. A strictly positive primal and a balanced PSD upper
dual give

\[
 0.847015537132\leq\eta_4<0.847025537132,
 \qquad \eta_4^\ast\simeq0.847020537132.
\]

Thus, on this carrier,

\[
 0.867543491135=\eta_2>
 0.847041446561=\eta_3>\eta_4
\]

is a certified finite-support descent. The extra loss from three to four caps
is only between $1.59\times10^{-5}$ and $2.59\times10^{-5}$. This removes the
possibility that the scheduler's factor-of-two loss was fundamental, but it
does not yet establish monotonicity, a positive limiting resolution, or any
all-causet scaling law.

### Five-cap same-carrier saturation profile

To separate context enlargement from changing cap geometry, all nested
thresholds were next recomputed on one eight-position, five-ray carrier. The
full ambient $S_5$ higher-correlation commutant has dimensions $5,4,2$ for
triple, quadruple, and quintuple correlations, respectively. Strict primal
parents and balanced PSD upper witnesses give

\[
\begin{aligned}
 \eta_2&=0.882923885360\ldots,\\
 \eta_3&\in[0.867248360,0.867248510),\\
 \eta_4&\in[0.867230020,0.867230080),\\
 \eta_5&\in[0.867229720,0.867229840).
\end{aligned}
\]

Thus $eta_2>\eta_3>\eta_4>\eta_5$ is certified on one carrier. The last two
losses shrink from roughly $1.84\times10^{-5}$ to between
$1.8\times10^{-7}$ and $3.6\times10^{-7}$. The observer law therefore appears
to pay almost all of its higher-context compatibility cost by the triple
stage. This motivates an analytic limiting-parent construction; it does not
yet prove that the limit is positive.

### Re-entrant canonical pair compatibility

The attempted all-$n$ construction exposes a necessary correction to that
interpretation.  On the complete $S_{10}$ Hamming-orbit carrier, strict global
parents exist at $eta=0.5$ and $eta=0.9$, but a strictly PSD balanced dual
excludes $eta=0.8$ with objective $-0.0162585$.  Compatibility is therefore
re-entrant in the pointwise canonical family.

The cause is exact.  Independently blur the $eta_h=0.9$ parent by
$r=0.8/0.9$. Singles acquire strength $0.8$, and pair correlations scale as
$r^2C(0.9)$. The complement of the two-ray span agrees with the canonical
$C(0.8)$ because both coefficients are $eta^2$. The span component differs
by

\[
 0.0811723018\,P_{\operatorname{span}(r_i,r_j)},
\]

with operator-identity residual $6.65\times10^{-17}$. The canonical span
coefficient was chosen linearly in $eta$, whereas classical postprocessing
scales correlations quadratically. Hence the finite $S_5$ brackets remain
correct, but they are not samples from one monotone resolution family.

An all-depth observer law must instead specify a high-resolution parent and
define lower resolutions by stochastic postprocessing. This moves
postprocessing closure from a desirable property to a required coherence
axiom for the observer-law layer.

### Constructive postprocessing and native-carrier descent

The required fixed-carrier family has now been built explicitly from the
positive ten-cap $eta=0.9$ parent. Independent binary channels produce
positive lower-resolution parents, satisfy the $0.9\to0.8\to0.6$ semigroup
square to $1.11\times10^{-16}$, and commute with deletion to a retained
seven-cap context to $3.33\times10^{-16}$. The lower pair law is the inherited
$r^2C(0.9)$ law, not the forbidden pointwise canonical $C(0.8)$. Hence
resolution is now an exact stochastic/projective order on each fixed carrier.

Changing native carriers introduces a separate comparison problem. The
minimal $S_n$-equivariant unital CP compression $A\mapsto Q_n A Q_n^T$ obeys

\[
 Q_n r_i^{(n+1)}=\alpha_n r_i^{(n)},\qquad
 \alpha_n^2=1-{1\over(n+3)^2}.
\]

Its common bias can be removed by a valid asymmetric binary channel. For the
actual positive ten- and nine-cap parents coarsened to common single strength
$0.6$, singles then descend to $7.22\times10^{-15}$ but pairs miss by
$0.0104100$ in maximum matrix entry. Optimizing the native resolution still
leaves invariant Frobenius residual $0.00723215$.

The failure is finite rather than persistent at fixed scale. A scan through
$n=220$ is strictly decreasing, and the $n\geq60$ tail fits
$\|\Delta C_n\|_F\sim n^{-1.942484}$; at $n=220$,
$n^2\|\Delta C_n\|_F=1.33689$. This is strong numerical evidence for an
inverse-square asymptotic bridge, but not yet a theorem. It redirects the next
step from local threshold optimization to an asymptotic projective-limit
proof or a correlated finite correction whose strength vanishes as
$O(n^{-2})$.

That dichotomy has now been resolved at one adjacent carrier step. In the
pair-symmetric/antisymmetric basis the independent defect is exactly

\[
 \Delta C_n=d_+(n)P_+ + d_-(n)P_-,\qquad d_\perp(n)=0,
\]

and symbolic calculation gives

\[
 \lim n^2d_+={e^2(2E-1)\over E},\qquad
 \lim n^2d_-=-{3e^2\over E}.
\]

The scaling is therefore a theorem for the minimal independent comparison,
not only a fit. It measures a two-sector finite-population correlation deficit.

At the positive $10\to9$ transition, the desired native pair operator lies
strictly inside the classical conditional-correlation bounds. A joint
270-variable count-polytope solve supplies one strictly positive nine-bit
kernel with a common count-cell floor $0.00203370$. Enforcing all conditional
moments through order nine makes every retained marginal spectator-independent
below $7.9\times10^{-15}$. Applied to the complete compressed parent, it gives
minimum effect eigenvalue $6.50\times10^{-5}$, exact singles and pairs below
$4.0\times10^{-15}$, and 84 positive triple-context POVMs.

The hierarchy condition is load-bearing. If only positivity, covariance,
singles, and pairs are imposed, a strict global kernel exists but its retained
triple law changes by $0.0305$ under spectator changes and its eight-bit
residual reaches $0.2633$. Thus a global parent is not automatically a local
observer functor.

The repaired kernel is an exact finite spectator-local descent, not yet an
all-depth construction. The next coherence equation is successive-carrier
composition: choose compatible repairs at $10\to9$ and $9\to8$ and compare
their composite with the direct retained-carrier map.

That first composition equation now closes. The second correlated kernel acts
on the inherited nine-cap law rather than reselecting a canonical law at
single strength $0.6$. It remains strictly interior (Frechet slack $0.114418$,
count-cell floor $0.00305264$) and produces a positive eight-cap parent at
single strength $0.4$.

The complete $10\to9\to8$ parent agrees with the direct composite channel to
$2.05\times10^{-16}$. Swapping the two source caps ultimately deleted and
performing the removals in the opposite order changes the full parent by only
$4.51\times10^{-17}$. The direct composite kernel is positive, covariant, and
spectator-local on all retained sizes; every one of the 255 nonempty contexts
of the eight-cap output has a positive complete POVM.

This is therefore a genuine finite changing-carrier functor segment, not two
unrelated compatibility witnesses. It still carries nonunique bridge data:
the interior sharpness schedule $0.9\to0.6\to0.4$ and the selected higher
conditional moments. At that stage the O2 problem was to find a uniform
recursive section for every $n$ and prove all simplicial composition
identities, ideally by an analytic formula rather than repeated linear
programs.

The next step separates two notions of recursion which had been conflated.
The finite correlated construction extends through $8\to7$ and closes both
the direct $10\to7$ square and a new deletion-order square below
$1.9\times10^{-16}$. Finite composability is not the problem.

The problem is re-anchoring. Suppose the source single strength is $s$, the
native canonical reference is $h$, and every target carrier is required to
recover a blurred copy of its own reference pair law. The active conditional
constraint is $z_{++}\leq1$. For

\[
 r_n=1-{k\over n}+o(n^{-1}),
\]

one obtains

\[
 n(z_{++}-1)\to-2k+(1+s)(1+s/h),
\]

and therefore $k\geq(1+s)(h+s)/(2h)>0$. The adjacent-resolution product
vanishes. At $s=0.4,h=0.8672$, the exact coefficient is $1.02287823$ and the
maximal-ratio product through $n=10000$ is already $6.41\times10^{-4}$. Full
projective LPs through $n=15$ reach the pair ceiling, proving that higher
moments are not responsible for the inverse-linear cost.

Native re-anchoring is not required by CST or functorial descent. Under pure
inheritance, take

\[
 r_n=1-{2\over(n+3)^2}.
\]

Its exact gap below the stochastic single ceiling is nonnegative for every
$0\leq s\leq1$, and independent bit channels make all higher laws positive,
local, covariant, and composable by construction. The infinite product is

\[
 {\Gamma(6)^2\over\Gamma(6-\sqrt2)\Gamma(6+\sqrt2)}
 =0.6930217034.
\]

This is a conditional all-depth stochastic observer law. It showed that the
descent kernels themselves do not force classicalization, but at that stage a
positive unbounded parent tower was still missing.

That missing parent now has an analytic realization on the equiangular native
cap carriers. Write `P_i^(n)=|v_i><v_i|`, where the unit rays have mutual
overlap `-1/(n+2)`. Their frame operator has eigenvalues `(n+3)/(n+2)` on the
standard sector and `3/(n+2)` on the trivial sector. Hence, for any fixed
`0<lambda<=1`,

\[
 F_i^{(n)}=\lambda {n+2\over n+3}P_i^{(n)},\qquad
 F_0^{(n)}=I-\sum_iF_i^{(n)}
\]

is a positive `(n+1)`-outcome POVM at every `n>=3`. The null spectrum is
`1-lambda` with multiplicity `n-1` and `1-3lambda/(n+3)` with multiplicity
one. The boundary value `lambda=1` is semidefinite; every smaller positive
`lambda` is strict.

The crucial descent identity is

\[
 \lambda{n+3\over n+4}\alpha_n^2
 =\lambda{n+2\over n+3},
 \qquad \alpha_n^2=1-{1\over(n+3)^2}.
\]

Thus retained frame outcomes descend literally, while the deleted cap outcome
merges into the null outcome. The primary durable record is therefore
projective without solving a new moment polytope at each size. Binary cap
questions are secondary classical reads of that record, with

\[
 \eta_n={t_n\over2-t_n},\quad
 t_n=\lambda{n+2\over n+3},\quad
 \eta_\infty={\lambda\over2-\lambda}>0.
\]

For `lambda=1`, `eta_n=(n+2)/(n+4)` and the all-depth adjacent-resolution
product is exactly `5/7`. Full binary parents through ten caps and frame
carriers through forty caps pass positivity, covariance, and descent controls;
the construction itself is analytic for all `n`.

This closes the fine-parent positivity bottleneck on one symmetric carrier
tower. It does not yet give a CP state-update instrument, cover arbitrary
causets, or select `lambda`. Those are now the precise remaining observer-law
questions.

The strict CP lift supplies the next distinction. Effect naturality does not
imply instrument naturality. On the complete `4 -> 3` deletion family, the
Lüders instruments fail by at least `0.06644`. Since every cap effect is rank
one, every possible CP cap branch is nevertheless classified and has Holevo
form `I_i(A)=tr(sigma_i A)F_i`. All retained branches admit one common
all-deletion solution; they are not the obstruction.

At `lambda=1`, the null effect becomes rank one too. The full all-deletion
instrument equations then form a 116-variable, rank-116 system with residual
`0.0596252`, even before Hermiticity or positivity is imposed. A single chosen
deletion closes to `5.8e-15`. Thus a preferred foliation would solve the
dynamics, but refoliation-covariant strict compression does not.

A full-rank-null Choi scan for `lambda<1` leaves only three affine degrees of
freedom and finds a negative optimal positivity margin at every tested point,
from `-8.56e-5` at `lambda=0.001` to `-9.61e-2` at `lambda=0.9`. Without a
dual witness this is evidence rather than theorem. The exact boundary no-go
already fixes the next architecture: outcome and deletion provenance must
remain in the immutable archive/history carrier, and alternative deletion
presentations must be related by higher comparison maps. The desired lift is
pseudonatural on the enlarged carrier, not strictly natural after provenance
has been discarded.

The enlarged construction now passes. For a deletion path `p:m->n`, start
with the canonical frame isometry

\[
 W_m=\bigoplus_j\sqrt{F_j^{(m)}}
\]

and apply it after the coarse-input embedding `C_p^*`. The archive retains the
original high outcome and the full high carrier. Grouping those archive
sectors by their public `n`-carrier outcome gives blocks `A_(p,k)` satisfying

\[
 A_{p,k}^{*}A_{p,k}=F_k^{(n)}.
\]

Polar/Stinespring uniqueness then gives a blockwise isometric interchanger for
every pair of deletion paths. On the realized Stinespring image these obey the
exact cocycle; their unconstrained action on the unused complement is archive
gauge. Every single `4 -> 3` deletion, both `5 -> 3` orders, all six `6 -> 3`
orders, and three `lambda` values pass below `4.2e-15`.

The full history map is isometric, while its public classical instrument is
obtained by reading/dephasing the public record. Accordingly, the theorem is a
coherent no-collapse purification of the public instrument—not a claim that
classical measurement leaves the compressed cap state untouched. The strict
no-go and archive pass together identify exactly which information must remain
in the universe.

Mixing this lift with the decorated-history coherence exposes a final typing
gap. On their existing factors, the actual archive interchanger commutes with
the Weyl bicharacter and associator phase with residuals `0`, `0`, and
`2.26e-16` for the three-operator word. This is the external tensor product,
not a mixed interaction.

The obstruction to getting more for free is exact. The equiangular carrier is
the trivial-plus-standard `S_n` representation, whose commutant has dimension
two. Commuting also with every individual cap effect leaves only scalars. The
centralizer of the full cap-outcome permutation action is likewise trivial
for `n>=3`. Hence a nontrivial Weyl action on cap observables cannot be fully
`S_n`-natural.

Choosing an oriented three-cap frame produces a genuine `Z3` rotation, but
its reflection commutator has norm `sqrt(3)`. The reflection-conjugate
orientation doublet can absorb this by exchanging its two sectors. Identifying
that doublet with a cyclic cap frame is, however, a new conditional bridge.
That bridge has now been tested explicitly as

\[
 M(a)=\operatorname{diag}(\omega^a C^a,\omega^{-a}C^{-a}).
\]

It is unitary and antiunitary-reflection covariant below `8.5e-16`, rotates
the cap effects in opposite orientation sectors below `1.0e-15`, and is
genuinely nonfactorizing: its largest cap-effect commutator norm is
`0.734846923`. The interaction also survives orientation averaging with
effect change `0.728115295`. Both ordinary bicharacter hexagons close below
`7.1e-16`.

The type-III associator changes the answer. Although its two conjugate sectors
separately obey the pentagon, their mixed hexagons each fail by exactly
`sqrt(3)` over all `27^3` label triples. Their alternating-tricharacter
exponents are `1` and `2`; reflection doubling conjugates the obstruction but
does not cancel it. Thus the simplest commuting cyclic bridge gives a real
observer/history interaction but not a braided growth 2-functor. The narrowed
append-like alternative is a module action of the decorated history category
on the completed-cap archive, governed by a module pentagon rather than a
braided hexagon.

That alternative passes. Let `G=Z3^3` and retain the transitive module orbit

\[
 X=G/\ker(g\mapsto g_F)\cong Z_3.
\]

In orientation sector `j`, history shifts the archive label by `j g_F` and
acts on the cap frame by `omega^(j g_F) C^(j g_F)`. The explicit module
associator exponent is

\[
 \mu_j(q;g,h)=-q(g_1h_2-g_2h_1)+j\beta(g,h),
\]

where

\[
 \beta=-g_0g_1h_2+g_0g_2h_1-g_1h_0h_2+g_2h_0h_1.
\]

Its shifted coboundary is exactly the type-III phase. All 118,098 module
pentagons close identically over `F3`; the identity-module control still fails
by `sqrt(3)`. Reflection and cap covariance close below `1.4e-15`, the cap
commutator remains `0.734846923`, and the old oriented bridge is recovered.
Thus asymmetric append-like coherence succeeds where symmetric braiding fails.

The categorical price is a retained orthogonal three-state module/provenance
register. The prior effect-commutant theorem excludes hiding this non-scalar
associator on the same frame carrier. This organization can live in the
durable archive, but its `Z3` quotient is conditional bridge data: all thirteen
rank-three quotients are cohomologically admissible and five have pointwise
trivial stabilizer restriction. The chosen full-charge quotient is the
simplest one that directly realizes the previous bridge, not a selected law.
The complete frame instrument also passes, provided provenance is retained.
Its public effects are `I_X tensor F_k`; the public read forgets `X`, but every
branch—including null—retains all three orthogonal module labels. Under a path
deleting `r` caps, original null plus the deleted cap outcomes merge publicly
to zero while leaving exactly `3(1+r)` orthogonal archive sectors.

Every retained triple and all 432 deletion orders from four, five, and six
caps were tested at `lambda=1,0.9,0.5`. Full Stinespring isometry, public block
Grams, history action, module associator, comparison, and coarse-record
covariance all close below `5.6e-15`.

The strict control identifies what makes this possible. One high operator is
asked to descend through all four `4 -> 3` contexts and is allowed to be any
complex linear map. Each target may choose either orientation and any
cube-root phase, and the strongest control allows joint action on the module
and carrier. All `6^4` target assignments fail; the best relative residual is
`0.594088526`. Hence the pass is genuinely pseudonatural on durable context
blocks. Compressing away which triple survives creates incompatible descent
demands.

The symmetric all-`n` overlap layer nevertheless closes once strict gluing is
replaced by coherent higher gluing. Across the complete `n=4,5,6` context
complexes, 84 of 154 triangle cells carry nonidentity forced holonomy. That
holonomy is invisible on the literal common public overlap below `8.9e-16`,
and the triangle interchangers satisfy the nonabelian Cech tetrahedron identity
below `1.0e-15`. The local chart maps are the exact universal `S3`
representation; because an edge, triangle, or four-context cell uses at most
four, five, or six labels, respectively, the certificate applies to every
finite symmetric cap tower. Thus the architecture is a higher descent object,
not a strict context sheaf.

The intrinsic arbitrary-causet bridge now has a conditional construction. For
each finite causet, take the maximal antichain and the intersection nerve of
the maxima's causal shadows. This extraction is order-intrinsic and relabeling
covariant, and the universal module higher-descent object restricts to it
below `1.515e-15`.

Bare-boundary filling independence fails sharply: two equal-size,
nonisomorphic interiors with the same four maximal caps produce four versus
two triple contexts. Conversely, two nonisomorphic interiors with the same
complete shadow nerve have identical module descent fingerprints. Therefore
the architecture factors exactly through the candidate quotient

```text
Q_shadow(P) = (Max(P), causal-shadow nerve),
```

but the laws have not selected that quotient. The next open layer is decorated
filling comparison at fixed `Q_shadow`, followed by quotient and context-state
selection.

That fixed-nerve comparison is now negative in an informative way. A matched
pair of nonisomorphic seven-event fillings has the same complete shadow nerve,
ten Hasse edges, public boundary-incidence fiber size `729`, and four conserved
`F3` cycle directions. Nevertheless one filling has a boundary-invisible
automorphism that moves three of those four directions. Naturality through the
plain nerve forces every additive comparison to have rank at most one; the
complete intertwiner classification contains no invertible map.

Therefore the causal boundary cannot be an ordinary context nerve if it must
also retain decoration faithfully. It must remember its isotropy groupoid and
the action on the incidence/archive fiber, schematically

```text
Q_stack = (Q_shadow, isotropy representation).
```

Alternatively it must average over that action, which is a nonunitary boundary
evaluation that discards conserved memory. The next open layer is to construct
the invariant-sector comparison of `Q_stack` and see whether it is canonical
or still requires one global evaluation state.

The matched-pair stack calculation resolves that fork. The two filling
groupoids are not Morita equivalent: their invariant Hilbert dimensions are
`81` and `42`, and their crossed-product centers have dimensions `81` and
`45`. Thus the stack correctly retains their difference. At the same time the
unique rank-one all-lifts intertwiner selects one common `F3` cycle coordinate.
Uniformly lifting its 27-element fibers produces exact qutrit coisometries
intertwining every cycle translation and shared boundary symmetry.

The common observable is therefore derived on this pair, but its evaluation is
not. The complete positive family is

```text
R_w = [sqrt(w) Q_433, sqrt(1-w) Q_442],  0<=w<=1,
```

up to a removable two-branch phase. Every `w` is positive, complete, and
covariant. The remaining datum is a positive measure on filling objects—the
discrete counterpart of a cosmological boundary state. The next open layer is
global projective consistency of this evaluation over a larger filling
groupoid, not another local operator fit.

The minimal three-filling triangle gives the first nontrivial check of that
global consistency. Add a third, pairwise-nonisomorphic seven-event filling
with duplicated `4-3-3` supports while keeping the complete shadow nerve, ten
Hasse edges, and `H1(F3)=F3^4`. The two legs through the `4-4-2` filling each
have a unique projective rank-one intertwiner and select the same coordinate
on the middle object. The direct `4-3-3` comparison is not unique: its
intertwiner space has dimension four, reaches rank two, and contains nine
projective maps inducing the anchored quotient. Hence the qutrit descends on
the triangle, but the stronger claim of one canonical map on every edge is
false.

This is exactly where a phase becomes gauge-invariant. If the edge comparison
phases are `theta_AB`, `theta_BC`, and `theta_CA`, branch rephasings preserve

```text
Theta = theta_AB + theta_BC + theta_CA  (mod 2 pi).
```

Each two-branch comparison remains CP, complete, and covariant for arbitrary
phase. A single global filling-evaluation vector, however, writes every edge
phase as a difference of branch phases and therefore forces `Theta=0`. The
`Theta=2pi/3` control has exact obstruction residual `sqrt(3)`. The current
stack laws consequently derive flat descent on this triangle. A nonzero
Bargmann phase would be an additional Cech-2 interchanger or boundary-state
datum; it is not generated by incidence conservation. Positive filling
weights and arbitrary filling-groupoid extension remain open.

At this fixed size, the object extension is now exhaustive rather than
sampled. The complete-shadow and ten-edge conditions force one universal
interior support; the remaining degree partition is only `4+2` or `3+3`.
Brute-force enumeration gives 16 raw support multisets and exactly three
relabeling classes of sizes `4,6,6`: precisely the three triangle objects.

All six ordered object pairs contain quotient-compatible maps. Exhausting all
such maps gives 74 directed two-step paths and 108 three-object loops, with
zero failures after the common qutrit quotient. Not every lift is coherent:
only `9/40` and `27/40` natural maps on the two directed `4-3-3` legs preserve
the anchored qutrit, and only `56/74` arbitrary compatible path composites are
equal to a normalized direct lift.

The global selection test changes the interpretation. Four directed edges are
already unique, leaving `9*27=243` possible sections of direct lifts. Exactly
one closes all six distinct-object triangles. Thus cross-context coherence
uniquely selects the comparison law at this finite support; higher
interchangers are not forced merely to close these triangles. The positive
evaluation weights still fill an unselected two-simplex, and noninvertible
endomorphism completion plus all-causet extension remain open.

The endomorphism audit reveals that the obvious finite-field completion is
not natural. The unique coherent maps factor as `L_ij=s_j q_i` and define
rank-one algebraic idempotents `e_i=s_i q_i`. For the fillings with
automorphism orders four and eight, the section is equivariant. For the
duplicate `4-3-3` filling the automorphism group has order twelve, divisible
by characteristic three; exhaustive search of all 81 vectors finds no
equivariant section. The bare `F3` archive sequence therefore does not split
naturally. This is the expected modular-representation failure of Maschke
averaging, not a numerical defect.

The complex Hilbert carrier does split. With the existing orthonormal counting
basis, the qutrit coisometry `Q_i` has adjoint section `Q_i^dagger`, giving

```text
P_i = Q_i^dagger Q_i,
T_ij = Q_j^dagger Q_i.
```

The `P_i` are covariant rank-three orthogonal projectors and the `T_ij` are
strict partial isometries between them; all triangle, return, sandwich, and
automorphism identities close below `1.4e-17`. Thus the common physical
retract is supplied by Hilbert linearization, not by the bare conserved
module. The orthonormal counting metric is now a named bridge whose derivation,
larger-support stability, and relation to the cosmological state remain open.

The prime-field scan shows that this split obstruction is part of a sharper
decoration-selection mechanism. Rebuilding the cycle spaces and all natural
comparisons independently gives

```text
F2    anchor comparison is degenerate; no unique common coordinate
F3    full-isotropy quotient exists but is modular and nonsplit
F5/7  shared-boundary coordinate exists but full duplicate isotropy rejects it
C     the F3 quotient splits on the counting Hilbert carrier
```

Over `F5` and `F7`, triangle coherence still uniquely selects a direct-lift
section—one among 3125 and 16807 choices—but the selected duplicate-filling
functional is not a character of its full automorphism group. Semisimplicity
cannot split a quotient that is not equivariant. Only characteristic three
turns that functional into a global quotient; the same modular resonance then
prevents an `F3` section. The complex carrier supplies the split.

This is finite selection pressure for the `Z3/F3` decoration and for a
Hilbert-linearized public sector. It is not yet a derivation: only four prime
fields and one complete finite filling census have been tested, and the
orthonormal complex counting metric remains bridge data.

The isotropy-matched generalization shows that the qutrit is the first
certified member of a higher-rank pattern rather than an isolated coincidence.
For generalized supports with `m+1` caps, causal overlap selects comparison
rank `m-2`. At `m=3,F3` this is the familiar one-dimensional quotient and
three-state Hilbert retract; at `m=5,F5` it is a three-dimensional nonsplit
quotient and a 125-state uniform-fiber Hilbert retract. In both diagonal cases
the quotient is covariant under the full `S_m` isotropy and has no equivariant
finite-field section. Off-diagonal odd fields keep the comparison rank but
lose full-isotropy descent, while characteristic two loses the anchors.

The exact augmentation-module reduction sharpens this discovery and corrects
its initial interpretation. In odd characteristic, away from
`char(F)|(m-1)`, the all-lifts comparison is unique up to scale with rank
`m-2`; its kernel descends under full `S_m` exactly when `char(F)|m`. The law
is divisibility, not literal `p=m` and not oddness of `m`. On that locus the
quotient is nonsplit because `A_m` has no invariant retraction onto its
constant line. A direct causal reconstruction at the even/composite control
`m=6,F3` gives quotient dimension four, zero equivariant sections, and Hilbert
retract dimension `81`.

This is now an exact theorem for the declared generalized support family, not
a general CST theorem. Characteristic two, the singular
`char(F)|(m-1)` locus, other causal support families, and derivation of the
complex counting metric remain open.

The modular quotient does not itself replace the archive. Under the canonical
`m=3 -> 6` append, the constant representative discarded in
`W3=A3/<1>` becomes the nonzero relative class represented by
`(1,1,1,0,0,0)` in `W6`. Hence deterministic append does not descend to the
public quotients, and the absence of an invariant functional rules out an
equivariant archive-preserving correction. Uniform completion over the new
augmentation labels gives a representative-independent block-covariant
isometry, but it is not associative: `3 -> 6 -> 9` and direct `3 -> 9` have
overlap squared `1/3`, with exactly one `F3` bridge register missing.

The correct architecture is therefore archive first, read second. Raw
zero-extension is strictly associative; `W_m` is calculated as a contextual
completed-interface read and is not sufficient Markov state for subsequent
growth. The minimal extra datum discarded by premature quotienting is one
`F3`-valued representative/provenance register. This strengthens rather than
weakens the durable append-only ledger requirement.

The minimal comparison-relevant state can nevertheless be isolated. Let
`E_m=A_m` be the symmetric-sum quotient of the full duplicate cycle archive
`D_m=A_m direct-sum A_m`. For every later certified `M>m`, the delayed public
read after zero-extension is injective on `E_m`: a vector supported only on
the old coordinates cannot become a nonzero global constant. Consequently
any future-sufficient state must retain all `3^(m-1)` `E_m` labels, exactly
one provenance trit beyond `W_m`; the bound is attained by `E_m`, whose append
maps and counting-Hilbert isometries compose strictly.

That trit is not a separable spectator. Relative to any section of
`E_m -> W_m`, isotropy acts as the skew product
`(w,c)->(g w,c+kappa(g,w))`. The cocycle identity closes exactly and its
stabilizers have nonzero fiber holonomy at `m=3,6`, obstructing an equivariant
section. Thus the minimal sufficient comparison state is a nonsplit
provenance extension. The full edge archive remains larger and fundamental;
this theorem licenses no deletion of its other context-readable sectors.

The minimal state also admits an actual one-event realization through the
nonpublic stages. The named `m=3 -> 4 -> 5 -> 6` chain consists of legal
maximal births, each adding one cap above the same three-interior precursor,
three immutable Hasse edges, and one comparison trit. The resonant first step
cannot factor as `H(E3) tensor C^3` with an independent `S3` newborn action:
its required fixed-point character `(3,3,1)` is not a representation
character. The subsequent nonresonant steps do admit symmetric splits.

Branch-complete anchor charts repair the first step pseudonaturally. Each
chart is a Hilbert-label bijection, isotropy pulls back to an exact skew
action, and all chart changes are interchangers satisfying the strict
cocycle. With a coherent chart policy all six orders of the three spacelike
births yield the same `E6` state on every one of 243 branch inputs; reverse
deletion and spectator locality are exact. Thus `E4,E5` carry provenance from
public `W3` to public `W6`. The chart is not a physical anchor, but the policy
and growth amplitudes remain bridge data.

The one-event amplitude classification rules out one tempting overclaim. A
state-independent preparation from `E3` that exactly recovers the old state
and is strictly covariant under the standard source action can populate only
the zero provenance branch. The branch-complete map is covariant on the joint
skew-product input, but it transports rather than selects the newborn state.
Assuming fresh product branches reduces all stage choices by refoliation to a
single common ray `[alpha] in CP2`; it does not pick that ray. Moreover,
disjoint-spectator Bell locality permits correlations inherited from the
common precursor, giving the larger refoliating space `Sym^3(C^3)` of
dimension ten. Reflection leaves the probability segment
`(r,(1-r)/2,(1-r)/2)`, with Haar `r=1/3` conditional. Thus the append-like
kinematics is closed, while its nontrivial amplitudes remain boundary-state
data rather than a hidden CSG law.

The smallest state bridge is Fourier rather than classical. The conserved
holonomy row `X=F3^2` and `E3=A3` have no equivariant label bijection, but an
essentially unique perfect equivariant pairing exists up to charge
conjugation. Its counting-Hilbert Fourier map is unitary and covariant. If
`Omega` is diagonal in the holonomy basis and the dual pairing extends through
the one-event tower, the provenance and newborn Born diagonals are Haar. The
old parameter is not lost; it is stored in off-diagonal provenance coherence
and purity. Correlations and reflection-even relative phases also remain.
This is evidence for one global state seen in conjugate registers, not for a
second decoration-growth law, but the all-causet coherent evaluation map is
still a conditional bridge.

That conditional Fourier bridge now closes on the complete named one-event
segment. Character pullback forces the dual of each anchor append, so the
pairing splits into old and newborn terms without a new choice. The Fourier
maps are unitary through `E6`; primal and dual skew actions are
contragredient; dual chart changes obey the same cocycle; and all six named
birth orders give one dual endpoint. For arbitrary correlated dual-diagonal
state data, dual marginalization equals the primal partial trace and every
newborn provenance Born diagonal is Haar. The density matrix is not fixed:
three orthogonal pure Fourier rays and the maximally mixed state have those
same probabilities. Thus the finite append architecture derives uniform
newborn measurement statistics from the dual-state bridge, not a unique
amplitude or a universal all-causet state.

Archive durability is not itself the missing diagonality theorem. Identity
transport and charge-commuting unitaries preserve character coherence, and a
coherent orthogonal record copy preserves global purity even though tracing a
copy dephases the reduced state. The qutrit clock/shift algebra is full `M3`
with scalar center, so a diagonal record-sector superselection rule would be
an extra restriction incompatible with treating the whole Fourier/Weyl
comparison algebra as physical. Thus the unmeasured cosmological state need
not be dual diagonal. What is derived is the operational sequence: publish or
dephase the holonomy record, then perform the conjugate provenance read; the
resulting newborn probabilities are exactly Haar.

The cap/read separation gate shows that publication is not already hidden in
the completed-region cap. The earlier functional fixed its kernels pointwise
in the durable record, so it did not determine coherent cross-record blocks.
Across all 60 certified cap effects and the full `GL(2,3)` action on `F3^2`, a
coherent Gram extension and a dephased direct-sum extension are both positive,
covariant, and identical on every old block and cap effect. In channel terms,
`sqrt(E_a) tensor I_h` leaves the archive coherent; only the additional
conditional expectation onto the diagonal record algebra publishes `h`.
After that named operation the conjugate Fourier read is exactly Haar. The
architecture therefore permits a coherent global state while assigning Haar
statistics to records that an intrinsic completed boundary actually makes
public; deriving that publication predicate remains open.

The existing internal-observer public Weyl ledger `H in F3^2` is algebraically
the right candidate. Its six `S3` actions have the same fixed-label character
as the regional incidence holonomy, and exhaustive finite-field classification
leaves precisely the zero intertwiner and `B,-B`, with
`B=[[1,1],[0,1]]`. The nonzero map preserves addition and the Fourier pairing,
so compatibility is unique up to charge conjugation.

The remaining obstruction begins as a joint-law question. Both `h=B H` and an
independent uniform pair are covariant and stable under the certified additive
composition while sharing the same marginals. They differ by `log2(9)` bits of
mutual information. The dynamical square now rules out the tempting strict
eventwise resolution: before the final top birth the theta Hasse diagram is a
tree and `h=0`, but the old public Weyl leaf has full support and nonzero
increment probability `0.7123258661`. An invertible lock would force that leaf
to be identically zero.

The unique minimal finite alternative is delayed and intrinsic. At the birth
that first raises cycle rank by two, the controlled copy
`|h>|0> -> |h>|H=h>` is isometric, exactly covariant under all six theta birth
orders, compatible with disjoint readers, and insensitive to a connected
boundary-neutral spectator. Tracing a reader then dephases the published
holonomy and makes the conjugate Fourier distribution Haar. This is a new
closure-copy publication law, not a reinterpretation of the existing leaf.

Overlap forces its public memory to grow. On `K(2,4)`, the theta charts
`(a,b)` and `(b,c)` sew into the 27-element fiber product `(a,b,c)`; a single
nine-value register agrees with both charts on only 3 of 27 sectors. The
architecture therefore points to a closure-indexed public homology ledger,
not a fixed qutrit pair.

The general public-ledger theorem supplies the functorial construction and
also corrects the phrase “homology cosheaf.” For a birth with `d` new Hasse
edges meeting `s` old components, `r=d-s` new cycle directions appear and the
restriction fiber has exactly `3^r` elements. Thus the exact new capacity is
`r` trits, but it is an affine torsor rather than a canonically named tensor
factor. Full `H^1` with its restriction maps is the intrinsic, basis-covariant,
refoliation-safe record.

For a cover `G=U union V`, compatible local records miss a Mayer--Vietoris
seam space of dimension
`c(U intersection V)-c(U)-c(V)+c(G)`. The theta overlap has zero seam and its
27-element fiber product is exact. A four-cycle split into two paths has one
seam trit despite both local `H^1` records being trivial, so ordinary local
homology is not a cosheaf on arbitrary covers. The correct global object is
full `H^1`, or equivalently a derived Cech/chain ledger carrying compatible
local classes and seam data. Its form and capacity are now a theorem;
dynamical selection of the closure-copy publication law remains open.

The next theorem classifies that law's sharp implementation conditional on a
public fact existing. Nondemolition forces a block form
`V|h>=|h>|phi_h>`, and faithful pointer distinguishability makes the
`|phi_h>` orthogonal. The reduced channel is therefore uniquely the `H^1`
diagonal conditional expectation. Minimum pointer capacity makes the pure
dilation a controlled copy up to pointer coordinates and sector phases;
strict affine covariance removes nonconstant phases. Relative to a retained
parent record, a rank-`r` extension requires exactly `r` fresh trits.

Probability Bell locality alone does not fix the implementation. One may
apply an `h`-dependent spectator unitary while retaining the same sharp effects
`|h><h| tensor I`; channel-level spectator locality is needed to exclude this.
Conversely, the identity/no-record channel is natural, nondemolition, and
local. Thus the architecture now fixes the sharp publication mechanism but
still leaves one binary physical issue: whether an available closure class is
published at all.

The direct dynamical trigger gate answers negatively on the first genuine
Wilson carrier. For four positive bare-CSG kernels and the existing
public-Weyl leaf, every newly produced fragment has the same conditional state
for all nine `h` values. One or two disjoint future fragments carry zero
Holevo information and zero trace distance, and append evolution preserves the
source off-diagonal `1/9`.

Perfect access by two descendants is possible only if both retain the original
cycle in their causal past; that is shared access to one source, not redundant
record production. The free zero/nonzero Wilson cap response leaks a finite
but incomplete orbit record (`0.0531631` nats for one cap, asymptotic ceiling
`0.3488321` nats versus `ln 9` for full `h`) and remains a chosen coupling.
Thus bare append dynamics occupy the coherent/no-publication branch. Moving to
sharp public facts requires the additional closure-copy law or an equivalent
state/boundary principle.

This finite result is structural, not a low-depth accident. The complete bare
append/archive channel factors as `I_h tensor Phi`; products, adaptive public
histories, mixtures, and disjoint refoliations retain the same identity factor.
If no `h` record exists outside the source at the initial cut, no future
disjoint fragment can acquire one and the reduced source cannot dephase.
Pre-existing correlations can only be transported by data processing, while
two regions containing the same original cycle share a source rather than
receive new copies. Thus no larger scan of the unchanged factorized dynamics
can discover a publication trigger.

Equal visible transition probabilities would not be enough for this no-go: an
`h`-controlled hidden phase can preserve all coarse geometry probabilities
while creating an orthogonal environment record of `ln 3` nats. The
outcome-resolved current architecture passes the stronger channel-level test.
Accordingly, publication now has exactly three possible origins: a new
`h`-dependent transition, an `h`-correlated boundary state, or shared access to
the source. Only the first is dynamical record genesis.

The fresh-theta discriminator makes the state alternative precise. Before the
top birth the support is a tree; afterward it has a new rank-two `F3` cycle
space. For a causally prepared state on the current algebra, resetting the
complete archive with an `h'`-blind map leaves `I(h':R)=0` under every later
`h'`-blind channel. Closure-copy instead gives `I(h':R)=ln 9` and source
dephasing. Thus ongoing publication is operationally distinct from transport
of any record physically present at the cut.

This does not exclude a state over whole histories. Both an independent
diagonal tower and a common-latent tower can assign `R_i=h'_i` at every future
closure while remaining projectively consistent, exchangeable, and
affine-`F3^2` covariant. Their passive one-closure statistics exactly match the
copy law, but projectivity alone supplies no causal channel or intervention
calculus. Under `do(R=0)` the holonomy stays uniform; under boundary
conditioning on `R=0` it becomes a delta, giving marginal TV `8/9`. The
architecture must therefore choose between causal process semantics and
whole-history/final-boundary reconditioning before law and state can be called
operationally equivalent.

The causal-comb realization then corrects one possible overreading. A uniform
hidden cosmological `lambda` with deterministic output `h'=R=lambda` is a
normalized causal process, screens the visible correlation to
`I(h':R|lambda)=0`, and is exactly indistinguishable from fresh joint birth
under all visible-pointer interventions. The global diagonal `Omega` did not
select this comb, but causal normalization does not prohibit it.

Its resource cost is exact. Deterministic primordial memory of dimension `D`
can carry at most `ln D` sequence entropy, whereas `N` independent sharp
`F3^2` publications carry `N ln 9`; hence `D>=9^N`. A fixed nine-state latent
can persist only with maximal cross-closure dependence. The identity tower has
equality probability one, versus `1/9` for independent closures. Coherent
primordial transfer can match one entangled pair but inherits the same `9^N`
dimension for independent factors.

The changing boundary space reveals a second dynamical presentation. Instead
of first creating `h'` and later copying it, the closure isometry may jointly
create `h'` and `R`. That mechanism is generative but has no pre-existing `h'`
input, so it escapes rather than contradicts the durable-source
`I_h tensor Phi` theorem. The architecture's law/state fork is therefore where
fresh fact-generating capacity lives: in an unbounded boundary tape, in
detectable long-range correlations, or in the closure transition.

The co-emergent closure transition now has an all-rank functorial form. For a
surjective `H^1` restriction, the affine restriction fiber itself is the new
pointer. Every positive projective `Omega` disintegration gives a normalized
joint-birth isometry, consecutive disintegrations telescope, and alternative
spacelike birth orders are related by the canonical final-class archive
interchanger. The exhaustive certificate passes 33,866 births and all 16,932
two-birth squares, including 1,552 with different intermediate rank splits.

This globalization constrains but does not select dynamics. Uniform counting
weights give `r ln 3` fresh entropy, yet an explicit non-Haar `Omega` also
composes exactly. Flat endpoint-potential phases telescope; a nonflat
`2 pi/3` path phase fails by `sqrt(3)`. On arbitrary covers the compatible
local archive must retain the Mayer--Vietoris seam. Its uniform conditional
entropy is exactly `s ln 3`, verified on all 12,769 covers; this is presently
a seam/edge-mode entropy rather than a certified TQFT topological entropy.
The architecture therefore has a coherent all-rank **conditional**
publication functor, while the trigger, `Omega`, and flat phase sector remain
law/state inputs.

The entropy junction then supplies a precise cross-arm statement. Each `F3`
Mayer--Vietoris seam trit equals one `D(Z3)` topological entropy unit:
`ln 3=gamma[D(Z3)]`. This is a conditional pointed-center edge-mode
dictionary, not yet a physical-center derivation.

The same-cover controls show why the wording matters. `C4` has seam one and a
uniform flat-gauge Schmidt spectrum `(1/3,1/3,1/3)`, so both entropies equal
`ln 3`. Connected-overlap `K(2,4)` has seam zero but the same raw Schmidt
entropy. Across all 12,769 four-vertex covers there are 2,274 mismatches; raw
edge entropy is seam plus nonnegative cut excess throughout the census.
Therefore the next fusion/CST junction is no longer a numerical comparison:
it is to thicken these covers to two-dimensional TV regions and test whether
the proper boundary-local subtraction removes the excess and leaves
`s ln 3`.

That subtraction has now been executed, with a necessary normalization
correction. On a two-dimensional `D(Zp)` vacuum, the annular combination
removes all local boundary length and gives `Q_annulus=2s ln p`; it has two
entangling boundaries. A separate disk Kitaev--Preskill tripartite calculation
gives `I3=-ln p`, so `gamma_KP=ln p` and

```text
S_seam=s gamma_KP=Q_annulus/2.
```

All 120 size/thickness/prime/factorization controls pass exactly. Thus the
seam-to-TEE normalization is no longer conjectural **within the conditional
pointed bridge**. What remains conditional is the physical CST-to-`D(Z3)`
functor and the emergence of this two-dimensional vacuum, not the entropy
arithmetic once that bridge is adopted.

The boundary map implementing that bridge is now constructed. Assign
`D(H)=H x H*` to each holonomy ledger. For a restriction `f`, the canonical
coisometry sends flux to `f(x)`, retains only charges of the form `f*(b)`, and
normalizes by the square root of the restriction-fiber size. All 223,705
checked sector compositions close, and candidate pointed `S` plus the
character-transport cylinder `T` compress exactly.

Quantum overlap descent consequently doubles the seam requirement. The full
global double exceeds compatible local doubled data by `2s` trits. The old
holonomy seam `K` repairs only half; lossless gluing also needs its intrinsic
dual provenance `K*`. This gives a single structural explanation for both
entropy normalizations: `K` contributes `s gamma_KP`, while `K x K*` carries
the annular `2s gamma_KP` information. This is an explicit conditional
boundary functor, not yet a CST-derived physical modular/ribbon category.

The physical modular-`S` question now has a scoped no-go. The topological
quarter-turn `J=[[0,-1],[1,0]]` acts on the two torus holonomies and, after a
partial Fourier transform of the longitude, equals the pointed-double
`D(Z3)` modular `S` matrix to `4.22e-16`. This positive control fixes the
meaning of the candidate `S`: it exchanges flux with dual provenance. The
timelike causal boundary, however, has the canonical class `tau` and hence a
distinguished meridian line `ker(tau)`. Every causal boundary endomorphism
preserves that line, whereas `J` and all six of its `GL(2,3)` conjugates have
none. The full line stabilizer has 12 elements; the exact oriented
`tau`-preserving subgroup is the three crown shears already constructed, and
none implements `S`. Therefore full modular covariance cannot be fundamental
at the same boundary scale as durable causal polarization. The remaining
constructive possibility is emergent modular symmetry after polarization
forgetting, not another larger search for a causal automorphism with the same
boundary contract.

That constructive possibility now passes algebraically. Fourier-transforming
the charge coordinate converts `Q_f` into normalized pushforward on a pair of
holonomies, `(x,l)->(f(x),f(l))`. Hence every `Q_f` intertwines the complete
24-element `SL(2,3)` cycle action and remains exactly composable; 1,464 finite
intertwining squares pass below `3.4e-16`. The four causal temporal lines form
one transitive orbit. Their unique positive covariant cap is uniform, and the
corresponding coisometry `E=<u| tensor I` commutes with every boundary map.
Contracting only this contextual line register leaves modular `S` nontrivial;
projecting the whole boundary to mapping-class invariants would instead make
`S` gauge-trivial. The architecture therefore admits a precise
causal-to-topological passage, conditional on a noninvertible
polarization-retirement/evaluation operation. The next physical question is
whether the certified retirement/sink instrument can realize that cap without
violating durable-record unitarity.

The retirement test now gives a split positive answer. The existing immutable
archive can move the temporal-line context out of the active read by the exact
Stinespring reordering `|L,z> -> |z>|L>_sink`. The four-state sink is minimal,
global recovery is exact, and the accessible partial-trace channel is CPTP,
`SL(2,3)` covariant, spectator-local, and natural across all 244 line-resolved
`Q_f` squares. Therefore modular covariance can be a genuine operational
infrared symmetry even though the global append-only state retains the causal
polarization record.

This does not dynamically derive the coherent cap. `E=<u| tensor I` is the
trivial-irrep outcome of a possible covariant boundary measurement; it is
trace-decreasing on general inputs and distinguishes line coherence with an
order-one probability shift. The local retirement law must remain identity on
the unread line by the Bell gate. Consequently the architecture assigns
deterministic operational forgetting to the law and coherent modular
evaluation to a completed-boundary state/outcome. The next integration point
is the existing completed-region decoherence functional, not another local
retirement modification.

That integration now passes with all outcomes retained. The completed boundary
uses the four product effects
`{Pi_u,Pi_perp} x {E_geom,I-E_geom}`. Summing the polarization outcome gives
the ordinary sink trace and previous geometry functional; summing all four
gives the classical decorated-growth diagonal; selecting `Pi_u` on the
uniform-line state gives the coherent modular cap. Strong positivity,
normalization, `SL(2,3)` covariance, 244 `Q_f` Kraus squares, cap/refoliation,
DGC, and spectator pullback all pass on 4,860 state instances. For the uniform
state the complement has zero total probability but remains a nonzero fine
null kernel, so it is not silently discarded. The architecture now integrates
causal retirement and coherent topological evaluation without modifying the
bulk law. Its remaining freedom is genuinely the completed-boundary
outcome/cosmological state, not missing measurement machinery.

The operational continuation gate now supplies the complementary dynamical
theorem.  The completed nine-event support causet has 43 legal next-birth
ideals, grouped into 17 parent-automorphism orbits and 12 CSG precursor
signatures.  After cap histories reconverge to this one decorated state,
ordinary Markov continuation is

\[
 \rho_{\rm cap,future}
 =K_\tau\otimes\operatorname{diag}(p_{\rm CSG}).
\]

Therefore $\Pr(g\mid y)=\Pr_{\rm CSG}(g)$ for every cap outcome and intrinsic
future geometry event.  Across four positive CSG laws and five $\tau$ values,
the largest conditional total-variation residual is $1.27\times10^{-16}$.
Unread CSG recovery, cap/future order independence, intrinsic
coarse-graining, and spectator pullback all pass below $3.4\times10^{-16}$.

This screening persists at every future depth: each causet-plus-ledger Markov
Kraus map is scalar on cap memory, and products stay scalar.  Completed-region
interference consequently has no later geometric effect under the frozen bulk
law.

Publishing the cap outcome would allow classical causal feedback, but it does
not solve selection.  With 17 future orbits and a binary cap result, positive
joint distributions with both marginals fixed already form a 16-dimensional
transportation polytope.  Explicit controls produce 5.8--7.8 percent
conditional shifts while recovering unread CSG exactly.  They are consistent
new response laws, not consequences of $Q_{\rm raw}$.

The present finite architecture is thus a quantum completed-boundary theory
over a classical stochastic bulk.  To obtain quantum bulk geometry, one must
relax the statement that future probabilities factor through the common
current decorated Markov state.  Neither cap reordering, observer unsharpness,
nor further decoration of the same state can evade this theorem.

The conserved-ledger steering control closes one apparent loophole.  The
support cap cannot be canonically coupled to the older Wilson response: public
incidence data and cycle holonomy are independent, with all nine holonomies in
each nine-lift charge fibre.  On the mature carrier where both the cap and
Wilson-conditioned response are actually defined, every one of 60 cap-family
instances instead factors as

\[
 P(y,g\mid s)=\sum_z P(z)P(y\mid z,s)P(g\mid z).
\]

The same nonnegative zero/nonzero Wilson variable works for all cap settings.
The conditioned geometric shifts are real, but they are classical Bayesian
selection; dephasing leaves the record-likelihood contrast unchanged to
`2.22e-16`.  This yields a general obstruction: block-diagonal instruments and
future dynamics that read only a conserved classical ledger cannot produce a
steerable future assemblage.  The next honest quantum-bulk candidate must
propagate a noncommutative memory or supply physical operations between ledger
sectors, not merely condition a classical conserved label.

The completed-carrier commutant classification tests that candidate without
adding a kernel.  On the 72-state raw support carrier, the commutant of the
three causal actions and six associator generators has complex dimension 60:
eight diagonal orbit reads plus 52 coherence-only directions.  It is genuinely
noncommutative—an explicit invariant coherence and orbit projector have
commutator norm one—and its canonical blockwise lift intertwines `Q_raw`
exactly.  Face cylinders preserve the lift.  Noncommutative memory is therefore
kinematically allowed by the frozen composition laws.

It is not dynamically active.  Transport to the common child gauge factorizes
the whole `K_t` segment as a five-sector state tensor `I_72`; every existing cap
acts only on the sector factor.  Conditional internal-state change is below
`3.5e-18`.  A positive coherence-sensitive geometry effect can be constructed
with spectrum `[1/4,3/4]` while remaining invisible to all orbit-diagonal
payload states, but selecting it from a 52-dimensional space and preparing a
detecting coherence are both new choices.  Hence the architecture contains
latent quantum memory, not a derived quantum-memory transfer law.

The invariant center calculation closes the possibility that one matrix block
might nevertheless be distinguished automatically.  The algebra has the
Wedderburn form

\[
 3\mathbb C\oplus3M_2(\mathbb C)\oplus M_3(\mathbb C)
 \oplus M_6(\mathbb C).
\]

All eight central sectors are canonical representation-theoretic objects, but
five are noncommutative and the minimum matrix size occurs three times.  The
checks `sum d_alpha m_alpha=72` and `sum m_alpha^2=60` close exactly, and a
second independent generic central element returns the same block multiset.
Thus symmetry supplies a menu of quantum memories, not a unique memory.  Any
choice among the three qubit blocks, the qutrit block, or the six-level block
requires support locality, scale dynamics, a boundary state, or another named
physical selector.

The complete support-locality ledger removes the first of those possible
selectors.  All 32 tensor supports are legal past-closed precursor ideals.
Every individual top support has only scalar invariant reads.  Noncommutativity
first appears on the unique six-event, cycle-rank-four region containing both
full tops `A+F`, but its regional algebra is

\[
 2\mathbb C\oplus2M_2(\mathbb C),
\]

so even the earliest quantum region contains two qubit factors.  It acts
noncommutatively on four global quantum sectors and gives full control of all
three global qubit blocks at once.  No global central projector is supported
on any proper region; all require the complete nine-event carrier.  Thus these
are closed-cycle quantum memories rather than cut artifacts, but support
locality supplies an operation algebra without selecting the collective sector
or a unique memory channel.

The evaluation-state restriction gate then asks whether “growth from nothing”
selects a state on this first quantum region.  It does not, but the surviving
freedom in the currently reachable orbit-diagonal family is only
one-dimensional.  All eight extremal causal/associator-invariant diagonal
carrier states collapse on `A+F` into two restrictions,
classified solely by whether the parent causal orbit has size six or twelve.
This split has a direct record meaning: size six occurs exactly for aligned
full-top triangle labels `A=F`, while size twelve occurs for `A!=F`; full-top
exchange stabilizes the aligned configurations.  Hence

\[
 x=\Pr(A=F),
\]

equivalently the total weight on the four size-six orbits, and

\[
 \rho_{A+F}(x)=x\rho_6+(1-x)\rho_{12}.
\]

In canonical block order `M1-d8`, `M1-d16`, `M2-d8`, `M2-d16`, the central
weights are

\[
 \left({1-x\over6},{1-x\over3},{1+x\over6},{1+x\over3}\right),
\]

while both conditional qubit spectra are

\[
 \left({2x\over1+x},{1-x\over1+x}\right).
\]

The `x=0` and `x=1` conditional qubits are orthogonal.  Hence the derived
regional algebra does read one linked cosmological coordinate: increasing
`x` transfers weight from the scalar sectors into the quantum sectors and
polarizes both qubit blocks along the same binary axis.  Symmetry reduces the
original seven-dimensional reachable invariant payload simplex to this line
but does not choose a point on it.  Uniform label mixing chooses `x=1/3`; the neutral
causal twirl chooses `x=1`.  These are boundary-state prescriptions, not
consequences of the frozen bulk law.  As a control, unrestricted positive
states in the covariant commutant realize the full nine-dimensional state
space of `2 C + 2 M2`; thus `x` is the only *currently reachable diagonal*
coordinate visible here, not the only quantum state coordinate covariance
allows.

The common-`x` face/composition gate closes the cheap selection route
negatively.  A resolved-newborn `Q_raw` face is unitarily the same complete
carrier and consequently preserves every internal `rho_x`; all five
one-step faces and both routes to all ten three-sector faces close below
`1.4e-17`, including unequal positive sector weights.  The reconstructed `x`
residual is below `2.3e-16`.

Parent-only marginals behave differently and identify the real support of the
coordinate.  Removing `A` or `F` erases it completely: the `x=0` and `x=1`
parent states have trace distance zero.  Removing `P`, `Q`, or `R` retains the
`A+F` relation, and the same endpoints remain at trace distance one.  Hence
`x` is created when the second full top is appended rather than inherited
from either one-top parent alone.

Composition still leaves the full interval.  The complete symmetric
three-label kernel is

\[
 P(\hbox{new}=\hbox{old}\mid\hbox{old})=x,
 \qquad
 P(\hbox{each unequal label}\mid\hbox{old})={1-x\over2}.
\]

It is covariant under simultaneous label permutations and full-top exchange;
forward and reverse append orders give the identical joint distribution and
positive-cone vector for every `0<=x<=1`.  Independent uniform appends would
fix `x=1/3`, but independence is a new dynamics premise.  On one completed
carrier the surviving coordinate can therefore be read either as cosmological
state data or as a repeatable local append coupling; present composition laws
do not distinguish the two.

The minimal shared-record overlap supplies the missing discriminator without
selecting `x`.  Glue `A+F` and `A+G` along `A`.  Common label covariance and
`F<->G` leave four triple-state orbits of sizes `3,6,12,6`.  Fixing both
alignment marginals to `x` leaves a two-dimensional positive extension body.
For

\[
 y=\Pr(F=G),\qquad z=\Pr(A=F=G),
\]

the general state permits `max(0,2x-1)<=y<=1`.  Repeated use of the same
memoryless append kernel selects the maximum-entropy Markov extension

\[
 y_M=x^2+{(1-x)^2\over2},\qquad z_M=x^2,
\]

with `I(F:G|A)=0`.  All 27 triples, six label permutations, leaf exchange,
both leaf append orders, and all three tree roots close exactly.  The pair
`(y,z)` completely tests the Markov reading within this symmetric family.
The `y` read alone is only a falsifier: a non-Markov control at `x=1/2` shares
the Markov `y=3/8` but has `z=0.3` and conditional mutual information `0.0594`.

The proposed three-patch selector has now been put on a legal CST carrier.
Adding one isomorphic full top `G` gives a 10-event, 18-edge causet with cycle
rank nine and a 216-state selected incidence carrier.  The full causal group
has order 36 (`S3_middle x S3_full-top`); all carrier actions close exactly,
and the new full-top symmetry commutes with the inherited `P/Q/R` associator
phases.  Each of `A+F`, `A+G`, and `F+G` is a past-closed six-event region of
cycle rank four.

Geometry alone does not yet license the fixed point.  With the same
global-commutant definition used in the earlier locality census, every proper
pair algebra has dimension one.  Full-top transitivity moves any named pair,
so a pair-supported operator invariant under the complete unlabelled-causet
symmetry is scalar.  The first orbit-closed full-top read is `A+F+G`; its
invariant algebra has dimension 31 and is noncommutative.

There is a precise alternative rather than a contradiction.  Under the
covariant-local-net convention, an algebra need commute only with its region
stabilizer and is transported to other regions by symmetries that move it.
Every pair then recovers exactly `2 C + 2 M2`, and the three copies are
covariant.  This branch can support the all-root Markov equation, but only
after a physical relational anchor is derived for selecting a pair; retaining
the gauge names `A,F,G` is not such a derivation.

The relational-anchor gate shows exactly what is and is not already present.
The resolved newborn qutrit **value** cannot select a full-top pair: the pure
top `S3` acts transitively on pairs and trivially on a detached value, so all
27 deterministic value-to-pair maps fail equivariance.  Covariance leaves
only the uniform POVM `(I/3,I/3,I/3)`.

The direct-sum **sector identity** saying which top was newborn transforms in
the needed three-point representation.  Before quotienting it anchors the
complementary pair without a state choice.  The resulting controlled algebra
on `C3_sector tensor H_AFG` is globally invariant, has dimension ten and
Wedderburn form `2 C + 2 M2`, and closes under all 36 causal actions with zero
residual.

However, the passing raw coisometry identifies those sector copies.  In a
common child gauge its full-top restriction is

\[
 Q_{\rm top}=3^{-1/2}[I\ I\ I].
\]

The intertwiner equation for an anchored operator is equivalent to equality
of its three controlled blocks.  The exact nullspace census reduces the ten
anchored directions to one scalar direction.  Thus the present completed
carrier does not retain the relational reference.  Keeping it would alter the
output law by adding a bounded edge-mode/reference-frame sector; it would not
select a state or a value of `x`.

The frozen collective branch is now classified.  The `A+F+G` commutant has
dimension 31 and Wedderburn form

\[
 4\mathbb C\oplus3M_3(\mathbb C).
\]

Thus the first orbit-closed top region contains three qutrit memory blocks,
not a third copy of the pairwise qubit.  Its unrestricted covariant positive
state space has affine dimension 30.

The minimal six-sector resolved append extension has exact 216-dimensional
unitaries in every missing-axis sector and a `216 x 1296` raw coisometry with
residual `2.22e-16`.  This is full state acceptance, not state preparation.
Starting from the presently certified diagonal decorated-growth payloads and
twirling causally, the 14 full-carrier point orbits restrict to three and only
three collective states.  They are classified by the equality partitions
`[3]`, `[2,1]`, and `[1,1,1]` of the top qutrit labels and span a
two-dimensional simplex.

With `z=Pr(A=F=G)` and `x` the average of the three pair-alignment
probabilities, the exact prepared-diagonal region is

\[
 0\le z\le x\le{1+2z\over3}\le1.
\]

The independent-uniform and neutral prescriptions occupy `(x,z)=(1/3,1/9)`
and `(1,1)`, respectively.  These coincide with the two all-root pair-Markov
fixed points, but the full two-simplex remains allowed and no present growth
map chooses either coordinate.  Coherent collective states are covariant and
accepted by the law, but are not generated from the certified diagonal
preparation without an additional newborn-state or coherence-transfer rule.

The legal fourth-top carrier and its marginal map now constrain this state
simplex.  Adding `H` gives 11 events, 21 Hasse edges, cycle rank 11, carrier
dimension 648, and an exact `S3_middle x S4_top` action of order 144.  Four
exchangeable equality-count masses `(u,v,w,t)` map to the three-top masses by

\[
 a=u+{v\over4},\qquad
 b={3v\over4}+w+{t\over2},\qquad
 c={t\over2}.
\]

The exact extension condition is `b>=c`, equivalently `6x-5z>=1`.  It removes
the all-distinct vertex and reduces the prepared-state area from `1/6` to
`1/12`.  A generic allowed point still has a one-dimensional extension fibre,
so this is consistency rather than dynamics.

Exhausting all count partitions through `n=60` gives nested triangular hulls.
Their exact infinite-exchangeable limit has vertices

\[
 U_3=(1/3,1/9),\quad U_2=(1/2,1/4),\quad U_1=(1,1),
\]

and area `1/36`.  The limiting inequalities follow analytically from
`x=sum p_i^2`, `z=sum p_i^3`, positivity, Schur's inequality, and
`e2>=9e3`; the finite census verifies convergence rather than defining it.
The area contracts by a factor six relative to three tops, but the affine
dimension remains two.  `U2` is the newly exposed latent-pair phase: it is
fully exchangeable after averaging over the active label pair, yet is not an
all-root memoryless Markov state.

Finally, the pair-interaction graph is `K3`, but the actual nerve of the three
pair event regions is a filled 2-simplex: their triple intersection is the
common root-plus-three-middle causal base.  Its first Betti number is zero.
Thus `x^2+(1-x)^2/2=x` is a graph-level reusable-factorization condition, not
a homological consequence of an unfilled overlap cycle.

The subsequent cluster/extremality gate shows why no further conclusion can
be read from `(x,z)` alone.  For de Finetti frequency vector `p`, separated
equality blocks obey

\[
 \langle E_{12}E_{34}\rangle_c=\operatorname{Var}_\mu(q_2),\qquad
 \langle T_{123}T_{456}\rangle_c=\operatorname{Var}_\mu(q_3),
\]

where `q2=sum p_i^2` and `q3=sum p_i^3`.  An extremal orbit phase and a
nontrivial mixture of `U3`, `U2`, and `U1` were constructed with exactly the
same `(x,z)` but different separated four/six-top correlations.  Physical
exchangeable tail clustering therefore removes mixtures of inequivalent label-frequency
orbits, but leaves the two-dimensional extremal phase space `Delta_2/S3`.
It does not exclude the latent-pair phase `U2`.

This is an ergodicity/tail-triviality statement, not yet a macroscopic
spacetime cluster theorem: the top blocks share a causal base and the current
construction supplies no distance parameter to take to infinity.

Raw-label occupancy clustering selects the classical `U3` shadow inside the
diagonal sector, with order parameter `(3x-1)/9`, but the raw label is not
invariant under the present causal automorphism action.
That stronger rule is an unbroken-reference-frame condition, not a derived
CST observable.  Moreover the audited `Q_raw`, sector-factorized `K_t`, and
cap conditioning preserve arbitrary internal states to machine precision;
they do not secretly impose extremality or clustering.

This result concerns the diagonal exchangeable equality sector only.  It
does not select or classify the larger coherent state space of
`4 C + 3 M3`.

The quantum-exchangeable gate supplies that missing classification.  The
actual three-top causal permutation group is exactly the canonical
`S3_label x S3_top` action on `(C3)^tensor3`.  Its invariant algebra is the
certified `4 C + 3 M3`, and the repeated-top commutants have dimensions
`2,10,31,90` through four tops.  All partial traces close to residual at most
`2.22e-16`, while an explicit generic coherent orbit phase extends
consistently through the same tower.

Quantum de Finetti therefore applies on this branch.  An extreme causally
invariant sequence is the uniform `S3` orbit of one qutrit density matrix
`sigma`, so the coherent phase space is `D3/S3`, generically eight real
dimensions.  Its classical diagonal shadow is `Delta2/S3`; the generic
coherent fibre has six further dimensions.  Restrictions of positive
product-orbit phases have full affine rank 30 in the three-top covariant
algebra.  Extendibility changes the nonlinear state geometry, not its affine
dimension.

Most importantly, even an unbroken raw label frame leaves

\[
 \sigma_s=sP_+ + {1-s\over2}P_\perp,
 \qquad 0\le s\le1.
\]

Every `sigma_s` has the same uniform diagonal and hence the same classical
`U3=(1/3,1/9)` equality data.  The invariant projector `P_+` distinguishes
them with expectation `s`.  The old independent-uniform state is `s=1/3`;
the old coherent-uniform vector is `s=1`; their three-top trace distance is
`26/27`.  Thus `U3` names a classical shadow, not a unique quantum state.

The cone-selection gate finally checks whether the already-constructed
positive evaluation resolves this `s=1/3` versus `s=1` fork.  It does not.
The certified cone is a history/shape-multiplicity state and its qutrit map is

\[
 Q=\langle\Omega_{\rm history}|\otimes I_3.
\]

For every reflected-positive history kernel `K_t` and every internal state
`sigma`, normalized contraction returns `sigma` unchanged.  Twelve controls
give worst residual `5.55e-17`; the inherited growth square and cap maps also
transport every `sigma` exactly.

The full 216-carrier positive cone does restrict to the coherent endpoint
`s=1`, while the uniform resolved-label mixture restricts to `s=1/3`.  These
are two different internal extensions of the certified history cone.  The
former coherently sums decoration alternatives; the latter retains or
dephases their records.  Reflection positivity in the history factor does not
choose this internal record policy, and equating history visibility with
internal visibility would be a new law.

The subsequent internal-record audit finds no hidden environment that would
choose the dephased lift.  The one-top invariant algebra is only

\[
 \mathcal A_1=\mathbb C P_+\oplus\mathbb C P_\perp.
\]

The three raw-label projectors are noninvariant and all restrict to `I3/3`;
there is no invariant three-outcome label PVM.  Relational pair/triple
equality is lawful but independent of `s`.  Reconstructing the actual
history-cone contraction gives the identity qutrit channel on every matrix
unit, with Choi partial-transpose minimum `-1/3`; it is not an
entanglement-breaking record channel.  Causal twirling measures only the
trivial-versus-standard irrep sector and leaves every `sigma_s` fixed.

An exact `S3`-equivariant pointer can be added by
`|a> -> |a>_system |a>_record`.  Tracing it dephases perfectly and sends the
coherent endpoint to `s=1/3`, but the pointer is a new durable output factor.
Its mathematical availability does not put it in the growth law.  Conversely,
the pointer's absence does not imply a singlet Gauss constraint: the current
covariance/commutant theory admits both `P_+` and `P_perp` sectors.

The Gauss-versus-covariance cap gate tests whether closed-cap naturality closes
this last fork.  It does not.  Existing `Q` is a `3 x 12` equivariant transport
map from history times internal qutrit back to the internal qutrit.  It
intertwines both irreducible sectors exactly, and a state wholly supported on
`P_perp` survives cap conditioning to residual `5.55e-17`.

A genuinely scalar amplitude cap `epsilon:C3->C` invariant under label `S3`
is unique at one top and equals `<+|`; it annihilates `P_perp` and would force
`s=1` if imposed as deterministic closure.  But it is not among the existing
caps.  At multiple tops even label-plus-refoliation invariance is nonunique:
the scalar-cap dimensions are `1,2,3,4` for one through four tops.  At three
tops the three equality-partition orbit sums are independent invariant cap
rays.  The coherent product cap chooses squared orbit weights
`(1/9,2/3,2/9)`, but only an additional strict monoidal rule selects that
superposition.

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

state-sector conclusion:
    append/cap does not imply clustering or extremality
    equality tail clustering removes mixtures but leaves Delta_2/S3
    U2 remains an admissible clustered phase
    the coherent extremal phase space is D3/S3, not Delta2/S3
    even an unbroken label frame leaves the one-parameter sigma_s family
    U3 is a classical equality shadow, not a unique quantum state
    the certified history cone acts as identity on sigma and selects neither
    s=1/3 is the recorded-label lift; s=1 is the coherent-internal lift
    no current invariant register records three raw label values
    a covariant pointer can dephase them, but adding it is new dynamics
    no pointer does not yet imply the closed-universe singlet constraint
    existing cap naturality transports both trivial and standard sectors
    a scalar singlet cap or strict monoidality would be new axioms
    [sigma] in D3/S3 is irreducible state input under the frozen laws

decide next:
    stop seeking unique-state selection from the frozen local laws.  Package
    the minimal theory as fixed append/coherence laws plus one global quantum
    phase [sigma] in D3/S3.  Do not add further state-selection axioms merely
    to obtain a unique vacuum.  Package the finite theory with its explicit
    boundary-state input, then classify which already-derived collective
    observables and interference experiments distinguish phases.  Only after
    that prediction ledger is complete should a benchmark state (for example
    s=1/3 or s=1) be chosen for continuum experiments, with its status named.
```

That is the shortest honest route from the present CST construction toward a
toy theory deserving the name quantum gravity.

## Operational phase response

The resulting boundary-state freedom is observable rather than merely formal.
For the unbroken family, the lawful one-top projector `P_+` has expectation
`s`, so it separates the recorded endpoint `s=1/3` from the coherent endpoint
`s=1` without a named-label frame.  Pair equality remains `1/3` and triple
equality remains `1/9`; these classical reads are genuinely blind to the
coherent coordinate.  Swap and symmetric-cycle reads instead give

\[
 \operatorname{Tr}(\sigma_s^2)
 =s^2+{(1-s)^2\over2},\qquad
 \operatorname{Tr}(\sigma_s^3)
 =s^3+{(1-s)^3\over4}.
\]

For a generic phase in `D3/S3`, the complete invariant response has local
differential ranks `1`, `7`, and `8` at one, two, and three tops.  Thus three
tops are the first locally tomographically complete depth.  This is witnessed
by two positive, non-`S3`-equivalent states whose complete one- and two-top
responses agree to `3.28e-13`, while their three-top trace distance is
`0.01499`; the optimal separating projector belongs to the certified
three-top commutant.

The distinction remains boundary-only in the frozen model.  `K_t`, `Q`, and
the current caps transport `sigma` as an identity factor and hence have no
phase response in visible growth probabilities.  The finite theory therefore
makes a sharp collective-interference prediction while still lacking a
derived channel from that response into scalable causal geometry.

The direct cubic-to-geometry bridge gate proves that ordinary coarse-graining
cannot supply that channel.  On the seventeen intrinsic next-geometry orbits,
the inherited Markov POVM is

\[
 E_g=p_{\rm CSG}(g)I_{27}.
\]

It has phase-response rank zero.  Composing it with any stochastic geometry
coarse-graining remains state independent, so no reblocking or change of
geometric resolution can reveal the cubic phase.  The previous conditioned-
future census and the new channel calculation agree to worst TV below
`1.7e-16`.

This is a selection obstruction, not a positivity obstruction.  Perturbing
two geometry effects by the centered symmetric three-cycle produces positive,
normalized, fully covariant phase-sensitive POVMs with order-`0.04` response.
But normalized covariant seventeen-outcome POVMs have 496 local directions;
even fixing the complete CSG output on one reference phase leaves 480.  The
effect direction, geometry-output direction, and coupling scale are all new
data.  Therefore a phase-to-causal-geometry bridge requires either published
classical feedback or a selected non-Markov whole-history law.  It cannot be
obtained by renaming a decoration observable as geometry or by further
coarse-graining the frozen Markov channel.

The minimal whole-history Gram proposal then tests that last option directly:

\[
 D_\sigma(h,h')=\sqrt{p_hp_{h'}}
 \operatorname{Tr}(\rho_\sigma V_{h'}^\dagger V_h).
\]

Although this is strongly positive automatically and preserves every fine CSG
diagonal entry, it is not a normalized decoherence functional.  On a complete
two-history sample its total measure is

\[
 1+2\sqrt{p(1-p)}\operatorname{ReTr}
 (\rho_\sigma V_1^\dagger V_0).
\]

Thus fixed diagonal plus normalization forces the real interference term to
zero.  With the cubic three-cycle control and shape weights `(1/4,3/4)`, total
measures range from `1.0962` to `1.8660`; state-dependent normalization then
changes the CSG diagonal by `0.0658` to `0.3481`.

Splitting the cross term with opposite signs between two complementary cap
outcomes gives positive, normalized, cylindrically consistent kernels.  Their
probabilities distinguish the phase, but summing over the cap restores
`diag(1/4,3/4)` exactly.  This is the already-understood completed-boundary
quantum instrument, not future geometric backreaction.  Moreover the derived
transport inventory contains no nonidentity shape-relative cubic `V_h`:
common-future holonomy is flat, neutral Wilson memory factorizes, projective
exchange transport has only arm-diagonal invariant reads, and current `Q`/cap
maps are identity on the qutrit.  A viable non-Markov theory must therefore
derive a complete family of class operators before inserting the state; an
operator Gram ansatz alone does not supply the missing law.

## Classical-record feedback composition

The constructive converse is now explicit.  Compose the licensed invariant
effect `P_+` with its complement as a publication instrument, transport its
two-valued outcome `y` as a durable decoration, and allow a causally later
intrinsic core/full CSG block to read that decoration.  No cap record is
identified with Wilson holonomy; they are separate registers on one serial
decorated carrier.  With `s0=1/3`, write

\[
 q_+=p_0+\gamma(1-s_0),\qquad
 q_\perp=p_0-\gamma s_0,
\]

where `p0` is the undeformed CSG core fraction.  Since
`Pr(y=+|sigma_s)=s`, marginal future growth obeys

\[
 q_{\rm core}(s)=p_0+\gamma(s-s_0).
\]

On all four tested positive CSG coupling families, both record branches are
positive and normalized, the same `Q_y` is used on both peer decompositions,
nonreading Bell ratios are record independent, responsive precursors are
automorphism invariant, and probability and amplitude cylinders sew to at
worst `3.47e-18`.  At 80% of the positive response range the largest
whole-geometry total-variation shift is `0.14178` between `s=0` and `s=1`, or
`0.09452` between `s=1/3` and `s=1`.  The reference state `s=1/3` recovers the
ordinary CSG law exactly.

This closes the existence question but not the selection question.  The full
law factors exactly as

```text
quantum phase -> published classical record -> causal geometry,
```

and `I(phase:geometry | record)=0`.  The frozen architecture neither performs
the measurement nor publishes its result, and it selects neither `gamma` nor
the responsive block.  Thus record publication plus feedback is the minimal
admissible extension, not a theorem of the old axioms.  Direct coherent
backreaction remains excluded; classical-channel backreaction is now a
machine-checked construction.

## Publication naturality and deeper cylinders

The record is now verified as an interface object rather than a bit inserted
between two otherwise unrelated formulas.  Branch by branch for `P_+` and
`P_perp`, publication commutes with every tested unrelated CSG growth
isometry and with the certified completed-boundary cap

\[
 V_{\rm grow}=V_{\rm shape}\otimes I_3,
 \qquad
 Q=\langle\Omega_{\rm history}|\otimes I_3.
\]

The publication/growth residual is zero, the publication/cap residual is
zero, and conditioned cap states agree to `5.55e-17`.  All 24 permutations of
the four-sector history factor preserve the square, containing the existing
refoliation action as a subgroup.

Transporting one record, rather than independently sampling a fresh record at
each descendant, is essential.  The durable model assigns zero probability
to conflicting descendant records; independent resampling would assign
`2s(1-s)`, equal to `4/9` at `s=1/3`.  Likewise a birth outside the causal
future of publication is exactly record blind.  Illegally applying feedback
there produces whole-kernel TV shifts from `0.00556` to `0.14178` across the
four CSG controls and is explicitly rejected by register-aware locality.

A complete binary core/full census through four appended births evaluates
224 record-resolved histories.  For fixed core count all birth words reach one
final relation class; base automorphisms and same-type newborn permutations
remain exact symmetries.  Record-resolved probabilities, amplitudes,
record-marginal probabilities, and two-component record amplitude vectors sew
with worst residual `3.47e-18`.

The finite functorial conclusion is therefore stronger:

> Given one causally published invariant record, the classical-channel
> response extends consistently over the tested append/cap history category.

Local consistency is no longer the immediate bottleneck.  Selection of the
publication event, response function, and strength remains open, as does an
all-causets or continuum theorem.

## All-depth closure and the sourcing distinction

For the repeated core/full module, finite-depth testing can now be replaced by
an exact theorem.  If a word has length `d`, contains `k` core births, and all
descendants carry the same record `y`, then

\[
 P_y(w)=
 {B^d q_y^k(1-q_y)^{d-k}\over
  \prod_{j=0}^{d-1}\lambda(6+j,0)}.
\]

The responsive signatures and raw pair total `B` are stage invariant because
both precursors remain subsets of the original six-event parent; the
denominator depends only on stage.  Consequently the probability, its positive
square-root amplitude, and every record marginal depend only on `(d,k,y)`, not
birth order.  A 2,040-word structural audit through depth eight finds zero
signature drift and one final relation class per `k`, while actual kernels
match the formula to `3.47e-18`.  Thus deeper cylinders cannot select
`gamma` in this module.

The canonical invariant unsharp publication family

\[
 E_+(\mu)={1-\mu\over2}I+\mu P_+,
 \qquad 0\leq\mu\leq1,
\]

adds a genuine tradeoff classification.  Its record response has slope `mu`,
its equal-prior sector information is
`1-H2((1-mu)/2)`, and it attenuates generic trivial/standard inter-sector
coherence by `sqrt(1-mu^2)`.  Positivity of the feedback kernels gives

\[
 |\gamma|\leq\mu,
 \qquad
 D_{\rm generic}\geq1-\sqrt{1-\gamma^2},
\]

with stronger CSG-family-dependent bounds.  The previous response strengths
require `mu>=0.75` in three controls and `mu>=6/7` in the fourth.

This still does not select `gamma`.  More importantly, every state in the
unbroken family `sigma_s` commutes with `P_+`; the nonselective publication
channel fixes it exactly.  The order-`0.1` geometry response therefore reads a
QND invariant sector population, not a noncommutative phase coordinate.  A
generic state with inter-sector coherence does pay the disturbance cost, but
the present geometry law is blind to the additional two- and three-top
coordinates.

The next quantum-sourcing gate must therefore use the smallest genuinely
noncommutative two- or three-top invariant instrument.  If no nonzero
record-local, cap-natural response survives there, the model will have proved
that causal geometry sees only the classical center.  If one survives, that
will be the first genuine quantum-coherence source for live geometry.

## Earliest noncommutative source

The two-top gate gives a qualified positive answer.  Let

\[
 |E\rangle={|00\rangle+|11\rangle+|22\rangle\over\sqrt3},
 \qquad
 |U\rangle={\sum_{a\ne b}|ab\rangle\over\sqrt6},
\]

and form the reflection-real bridge

\[
 C=|E\rangle\langle U|+|U\rangle\langle E|,
 \qquad F_\pm={I\pm C\over2}.
\]

The partition vectors and effects are invariant under simultaneous label
`S3` and top swap.  Nevertheless
`||[F_+,P_equal]||_max=0.11785`, so this is a genuine matrix-block read rather
than an element of the classical center.  `C` has exactly zero computational-
basis diagonal; every raw-label classical mixture gives `Pr(+)=1/2`.

Across the unbroken `sigma_s` family the response spans `0.58926` and the
nonselective trace disturbance reaches `1/6`.  An anisotropic state with the
same one-top coordinate `s=1/3` as the maximally mixed state changes the bridge
probability by `0.04243`.  Thus the source detects a two-top coordinate absent
from the complete one-top central read.

After publication at a boundary containing both tops, the record composes
with the same constant-total CSG response.  Unrelated-growth and completed-cap
naturality residuals vanish, nonreading Bell ratios remain record independent,
and probability/amplitude cylinders sew.  The largest full-geometry TV is
`0.05570`; the equal-`s` control alone produces TV `0.00401`.

The qualification fixes its locality class.  Two invariant states can have
identical one-top marginals while their bridge probabilities differ by
`0.31427`, and the best factorization of the Lüders channel through one-top
partial trace has max residual `0.06509`.  The instrument therefore cannot be
moved through a cap which removes one of its own support tops.  This is not a
Bell violation because the read has changed; it proves that the source is
irreducibly collective.

The resulting hierarchy is

```text
one-top central source       local, QND, all-depth
two-top bridge source        collective, disturbing, noncommutative
published feedback           local to descendants of the joint record
```

Geometry is therefore not restricted to the classical center, but genuinely
quantum sourcing currently exists only at a completed common-future boundary.
The next scalability gate is an overlapping three-top square: two bridge
publications sharing one top must produce compatible records without order
dependence or ancestral remeasurement.

## Overlapping noncommutative sources

The overlap gate separates local reuse from global compatibility.  On three
tops,

\[
 C_{12}=C\otimes I_3,
 \qquad C_{23}=I_3\otimes C,
\]

are label covariant and exchanged by top reflection, but
`||[C12,C23]||_max=1/9`.  Sequential Lüders publications therefore do not
define a refoliation-independent overlap law.  At full strength their record
distributions differ by TV `0.02619` and their final states by trace distance
`0.05283`; every tested positive unsharp strength remains order dependent.

Statistical compatibility survives through a new three-top context.  The
Jordan family

\[
 G_{ab}={1\over4}\left[
 I+a\mu C_{12}+b\mu C_{23}
 +{ab\mu^2\over2}\{C_{12},C_{23}\}
 \right]
\]

has exact unsharp pair marginals and remains positive through the certified
threshold `mu=0.84609`.  At `mu=0.83763` it retains `83.76%` of both bridge
signals, full-geometry TV `0.04665`, and equal-`s` TV `0.00336`.  Once the two
records exist, their classical feedback products commute exactly.

This is not a repair of the local instruments.  The Lüders update of the four
joint effects, marginalized to either record, differs from the corresponding
standalone pair branch by max superoperator residual `0.04744`.  The global
POVM preserves observable statistics but changes how the shared top is
disturbed.  It is therefore a new contextual three-top publication law.

The architecture must choose between two claims:

```text
reusable overlapping pair collapses    rejected
contextual completed-region records    viable at three tops
```

The quantum publication layer is consequently better viewed as a net of
compatible completed-region instruments or whole-region class operators, not
as independently repeated local Lüders measurements.  Geometry feedback can
remain descendant-local after publication.  Scalability now requires a
four-top associativity/refinement condition for the overlapping three-top
contexts `(123)` and `(234)`.

## Four-top associative effect net

That condition passes for the recursive Jordan law.  Write

\[
 F^{a}_{ij}={I+a\mu C_{ij}\over2},\qquad X\circ Y={XY+YX\over2}.
\]

The two four-top bracketings

\[
 H^{L}_{abc}=(F^{a}_{12}\circ F^{b}_{23})\circ F^{c}_{34},
 \qquad
 H^{R}_{abc}=F^{a}_{12}\circ(F^{b}_{23}\circ F^{c}_{34})
\]

agree to machine precision for every tested strength.  This is structural:
the Jordan associator is a double commutator involving the two outer effects,
and `[F12,F34]=0` because their supports are disjoint.  Summing over `c`
recovers the `(123)` joint law and summing over `a` recovers the `(234)` law,
with residual `5.55e-17`.

The common eight-outcome POVM is positive through `mu=0.783270524`, retaining
`92.58%` of the three-top positivity window.  At the interior test strength
`mu=0.775438`, it retains whole-geometry TV `0.04319` and equal-`s` TV
`0.00311`.  The noncommutative source has therefore passed its first genuine
context-gluing square at the level of probabilities.

Two qualifications remain load bearing.  First, the global Lüders update does
not marginalize to either three-top Lüders instrument; an invariant-state
witness has unnormalized branch trace distance `0.03682`.  Second, the
marginal constraints do not uniquely select `H`: a fully symmetrized triple
product is another common refinement in a smaller positivity window.  The
recursive law is selected by the explicit associativity prescription, not by
the two marginals alone.

```text
four-top effect/probability gluing       passed
four-top reusable local collapse gluing failed
uniqueness from overlap marginals        failed
```

The emerging quantum layer is thus a coherent net of completed-region effects
or class operators, followed by descendant-local classical feedback.  It is
not a lattice of independently reusable local collapses.  The next coherence
gate is five tops: compare the full pentagon of recursive bracketings and test
whether a nonzero common positivity window survives.

## Five-top pentagon and the path theorem

The five-top gate closes the full Stasheff pentagon.  For the four adjacent
record effects `A,B,C,D`, all five binary bracketings agree to residual
`2.78e-17`.  Every edge of the pentagon is a reassociation
`(X o Y) o Z = X o (Y o Z)` in which `X` and `Z` occupy separated path
intervals.  They commute, so the Jordan associator vanishes.

This is not merely a depth-five observation.  Any two binary bracketings of a
path are connected by such tree rotations.  Hence recursive Jordan grouping
coherence holds at every path depth.  What remains depth dependent is
positivity, not associativity.

The common sixteen-outcome five-top POVM is positive through
`mu=0.755781272`, retains `96.49%` of the four-top window, and has both
four-top end contexts as exact marginals.  At `mu=0.748223459`, it retains
whole-geometry TV `0.041674` and equal-`s` TV `0.003001`.  The positivity
threshold sequence is

```text
adjacent records       1          2          3          4
mu threshold       1.00000    0.84609    0.78327    0.75578
```

The global Lüders instrument again fails to recover the smaller context
instruments after marginalization; the five-to-four-top state witness is
`0.02786`.  The stable object remains the effect/probability net.

Consequently, a six-top associativity census is unnecessary.  The next path
question is the large-depth positivity limit.  The next genuinely new
coherence question is the first branching support graph, where separated
outer subproducts need not commute.  Together these decide whether the source
is only a coherent one-dimensional context chain or a causet-wide quantum
effect net.

## Path-positivity scaling

The positivity question now has an exact matrix-free recursion.  Removing the
irrelevant normalization with `K_n=2^n H_n`, appending record `n` gives

\[
 K_n=K_{n-1}+{\mu s_n\over2}\{K_{n-1},C_n\}.
\]

This acts directly on batched site tensors, avoiding the rapid fill-in of an
explicit matrix.  Dense and matrix-free minimum eigenvalues agree within
`1.85e-15` on the validation cases.  The certified/controlled threshold tower
is now

```text
adjacent records       1          2          3          4          5          6
mu threshold       1.00000    0.84609    0.78327    0.75578    0.73849    0.72868
```

All outcome signs are exhausted through five records, and the all-plus sector
is limiting at every exhaustively tested depth.  All-minus, alternating, and
single-flip controls remain positive inside the six-record boundary.  At the
deepest safely interior point, maximum whole-geometry TV is still `0.04018`.

Simple nonzero-limit fits give an envelope `[0.66391,0.72718]`.  The best fit
forced to decay to zero has RMSE `0.00464`, versus `0.000181` for the best
nonzero-limit fit.  This is substantial evidence that the positivity window
survives with order-one strength, but it is not an infinite-depth theorem; six
points cannot exclude a later crossover.

The path ledger is therefore

```text
grouping coherence at all depths       proved
positivity through six records         numerically certified/controlled
nonzero infinite-depth positivity      supported, not proved
```

The next mathematical target is a rigorous transfer-operator lower bound or
exact fixed point.  The next causet structural target remains the smallest
branching support graph.

## Bounded-incidence colored compatibility theorem

The attempt to turn the recursive-Jordan extrapolation into a theorem exposed
two obstructions: the bridge has full operator-Schmidt rank, and the minimum
scaled eigenvalue at the plausible `mu=1/sqrt(2)` point shrinks with depth.
No uniform recursive-Jordan lower bound is currently proved.

A different refinement law does admit an exact all-depth certificate.  Give
each bridge support a proper edge color.  Choose one of `k` colors uniformly,
sharply publish every mutually disjoint bridge of that color, and publish fair
independent records on all other supports.  Each branch is a product of
commuting positive effects; their mixture is positive and normalized.  Every
single bridge is measured in one branch and fair in `k-1`, so its marginal is

\[
 E_i^{s_i}={I+s_i C_i/k\over2},\qquad \mu={1\over k}.
\]

A fixed palette also makes restriction exact: forgetting a record removes
either one binary POVM factor or one fair factor.  Recoloring smaller regions
would break this cylinder and is therefore forbidden.

For a path, two permanent colors give `mu=1/2` at arbitrary depth.  The dense
controls through four records have exact normalization and marginals, and the
four-to-three restriction residual is zero.  This law differs from the
recursive Jordan law by `0.00547` at the same strength; it is a new compatible
scheduling law, not a proof about the prior ansatz.

The first branching support also passes.  Three bridges sharing one top use
three colors and give exact `mu=1/3` marginals, leaf-permutation covariance,
and retained geometry TV `0.01857`.  Branching reduces guaranteed strength but
does not eliminate noncommutative sourcing.

For maximum incidence `Delta`, a completed simple support graph has an offline
proper palette of at most `Delta+1`, hence

```text
mu >= 1/(Delta+1).
```

For permanent append-only coloring without recoloring, a new edge sees at
most `2(Delta-1)` forbidden colors.  A palette of `2Delta-1` therefore gives

```text
mu >= 1/(2Delta-1).
```

This is a direct structural bridge between bounded incidence and durable
memory: the permanent color is a monotone support-register decoration, and
bounded local conflict prevents the compatible quantum signal from vanishing
with universe size.

The theorem establishes existence, not selection.  A fixed coloring is
covariant as part of the decorated causet; it is not automatically a canonical
function of the undecorated causet.  The next gate is whether append-only CST
growth can create the coloring covariantly and whether the global color-choice
record satisfies register-aware Bell causality.

## Append-only coloring and the schedule register

The coloring/Bell gate gives a conditional pass and locates the exact
coordination boundary.  A new support reads only the colors incident at its
two endpoints and chooses uniformly from the fixed palette complement.  This
transition is natural under endpoint exchange, support automorphisms, and
palette permutations.  Its edge-to-color write is immutable.

For disjoint read closures, two writes commute exactly, disjoint spectators do
not alter the transition law, and the colored maps merge by union.  Thus the
permanent coloring is literally a grow-only CRDT on the domain where
register-aware Bell causality says the operations are independent.

The overlapping control is deliberately negative.  Two new edges sharing a
support, with asymmetric pre-existing color constraints, produce greedy-order
TV `0.25`.  A uniform jointly proper pair assignment restores exchange
covariance but differs from either sequential law by TV `1/6`.  Overlap must
therefore be physically serialized or assigned by a contextual transaction;
it cannot be refoliated as two reusable local writes.

The quantum spectator gate passes.  On the four-record path, marginalizing all
unread records reproduces the local `mu=1/2` bridge effect exactly, and the
subsequent geometry Bell-ratio residual is `5.55e-17`.  Conditioned spectator
or scheduling data enlarge the declared read closure rather than silently
changing the local law.

The uniform color schedule is not causally empty.  Its two normalized branches
reconstruct the colored POVM exactly, and even on a product phase the common
schedule produces nonzero distant record mutual information.  Consequently
`lambda` must be represented as an explicit durable common-cause register in
the shared causal past.  Without that register, “choose one color globally”
would be an unexplained nonlocal coordination rule.

```text
permanent disjoint color writes       CRDT / Bell / refoliation pass
overlapping color writes              transaction or serialization required
unread quantum spectators             Bell pass
uniform color schedule                shared-past register required
```

The remaining foundational choice is the location of `lambda`.  A single
genesis or boundary seed gives exact global cylinders but adds a cosmological
state variable.  Component-local seeds look more local but need a certified
merge rule when support components later join.  This genesis-versus-component
merge square is now the next gate.

## Genesis schedule versus component merges

The minimal merge square selects sharply between the two placements.  Start
with two disconnected color-0 bridge supports and later add a color-1
connector.  If a single `lambda` was already shared in the genesis/boundary
state, both the unconditioned and branch-resolved connector cylinders close
exactly.

If the two components instead carried independent schedules, their old joint
POVM is the product of two `mu=1/2` effects.  The restriction of the homogeneous
post-merge law is the correlated shared-`lambda` POVM.  These differ by max
effect residual `0.003472`; on the coherent product phase their outcome laws
differ by TV `1/9`.  No future connector kernel can repair this mismatch
without changing an already published marginal.

A component-local no-rewrite repair does exist.  Retain both old schedules and
publish the connector sharply only when both adjacent old supports are in
their fair branches.  The eight effects are positive, normalized, reflection
covariant, and preserve the old independent-component cylinder exactly.  But
the connector has only `mu=1/4`, reducing its geometry TV from `0.02785` to
`0.01392`, and both schedule ancestors remain part of the future read state.

```text
one genesis/boundary lambda    homogeneous mu, exact merges, bounded memory
independent component lambdas  cannot become the homogeneous law
no-rewrite local merge         exact but weaker and accumulates ancestry
```

Within the colored scheduling family, one global palette-phase register is
therefore the minimal homogeneous bounded-memory choice.  It is an ordinary
common cause, not a Bell violation, but it correlates disconnected components:
the test old-record mutual information rises from zero for independent seeds
to `0.05516` bits for the shared seed.

This identifies `lambda` as boundary-state freedom rather than a local growth
coupling.  The next unification test is whether it can be identified with an
already existing conserved or boundary sector—the incidence/homology ledger,
a palette character, or the cone-completion evaluation state—rather than
postulating an independent cosmological variable.

## Existing-sector identification of the schedule

The unification gate separates an exact algebraic match from physical register
availability.  Exhaustive finite-group enumeration gives

```text
|Hom(Z3^2,Z2)| = 1       (only the trivial map)
|Hom(Z3^2,Z3)| = 9       (eight nontrivial characters).
```

Thus the path-optimized binary schedule cannot be a nontrivial conserved read
of the present odd-order ledger.  A ternary palette phase can.  In the marked
Hesse summand the character `lambda(a,b)=b` is invariant under the certified
causal middle swap, is uniform on the uniform ledger state, and survives the
direct-sum spectator pushforward.  Resolving the colored branches by this
character reproduces the three-color law exactly.

The resulting effect net is positive, normalized, and append/restriction
consistent with

```text
mu = 1/3,
maximum whole-geometry TV = 0.0185658.
```

This retains exactly `2/3` of the binary schedule's signal and also handles the
three-leg star without changing palettes.

The strict physical identification nevertheless fails under the frozen
architecture.  The actual homology qutrit first exists at stage four; using it
at genesis would preallocate future topology.  The constructive history cone
is `<Omega_history| tensor I3` and transports every internal qutrit state
without selecting or generating a schedule.  Finally, every admissible
`sigma_v` has a uniform raw-label diagonal, so its label would produce the
right ternary schedule, but durable classical publication dephases
`sigma_v -> I3/3`.  At the coherent endpoint the trace distance is `2/3` and
`s` falls from `1` to `1/3`.

The surviving alternatives are therefore:

```text
preserve the free quantum phase:
    retain lambda as one explicit classical coordinate of the global state

avoid a second state coordinate:
    choose the recorded-label lift s=1/3 and use that same durable label as lambda
```

The second option is an economical absorption, but it selects the record
policy and removes the coherent internal phase.  A state-preserving instrument
with three effects `I3/3` does not improve the situation: it contains no qutrit
information and is merely an independent uniform coin written as an
instrument.  Hence the positive unification is a common `Z3` language, not a
zero-cost identity of physical registers.

## Coherent schedule-pointer audit

The nearest proposed escape is to retain the qutrit label coherently in the
schedule pointer,

\[
V|a\rangle=|a\rangle_{\rm phase}|a\rangle_\lambda.
\]

This passes every kinematic interface.  The copy isometry is exactly
`S3`-equivariant, commutes with the history cap, and gives a uniform ternary
pointer diagonal for every `sigma_s`.  Its controlled three-color law retains
the previously certified `mu=1/3` marginals, palette covariance, unread
spectator Bell locality, and branch-resolved component-merge cylinder.  Thus
one qutrit can supply the schedule without a second independent *state
parameter* at the level of a global dilation.

That statement does not survive the classical-record requirement.  The
colored growth effects are block diagonal in `lambda`; therefore they cannot
distinguish the copied coherent state from its pointer-dephased state.  At
`s=1`, making the pointer classical has trace distance `2/3`, and the reduced
phase qutrit is `I3/3`.  The inverse copy map recovers the original state only
by erasing the durable schedule.

Actual schedule use worsens the obstruction because published geometry
outcomes carry which-`lambda` information.  For maximally mixed, coherent
product, and generic product geometry inputs, the offdiagonal branch
visibilities range from `0.353553` to `0.934913`, all strictly below one.
After coherently erasing the pointer, the recovered coherent endpoint has
`s=0.917132`, `0.680147`, and `0.904188`, respectively.  The existing history
cap cannot reverse this leakage while retaining the published records.

A complete Stinespring dilation is of course reversible, but reversing it also
reverses or erases the schedule and geometry records.  Counting that as causal
phase recovery would be tautological.  The architectural fork is therefore:

```text
independent classical lambda       preserves the operational sigma phase
qutrit-derived classical lambda    selects the recorded s=1/3 branch
quantum lambda + quantum records   needs a new recovery/cap algebra
```

The third line is a coherent extension worth naming, but it is new quantum
memory dynamics, not something derived by the present cap.  It should not be
installed merely to avoid one global classical coordinate.

## Quantitative read/unread complementarity

The schedule-pointer obstruction admits an algebra-relative quantitative
form.  For schedule values `i,j`, let `V_ij` be the offdiagonal multiplier of
their controlled Lüders dilations, `D_record` the total-variation
distinguishability available from the published geometry outcomes, and
`B_record` the classical root fidelity of those outcomes.  Outcome-block
resolution and the classical fidelity/variation bound give

\[
 |V_{ij}|\le B_{\rm record},
 \qquad
 B_{\rm record}^2+D_{\rm record}^2\le1,
\]

hence

\[
 |V_{ij}|^2+D_{\rm record}^2\le1.
\]

The path and star census checks 42 schedule-pair/state rows.  On the coherent
path the exact triples `(V,D_record,B_record)` are

```text
(0,1): (1/(2 sqrt(2)), 1/sqrt(2),       2 sqrt(6)/9)
(0,2): (1/2,           2/9+sqrt(2)/3,   2/3)
(1,2): (1/sqrt(2),     sqrt(2)/3,        sqrt(6)/3).
```

The corresponding complementarity gaps are `0.375000`, `0.268882`, and
`0.277778`.  They are strictly positive.  The complete quantum dilation does
saturate `V^2+D_full^2=1` for every pure control, but that is the general
two-pure-state identity and uses coherent postmeasurement geometry unavailable
to the published record algebra.

Thus the CST-specific content is a placement theorem rather than a new proof
of abstract wave-particle duality:

```text
full dilation       contains the saturating which-schedule information
geometry record     receives a strict coarse-graining of that information
```

This is the common read/unread exclusivity principle behind the bare-history
phase obstruction, classical-channel gravity, and the schedule pointer.

## Schedule-channel spectrum and einselection

After copying the qutrit label, using it as the controlled schedule, forgetting
the geometry outcome, and coherently erasing the pointer, the internal channel
is exactly

\[
 \Phi_F(|a\rangle\langle b|)=F_{ab}|a\rangle\langle b|.
\]

Every tested overlap matrix `F` is positive semidefinite with unit diagonal,
so `Phi_F` is a CPTP unital Schur channel.  The matrix units are its complete
eigenoperator basis.  All offdiagonal moduli lie between `0.353553` and
`0.934913`; the three diagonal units have eigenvalue one.  Therefore the fixed
operator algebra is exactly

\[
 \mathbb C^3,
\]

the raw-label diagonal algebra.  Repeated use kills all raw-label coherence
and sends every uniform-diagonal state, including every `sigma_s`, to `I3/3`.
It does not select among arbitrary diagonal states and therefore does not
derive a unique global qutrit vacuum.

Support symmetry controls finite-time closure.  On the three-leg star all
three pair multipliers agree; for the coherent product they are exactly `1/2`
and

\[
 s'={1+\frac12(3s-1)\over3}.
\]

On the asymmetric path `(0,1,0)`, the multipliers differ and the output leaves
the one-parameter `sigma_s` family by trace distance up to `0.086888`.
An `S3` twirl returns it to that family, but is an extra operation.  The fixed
coloring therefore creates transient relational anisotropy before the common
diagonal attractor is reached.

Crucially, `K_tau` is a separate history factor.  The schedule channel leaves
its diagonal and offdiagonal entries unchanged to residual `4.44e-16`.  It
derives an internal recorded-state attractor conditional on repeated Lüders
scheduling; it does not delete the history coordinate `tau` from
`M(s,mu,tau)`.

The formerly repeated new-physics exits can now be consolidated into one
priced item:

> enlarge the geometry/read algebra so that coherent schedule and outcome
> records remain operational quantum memory, together with a derived
> record-preserving cap.

This is the same extension whether described as quantizing gravity, allowing
coherent steering, or recovering the schedule phase.  It is not three separate
loopholes.

## Worst-case contraction and bridge-dark sectors

The representative-state contraction factors do not extend to a uniform
all-state bound.  For schedule values `a,b`, the exact worst-case coefficient
is the numerical radius

\[
 \sup_\rho |F_{ab}(\rho)|=w(A_{ab}),
 \qquad A_{ab}=W_b^*W_a.
\]

It equals one for every pair on both the minimal path and the first branching
star.  The failure is structural rather than numerical.  Pairwise dark-space
dimensions are `36,49,63` on the path and `48,48,48` on the star.  More
strongly, all three schedule values share a common 36-dimensional dark space
on each 81-dimensional carrier.  This common space is exactly the joint kernel
of the three bridge observables.

The dark space is physically compatible with the tested label symmetry.  Its
intersection with the global-label-invariant sector has dimension seven on
the path and four on the star.  For invariant dark witnesses,

```text
all bridge-read norms       < 1.03e-15
schedule visibility V        1
published D_record           0.
```

Thus these are not unexplained coherence-protected states.  Every schedule
branch acts identically because the geometry supplies no bridge signal.  The
read/unread principle is exact: coherence is preserved precisely where no
which-schedule information is read.

There is no weaker uniform theorem based only on nonzero activity.  Mixtures
with arbitrarily small active weight have `D_record>0` while `V` approaches
one continuously.  A quantitative activity floor is required.  If every
effective use satisfies

\[
 D_{\rm record}\ge\delta>0,
\]

then complementarity gives

\[
 |V|\le\sqrt{1-\delta^2},
 \qquad
 |V_{\rm total}|\le(1-\delta^2)^{n/2}.
\]

The recorded internal endpoint is therefore selected along persistently
active histories, not uniformly on the complete geometry carrier.  The next
question is dynamical: whether CST growth almost surely leaves the common
bridge kernel often enough to produce a positive long-run information rate.
This is an ergodicity/recurrence question and cannot be decided by another
single-support compatibility gate.

## Growth-activity identifiability boundary

The proposed recurrence census fails its analytical applicability gate before
Monte Carlo.  The public decorated CSG history does not currently determine

```text
D_record,n,
```

because three maps are absent: an intrinsic assignment of arbitrary births to
bridge supports, a reconvergence/read-closure predicate saying when collective
publication occurs, and a covariant CP preparation/transport law for the
changing support carrier.  Existing path and star instruments are normalized
operations on chosen completed boundaries, not automatic actions at each CSG
birth.

This underdetermination is constructive.  On both the four-site path and star,
an `S3`-invariant joint-bridge-kernel state is preserved by every colored
Lüders branch to trace distance below `1.46e-15`; it has

```text
D_record = 0,
A_N = 0
```

forever.  A second normalized completion attaches a fresh coherent support at
each effective closure and has the exact uniform floor

```text
D_record >= sqrt(2)/3,
A_N >= (2/9) N,
|V_N| <= exp(-N/9).
```

Both completions marginalize to the identical positive CSG transition law to
residual `1.11e-16`.  Therefore no simulation of the present causet marginal,
however deep, can decide einselection.  The conditional theorem survives:
`A_N -> infinity` implies schedule coherence vanishes.  The almost-sure claim
does not yet have a defined stochastic observable.

The minimal next dynamical object is an augmented append kernel on

```text
(causet, incidence ledger, permanent support colors,
 schedule register, active completed-read carriers),
```

with the closure predicate and carrier CP map explicit.  Birth indices must
not stand in for physical read time, and coherent support resets must be named
as a state-preparation law rather than inferred from CST.

## Reconvergence kernel and the bounded-admission theorem

The smallest explicit augmentation now exists as a model family.  A newborn
closes a read when its precursor ideal has exactly two maximal elements; those
intrinsic Hasse parents support the two-qutrit bridge.  The carrier append is

```text
rho -> rho tensor sigma_s,
```

and the durable schedule `lambda` sharply reads a support precisely when its
permanent ternary color equals `lambda`, writing a fair binary record
otherwise.  The append and read maps are CPTP and label covariant, with maximum
residual `1.11e-15`; outcome-resolved unrelated-append naturality holds to
`6.94e-18`.

For two spacelike reconvergences sharing one parent, distinct proper colors
make the complete Kraus families commute identically: the commutator is zero
for every schedule branch, and the record-resolved refoliation distance is
`1.26e-16`.  Giving the overlapping supports the same color produces Kraus
commutator `0.03949` and order distance `0.11161`.  Proper coloring is therefore
part of the dynamics, not bookkeeping.

The newborn state remains visible.  On a fresh support,

```text
<C> = sqrt(2) (3s-1)(s+1)/6,
D_sharp,fair = |<C>|/2.
```

Balanced ternary colors give schedule-pair activity rate `(2/3)D^2` per
closure: zero at the recorded state `s=1/3` and `4/27` at the coherent state
`s=1`.  Neither CP consistency nor covariance selects `s`.

More importantly, support **admission** has a new all-depth obstruction.  Let
arbitrarily many spacelike closure candidates compete for a parent with fixed
capacity `B`.  If acceptance is immutable and its marginal is preserved under
later appends, exchangeability assigns every one of `n` competitors the same
marginal `q`.  Bounded capacity requires

```text
n q <= B
```

for arbitrary `n`, so `q=0`.  The minimal greedy contention diamond already
has order TV one.  A symmetric final selection repairs exchange covariance
only by changing the earlier acceptance marginal, with cylinder TV `1/2`.

Thus the desired ingredients form an append-only CAP-style tradeoff:

```text
fixed bounded local capacity
+ immutable convergent support records
+ unrestricted symmetric spacelike competition
    -> only trivial nonzero admission is impossible.
```

A nontrivial theory must derive a structural bound or causal serialization of
competitors, allow rewrite/rebalancing, retain growing ancestry, use a
contextual whole-region law, or supply a physical port/reference register.
The closure predicate and `sigma_s` are also still declared inputs, not derived
CST consequences.

## Four-port marked-core assembly and exact recurrence

The physical-port escape has now been instantiated using the frozen interface
contracts catalogued in `frozen_interface_inventory.md`. One genesis event
emits four persistent token/qutrit lines. Every birth chooses one of the six
unordered token pairs uniformly, consumes their current tips, and replaces
both tips at the newborn event. The selected pair plus its cut register is the
marked read core. Incomparable tip owners give an intrinsic two-parent common
future; comparable owners give a timelike core.

The six pairs form `K4`, whose three perfect matchings supply a canonical
ternary palette. All 24 port permutations induce permutations of the three
colors, so the palette is covariant rather than externally named. The bridge
Lüders map acts only when a two-parent closure has color `lambda`; otherwise a
fair record is written. The other two qutrits are exact archive spectators and
the four-qutrit carrier is transported as `81 -> 81`, with no fresh internal
state prepared per birth.

This realizes the prior interface skeletons in one law:

```text
marked-core/cut contract       selected token pair
common-future closure          incomparable current owners
retained-record Stinespring    local bridge Kraus + orthogonal record
cone-Q transport lesson       identity on unselected internal factors
```

All quantum-interface residuals are below `1.11e-15`. Disjoint token updates
reach the same decorated child with equal path weight and have zero Kraus
commutator. Overlapping updates share a physical token, change the second
marked core, and become causally serialized; they are not false spacelike
spectators. Because each event emits two tokens and each is consumed once, the
Hasse in- and out-degrees are bounded by two. A depth-six census over 55,987
history nodes verifies the bound.

The geometry recurrence problem is exactly finite. The preorder of the four
current tips has 28 states reachable from genesis and a unique stationary law,
with subleading eigenvalue modulus `1/6`. Exact rational transfer gives

```text
two-parent closure frequency       4/25
each color                         4/75
coherent schedule-pair A_N/N       16/675
visibility exponent bound          -8/675 per birth.
```

Thus the coherent boundary carrier has almost-sure persistent activity without
using birth index as time or resetting a fixed support. The maximally mixed
carrier is initially unbiased and invariant under the nonselective channel.
This gate did not establish pathwise `A_N=0`: once records are retained and the
same ports are remeasured, the all-depth transfer below shows QND spectral
sorting and later predictive activity. The augmented law still does not select
the boundary state.

The interface criticism after context compression is resolved with one
qualification: the predecessors were real, but none alone was the composed
colored-bridge map. Conversely, `tau` must not be reinterpreted as this
activity. `K_tau` remains the separate history-presentation factor and is
unchanged by the port channel; identifying it with internal carrier activity
would be a new coupling law.

The price is explicit. Four physical token lines and their genesis carrier are
new finite boundary structure, and the unread pair-selection geometry remains
classical. The model is a bounded-width quantum causal circuit, not yet a
continuum spacetime or a derived gravitational backreaction law.

## Published-record geometry backreaction

The first nonzero carrier-to-geometry coupling now closes in the same four-port
model. A sharp bridge outcome is retained at the head of its edge in the
schedule matching. For one recorded edge `e`, the six possible future pairs
fall into the stabilizer orbits `e`, its disjoint complement, and four crossing
pairs. Register-aware Bell locality forces the complement response to vanish;
constant total weight then leaves the unique response direction

```text
h_e(e)          = +4,
h_e(complement) =  0,
h_e(crossing)   = -1  (four times).
```

With the two schedule-edge heads `r_e in {0,+1,-1}`, the append kernel is

```text
p(q|r) = [1 + gamma sum_e r_e h_e(q)] / 6.
```

Its denominator is the constant six, not a state-dependent global
normalization. The law is positive for every two-head configuration exactly
when `|gamma|<=1/4`; the response direction is derived, but `|gamma|` is a new
unselected coupling. Its sign can be absorbed into the binary outcome labels.

All 24 joint port/schedule/record permutations close exactly. A record leaves
the probability of its disjoint complementary birth at `1/6`, while crossing
births may respond because their marked cores meet the record's causal future.
Two complementary sharp births have zero geometry and path-probability
residual and record-resolved weighted-state residual `2.17e-19`. Combining the
pair kernel with the bridge Kraus maps is trace preserving to `6.66e-16`.

This is state-to-geometry backreaction rather than observer conditioning. At
`gamma=1/4`, after the physical record is marginalized, coherent and maximally
mixed carriers induce next-pair distributions at exact total-variation
distance

```text
TV = sqrt(2)/9 = 0.157134840... .
```

Positive and negative recorded branches differ by TV `1/3`. Fair records and
failed closures do not enter the sharp-head register, so random publication
does not manufacture the signal.

The durable history is still append-only. For either edge of the schedule
matching, successive sharp records are causally ordered, so its active value
is the unique latest record; only two heads are read although the audit log
grows. Summing all past outcomes is a rejected control: at maximal coupling,
two adverse records already make an unnormalized weight negative.

The interpretation must remain narrow. This is an objective quantum
instrument followed by classical causal feedback: a small semiclassical
quantum causal growth law, not yet a coherent superposition of causal-set
geometries, continuum gravity, or an Einstein equation. The four-port genesis
state, active versus dark carrier, and `|gamma|` remain boundary/dynamical
freedoms. `tau` remains a separate history-presentation coordinate.

## All-depth backreaction transfer and the dark-state correction

Because the two bridge observables in one schedule matching are disjoint, they
commute and have joint spectrum `{-1,0,+1}^2`. Full 81-dimensional Lüders path
probabilities agree with the corresponding nine-sector model to `2.78e-16`.
The all-depth geometry problem is therefore an exact finite transfer on the
28 current-tip preorders and two latest record heads, with at most 190 states
reachable from genesis in any sector.

A scan from `gamma=0` through `gamma=1/4` gives normalized rational transition
rows and stationary residual at most `3.23e-16`. The coherent and maximally
mixed boundary states have identical stationary geometry only at `gamma=0`.
At the smallest tested nonzero value `gamma=1/32`, stationary tip-geometry TV
is `0.0412074`; at `gamma=1/4` it is `0.573529`. The one-step response therefore
does not wash out. Closure rates are also state dependent, reaching
`0.153787` versus `0.196836` at the endpoint.

The reduction exposes a correction to the earlier use of "dark." On one edge,

```text
coherent spectral weights: p0=0,   p±=1/2 ± sqrt(2)/3
mixed spectral weights:    p0=7/9, p±=1/9.
```

Although the mixed carrier is fixed nonselectively and its first sharp record
is fair, two consecutive sharp records repeat with probability `11/18`, not
`1/2`. Retained QND records progressively reveal the spectral sector. Every
interior sector has positive asymptotic sharp-closure rate, so this sorting is
almost sure and gives nonzero long-run predictive activity. Thus
"nonselectively invariant" is correct; "pathwise immortal dark state" is not.

Every tested interior coupling has one recurrent class on its reachable
support. The endpoint is valid but singular: a negative head can make its own
edge probability zero permanently. A strict positive-remeasurement axiom
would replace `|gamma|<=1/4` by `|gamma|<1/4`, but recurrence and stationarity
do not choose a unique magnitude. Any further selection must come from a new
cross-context, refinement, or infrared principle.

## Port refinement: local dilution versus causal block gluing

The first refinement gate gives a sharp negative/conditional result. Refine
each of the four coarse ports into `m` anonymous microports and allow births on
the `6m^2` inter-block microedges. For a record supported on one fine edge,
strict token locality permits a response only on that edge and fine edges
sharing one endpoint. Stabilizer covariance and constant total weight then
fix the unique direction

```text
h(same fine edge) = 6m-2,
h(shared endpoint) = -1,
h(disjoint)        = 0.
```

Aggregating the fine probabilities by coarse block gives

```text
gamma_coarse = gamma_fine/m,
|gamma_coarse| <= 1/[m(6m-2)].
```

Thus a point-supported, strictly local record affects only `O(m)` of the
`O(m^2)` microedges in a coarse pair. Arbitrary anonymous refinement drives
this backreaction to zero. Preserving a fixed nonzero coarse coupling would
eventually violate fine positivity.

A lineage-preserving alternative exists algebraically. If every descendant
microport can read a record attached to its coarse endpoint block, all `m^2`
microedges in one coarse pair receive the same response. This broadcast lift
intertwines the coarse and fine kernels exactly for `m=1,...,8`, preserves
`gamma`, and keeps the bound `|gamma|<=1/4`.

Immediate dynamic broadcast is not Bell/DGC local. At `m=2`, a record on one
fine edge changes the probability of a token-disjoint sibling by `1/12`; even
a commutative parity merge leaves a record-resolved path residual `1/288`.
The failure occurs before final record reconciliation, so it is not an
overwrite-order bug.

The causal repair is to retain concurrent fine records locally and install
their aggregate block record only at a later common future. Both spacelike
orders then close exactly, and the subsequent coarse law is well defined.
However, the refinement intertwiner exists only for the whole blocked region
ending at that cap; the coarse and fine theories disagree at intermediate
append boundaries.

The resulting refinement trilemma is

```text
anonymous event-local refinement   -> gamma flows to zero;
immediate block-wide broadcast     -> exact scaling but DGC failure;
causal common-future aggregation   -> nonzero blocked law plus a collective
                                      lineage/edge-mode and regional cap.
```

This is the precise role of the earlier CRDT intuition. Commutative record
merge guarantees final convergence, but global availability must wait for
causal communication. The four-port law therefore remains a valid finite
semiclassical model, but nonzero scale-independent backreaction now requires
new collective causal structure rather than another choice of `gamma`.

## Explicit causal block: priority-selected common-future cap

The smallest causally aggregated block has now been constructed. Two
token-disjoint bridge births publish local binary records and commute
outcome-by-outcome. A later common future maps them to one coarse record before
that record is allowed to drive geometry.

There is no deterministic binary merge `{+,-}^2 -> {+,-}` that is both
commutative and covariant under flipping all record signs. The conflicting
input `(+,-)` is fixed by swap followed by sign flip, so a binary output would
have to equal its negative. The obvious controls do not solve the scaling
problem:

```text
parity merge       associative, but sign-even and mean -> m^N;
ternary consensus  associative/sign-covariant, but conflict -> 0 and signal fades;
fair binary choice preserves a two-leaf law, but nested merges have
                   three-leaf bracketing TV 1/4.
```

A scale-stable regional law exists after adding a selector edge mode. Give
each fine record a unique iid priority and let the common-future cap retain the
minimum-priority record and its postmeasurement carrier. This min-register is
a commutative, associative, idempotent CRDT; it is covariant under record sign
flip and under permutations because the priority travels with the physical
record rather than naming a birth position.

For bridge effects `E_y=(I+yC)/2`, averaging the two possible winners gives

```text
F_y = [E_y tensor I + I tensor E_y]/2.
```

The block effects are positive and normalized. Fine Lüders refoliation closes
to `1.73e-18`. On a declared iid refinement `rho tensor rho`, retaining the
winning measured carrier reproduces the original single-carrier branch to
`1.55e-17`. All five four-leaf bracketings have the same winner, so nested
common-future caps satisfy the pentagon exactly. The selected record has the
same law as any iid leaf and the subsequent feedback kernel retains the same
`gamma` at arbitrary blocking depth.

This cap may occur at any causal reconvergence, not only at a distinguished
terminal boundary. Conditional on the selector structure, the result favors
local completed-region measurement over a final-boundary-only reading.

The selector is not free. A fixed finite priority alphabet develops collisions
with scale: 16-bit priorities collide with probability `0.999676` among 1,024
leaves. Exact covariance therefore needs an unbounded unique key, a multivalue
tie register, or regionally supplied random permutation data. Raw minimum
priorities also run toward zero even though the selected record law is fixed.
This cross-validates the earlier relational-anchor result: an equivariant
selector requires a retained reference/edge-mode sector.

The construction also stops at the commutative record quotient. A universal
CPTP map cannot refine an arbitrary unknown carrier as `rho -> rho tensor rho`:
for two nonorthogonal pure states this would lower squared fidelity from
`1/2` to `1/4`. Thus the exact block applies to the published-record algebra or
an explicitly supplied iid/exchangeable carrier family, not to a universal
noncommutative quantum refinement.

The resulting positive architecture is therefore

```text
local quantum births
 -> durable local records
 -> causal common-future cap
 -> associative selector/edge mode
 -> scale-stable coarse geometry feedback.
```

This is a genuine regional semiclassical growth model. It is not yet a
parameter-free or fully quantum scale-independent CST theory.

## Weighted-reservoir cap: universal external coarse-graining

The priority edge mode is not necessary if the cap is required to agree only
on its external coarse algebra.  Let a completed block carry its atomic-record
count `n` and one representative record/carrier.  Exchangeability uniquely
fixes the merge of blocks of sizes `n` and `m`:

```text
retain the left representative  with probability n/(n+m),
retain the right representative with probability m/(n+m),
new count = n+m.
```

Every atomic leaf consequently has probability `1/N` of representing an
`N`-leaf region, independently of the binary bracketing.  All Catalan
bracketings through seven leaves close exactly; a size-blind fair merge fails
already on sizes `(2,1)` at TV `1/6`.  The probability rule is therefore
derived from exchangeability rather than fitted.

The construction extends to arbitrary correlated quantum carriers in the
coarse-graining direction.  For block sizes `n_i`, define

```text
R(rho) = sum_i [n_i/sum_j n_j] Tr_(not i)(rho).
```

This is a convex mixture of partial traces and hence a universal CPTP channel.
Its two three-block bracketings agree with the direct cap to `5.55e-17`.  No
inverse broadcasting map, iid refinement assumption, or unique priority is
required.  Because the record-to-geometry kernel is affine in the published
record, the cap preserves the same `gamma` to `5.55e-17`; fine disjoint births
still close before the cap to `1.73e-18`.

The observable-algebra qualification is decisive.  After internal selector
coins are marginalized, the three-leaf external pentagon has TV zero.  If
those provisional coin outcomes are instead demanded to remain public durable
records, the two natural history laws differ at TV `2/3`.  Thus this is an
effective completed-region coarse-graining, not equality of the microscopic
record histories.  Fine records may remain in the immutable interior log, but
they are not all exposed in the coarse boundary algebra.

The memory price is smaller and more geometric than the priority key, but is
not bounded.  The cap needs the additive atomic-event count, costing `O(log n)`
bits or a regional-volume read.  That count is intrinsic to the completed
causal region and can be recomputed from the log.  The updated architecture is

```text
local quantum births and durable fine records
 -> completed causal region
 -> exchangeable CPTP reservoir cap (count + one representative)
 -> scale-stable coarse record-to-geometry feedback.
```

This strengthens the regional semiclassical model: it supplies a universal
quantum coarse-graining law and removes the artificial continuous-priority
mode.  It does not yet show that CST uniquely selects the coarse observable
hierarchy, nor that repeated caps produce continuum gravitational dynamics.

## Overlapping reservoir regions: contextual cap or latent order

The reservoir theorem is exact for one completed region, nested blockings, and
disjoint partitions.  It does not by itself define correlations between
non-nested regions that share fine events.  The minimal overlap already shows
the missing datum.  For `A={a,b}` and `B={b,c}`, all uniform, overlap-reflection
covariant joint representative laws form the interval

```text
P(a,b)=t,       P(a,c)=1/2-t,
P(b,b)=1/2-t,   P(b,c)=t,       0 <= t <= 1/2.
```

Thus neither one-region exchangeability nor covariance selects the joint cap.
At `t=1/2` there is a useful contextual construction: the selector chooses
`(a,b)` or `(b,c)` with equal probability, so no carrier is selected twice.
For an arbitrary correlated tripartite carrier,

```text
J(rho_abc) = [rho_ab + rho_bc]/2
```

is CPTP and has the two reservoir channels as exact marginals, with numerical
residual `5.55e-17`.  This proves that the first non-nested quantum overlap is
not forbidden.  Its collision-free coupling is nevertheless additional
contextual dynamics.

A stronger, global requirement changes the answer.  Demand one choice for
every finite region satisfying path independence,

```text
C(S union T) = C({C(S),C(T)}).
```

On three events only six of the 24 possible choice functions pass, and these
are precisely selection by the least element of a total order.  In general,
define `x<y` when `C({x,y})=x`; path independence makes this relation transitive,
and induction makes `C(S)` its least element.  Requiring exchangeable choices
then uniquely gives the uniform random order.  Fresh independent regional
coins pass this condition with probability only `1/4`.

The strong extension therefore restores an order/priority edge mode in
distribution.  On the minimal overlap it corresponds to `t=1/6` and selects
the shared event for both regions with probability `1/3`.  A classical record
can be copied on that branch, but two independent quantum carrier outputs
would require exact cloning.  A random total order also carries growing state:
`log2(N!)` bits as a finite permutation, or an equivalent append-consistent
rank structure.

The resulting architectural rule is

```text
physical quantum caps:       laminar and consuming;
non-nested overlapping caps: alternative coarse observable views;
simultaneous overlap output: requires an explicit contextual joint channel;
published classical records: may fan out causally after the cap.
```

This is a narrowing, not a retraction.  The weighted reservoir supplies a
canonical renormalization tree/forest.  What it cannot supply for free is a
projective selector over every overlapping region.  Enforcing that stronger
object either brings back a latent random order or requires context-dependent
overlap channels.

## Intrinsic cap-forest gate: bare reconvergence versus linear ownership

Bare causal order does not itself select the laminar forest needed above.
Already on four events, two spacelike tops can have the same parents `{a,b}`.
Their regions are equal and therefore set-laminar, but they cannot both consume
the same unknown quantum inputs.  Genuine non-nested overlap first appears on
five events, with three incomparable events `a,b,c` and two spacelike
two-parent reconvergences

```text
x <- {a,b},
y <- {b,c}.
```

Their two-parent supports and their full strict pasts overlap on `b` without
nested inclusion.  Exhaustion of all naturally-labelled posets through six
events confirms both thresholds: shared-input consumption conflict at four,
and nonlaminar overlap at five.  Among the 357 five-event posets, 16 have
nonlaminar two-parent supports and 8 still have nonlaminar full pasts.  These
are census counts, not a measure on causets.

The witness has an automorphism exchanging `a<->c` and `x<->y`.  A deterministic
invariant admission rule can therefore retain neither candidate or both; both
is nonlaminar.  Greedily consuming the shared event retains `x` in one growth
order and `y` in the other, producing durable-record TV `1` on the same bare
final causet.  Independent half-coins admit both with probability `1/4`.
A deferred fair resolution is possible, but is a new common-future transaction
and shared coin.

The positive repair is a linear block-ownership decoration.  At every cut the
active handles form a partition of the atomic records.  A cap consumes two
complete active blocks, publishes their union, and appends that union to a
merge forest.  Laminarity is then an induction theorem.  Exhausting all 2,700
ordered binary histories on six leaves gives exact laminarity and zero
reservoir residual.  Disjoint merges commute.  Merges sharing a handle are
physically serialized, but `(ab)c` and `a(bc)` end in the same partition and
have external reservoir TV zero.

At the classical level this is a monotone partition-coarsening ledger—close to
union-find or a grow-only equivalence-relation CRDT.  At the quantum level the
cap channels are sequential, so no carrier is copied.  Relabeling covariance
holds for the entire transition relation; the stochastic law selecting which
currently legal merge occurs remains dynamics.

This result gives the existing token idea a more precise job.  A port token is
useful here only if it is promoted from a bounded-incidence marker to a linear
handle certifying exclusive ownership of a whole current block.  The existing
four-port construction already consumes local token tips, but it does not yet
derive or implement the reservoir block partition and its one-output quantum
cap.  That integration remains a construction step, not a retroactive theorem
about the port model.

The refined architecture is

```text
bare causal order
 + atomic record/block handles
 + consuming union events
 -> laminar causal merge forest
 -> weighted-reservoir CPTP caps
 -> published classical record
 -> local geometry feedback.
```

The extra decoration is therefore sharply identified: exclusive linear
ownership/consumption, not an arbitrary priority, foliation, or global cap
schedule.

## Integrated birth-merge instrument: composition passes, effective process gels

The positive quantum components now compose in one minimal instrument
skeleton.  An atomic event
prepares a coherent qubit and applies a complete unsharp binary instrument,
creating a singleton block with a published record.  A consuming union event
maps two complete blocks to one through the count-weighted reservoir CPTP
channel.  Their carried records locally bias the next candidate pair through

```text
w_ij = 1 + gamma r_i r_j,       |gamma| < 1.
```

One macro-update merges one old pair and creates one disjoint singleton.  These
two events are not ordered: their record-resolved quantum square closes.  The
active block count remains fixed while total atomic mass grows by one.

All composition gates pass on arbitrary correlated carriers.  Disjoint
birth/merge residual is `2.78e-17` record-resolved; two disjoint merges commute
to `5.55e-17`; overlapping carrier serializations agree to `2.89e-34`; and the
public record-carrier CQ cap is exactly associative after internal selector
coins are marginalized.  Every branch is Kraus CP or a convex mixture of
partial traces, so no inverse broadcasting is used.

The pair kernel is positive in the open interval, fully permutation covariant,
and preserves ratios of two old moves under addition of a disjoint spectator.
Pair selection followed by reservoir selection is normalized exactly.  The
endpoints have zero-rate record sectors.  Both the form and magnitude of this
feedback, and the one-birth/one-merge balance, remain explicit dynamics.

This is a Bell-ratio result, not yet full discrete general covariance.  The
subsequent normalized growth-cylinder gate below finds a record-resolved
disjoint square with relative residual `1/2`.  Thus the quantum channels and
their operator squares remain valid; the normalized pair-choice kernel is only
an effective coagulation control, not an accepted fundamental growth law.

The first infrared gate is a theorem rather than a simulation.  For `K` active
blocks of masses `n_i`, write `T=sum_i n_i` and `Q=sum_i n_i^2`.  Uniform pair
merging obeys

```text
E[Q_(t+1)] = (1-alpha) E[Q_t] + alpha T_t^2 + 1,
alpha = 2/[K(K-1)],             T_t=K+t.
```

For any strictly positive record-only kernel above, the pair rates remain
bounded independently of mass, giving the same lower recurrence with

```text
alpha_gamma=(1-|gamma|)/[(1+|gamma|) binom(K,2)] > 0.
```

Hence `E[Q/T^2] -> 1`.  Since the largest mass fraction is at least `Q/T^2`,
one block asymptotically absorbs all mass.  At `K=16` and one million updates,
the analytic lower bound is `0.999760` for `gamma=0`, `0.995450` for
`|gamma|=0.9`, and `0.953381` even for `|gamma|=0.99`.  Constant active width
therefore hides a coagulation gel rather than producing a sustainable scale
hierarchy.

This is a valuable negative control.  Record feedback alone cannot repair the
infrared because it is blind to block mass, even before imposing the stronger
growth cylinder.

## Scale-sensitive kernel classification: DGC versus anti-gel tension

For disjoint merges `e,f`, normalized sequential growth requires

```text
p(e|S)p(f|S_e)=p(f|S)p(e|S_f).
```

The local rates themselves commute, so only the total outgoing normalization
after the first move can spoil the square.  An exact rational classification
with arbitrary symmetric `w(n,m)` through total mass 12 and spectator width 6
has 30 variables, rank 28, and nullity 2.  The surviving basis is

```text
w(n,m)=1,      w(n,m)=n+m,
```

and 3,072 affine controls close exactly.  The all-width result has an analytic
continuation: stage-only normalization with an added spectator makes
`sum_i w(n_i,z)` depend only on `sum_i n_i`, so `w` is separately affine;
symmetry gives `c nm+a(n+m)+b`, and fixed-total partition independence forces
`c=0`.  Strict positivity at unbounded size excludes a negative slope.

These DGC-compatible rates are constant or increasing and do not suppress
macroscopic mergers.  A necessary anti-gel condition follows from the mass
moment: a macro-macro merge changes `Q` by `O(T^2)`, while sustainable drift is
only `O(T)`, so its probability must be `O(1/T)` or smaller.  Product-inverse
rates `(nm)^(-theta)` have suppression exponent `theta`, making `theta>=1`
necessary-gate candidates.  Sum-inverse rates have exponent zero for every
finite `theta`.

The candidates fail the other side.  On sizes `(1,2,3,5,7)`, inverse-product
`theta=1` has normalized-cylinder relative residual `0.599569`; inverse-sum
`theta=1` has `0.173770`.  The earlier record kernel has residual `1/2`.
Bounded record factors change constants but not the suppression exponent.

Therefore no tested scale-free, symmetric, pair-local normalized kernel passes
both DGC and the necessary anti-gel gate.  Reservoir CPTP associativity is
unchanged; the obstruction lies in choosing growth moves.  The honest escape
routes are now architectural rather than parametric:

```text
covariant unnormalized local rates + a derived lapse/evaluation measure;
a genuinely non-additive boundary/topological normalization state;
a contextual whole-matching transaction;
or a causal retirement/sink with the affine DGC kernel.
```

The conserved-ledger route is closest to the original decorated-CST thesis,
but it must genuinely alter the outgoing normalization rather than merely
decorate an inverse-rate law that already fails the cylinder.

## Additive conserved ledger: direct DGC classification

The proposed additive-normalization escape has now been tested and does not
change the no-go.  Let an active block carry additive data `x`, with consuming
merge `(x,y)->x+y`.  Subtracting a four-block disjoint cylinder from the same
cylinder with spectator `z` forces

```text
w(x+y,z)-w(x,z)-w(y,z)
```

to be independent of `x,y`.  Thus the kernel is separately affine.  Symmetry
allows an affine part plus a symmetric biadditive part, and the original
four-block cylinder forces the biadditive part to vanish.  At every spectator
width the surviving class is

```text
w(x,y)=b+a(x+y).
```

For integer mass and charge this becomes
`b+a(n+m)+c(q+p)`; charge conjugation removes `c`.  The direct machine control
uses 31,568 exact disjoint-cylinder equations in a nine-dimensional symmetric
quadratic ansatz.  Their rank is 6 and their nullity is 3, leaving exactly
`1,n+m,q+p`.  The independent fixed-`(K,N,Q)` normalization census gives the
same rank and nullity.

Nonlinear conserved reads do not evade the result.  A positive bounded
magnetization kernel conserves integer charge but has nonzero cylinder
residual.  More decisively, the positive `Z3` character kernel on initial
charges `(0,1,1,1)` conserves total charge zero on both branches while its
post-first-move normalizations are `9/2` and `9/4`, giving relative residual
`1/2`.  The full six-variable symmetric `Z3` kernel classification through
width 6 has rank 5 and nullity 1: only the constant kernel survives.  Adding
`(nm)^(-1)` supplies the necessary anti-gel exponent one but still fails DGC;
affine DGC-compatible rates retain exponent zero.

This does not weaken the incidence-image/homology conservation theorem or the
quantum reservoir construction.  It separates their role: decorations
classify admissible states and motions, but an additive conserved total does
not determine nonlinear competition among the active blocks.  The clean next
gate is causal retirement/sink dynamics with the affine selector.  A
non-additive topological boundary state remains open, but it is additional
architecture rather than ordinary conservation.

## Causal retirement sink: a positive infrared construction

The causal-sink escape passes, with its assumptions exposed.  Keep `K`
exclusive active block handles.  A selected pair meets at a local
common-future cap.  With probability `1-rho` the merged block returns to the
frontier and one fresh singleton fills the other port; with probability `rho`
the merged block enters an immutable sink and two singletons fill the ports.
Both outcomes keep `K` fixed and obey the exact append-only invariant

```text
M_active + M_sink = M_initial + M_births.
```

All survive/retire transaction maps commute on disjoint pairs, including their
sink records and replacement births.  With constant pair weight, every
branch-resolved normalized cylinder closes exactly because its outgoing
normalization is always `binom(K,2)`.  The nonconstant affine member `n+m`
fails once retirement has positive support: the active mass after a retirement
depends on the selected pair and changes the next normalization.  Thus the
full retirement gate narrows the DGC selector to the constant member rather
than rescuing an inverse or mass-weighted rate.

The infrared result is analytic.  For active mass `M=sum_i n_i` and second
moment `Q=sum_i n_i^2`, uniform pair choice gives

```text
E[Delta M|S] = 1+rho-(2rho/K)M,
E[M]_stationary = K(1+rho)/(2rho).
```

The conditional drift of `M^2` has upper bound

```text
-(2rho/K)M^2 + [2(1-rho)+4rho-8rho/K]M + (1-rho)+4rho,
```

and the `Q` drift has negative coefficient
`2(1-rho)/[K(K-1)]+2rho/K`.  Every `rho>0` therefore gives a
positive-recurrent active frontier; `rho=0` is the original gelling boundary.
The two stationary moment equations close exactly.  Simulations at `K=16`
across four `rho` values and three seeds agree with the predicted `E[M]` and
`E[Q]` within `2.1%`, while exact mass conservation holds in every run.

This is a genuine existence proof for reconciling normalized DGC with
infrared stability.  It also sharpens the append-only-log interpretation:
retired blocks remain durable history but leave the bounded working frontier.
It is not yet a derivation from bare CST.  Exclusive active ownership, fixed
width, outcome-dependent replacement births, and the unfixed coupling `rho`
are additional dynamics.  The next load-bearing gate is the quantum lift: a
branch-resolved CPTP retirement instrument that moves arbitrary carrier state
into the sink while preserving cap/refoliation covariance.

## Quantum retirement lift: immutable archive plus active pointer

The required quantum sink instrument exists without tracing away or cloning an
unknown carrier.  The microscopic ontology is an immutable quantum archive of
every born carrier, together with a classical active-pointer ledger.  A block's
coarse carrier is therefore a read into its archive rather than a new tensor
copy.  For a cap joining masses `n,m`, the direct-sum instrument has flags

```text
survive-left  : (1-rho)n/(n+m),
survive-right : (1-rho)m/(n+m),
retire        : rho,
```

and Kraus maps `K_f=sqrt(p_f)|f> tensor I_archive`.  Their completeness
residual is zero and the Choi minimum eigenvalue is `-9.36e-16`.  Every branch
leaves an arbitrary correlated archive unchanged; survival appends one fresh
carrier and retirement appends two.  Tracing those births returns the old
archive exactly.

Conditioned on survival, the active-pointer read is

```text
R_nm(rho_AB)=[n rho_A+m rho_B]/(n+m),
```

recovering the weighted-reservoir channel to `5.55e-17`.  This pointer
interpretation is necessary: the tempting map
`rho_AB -> rho_AB tensor R_nm(rho_AB)` has a nonzero convex-linearity residual
and is not a quantum channel.

On an arbitrary correlated four-carrier state, all nine joint combinations of
`survive-left`, `survive-right`, and `retire` for two disjoint caps have exact
record-law TV zero and quantum residual zero before outcome averaging.  Thus
the constant-selector normalized DGC result lifts branch by branch.

Overlapping survival caps retain the previous reservoir distinction.  For
masses `(2,3,5)`, both bracketings give the same external pointer law
`(1/5,3/10,1/2)`, the same active quantum read, and the same pointer-plus-archive
CQ channel exactly.  Their complete durable binary-selector transcripts differ
by TV `7/10`.  Therefore cap covariance is exact on the current active pointer
and immutable archive, but not on every internal selector record.  Those
records must either lie outside the cap read or label distinct bracketed causal
histories; making them all public while claiming full associativity is
inconsistent.

Together with the classical drift theorem, this supplies a coherent
no-deletion quantum retirement toy: immutable quantum history, bounded active
incidence, constant DGC-compatible competition, and local causal retirement.
It still contains modelling choices—pointer ontology, external read
restriction, fixed-width replacement, and unfixed `rho`.  The next gate is
compatibility with the original decorated-CST core: register-aware Bell
causality and the `Z3` incidence/homology conservation law under retirement and
reactivation.

## Decorated retirement: local persistence backreaction

The retirement architecture is compatible with the original `Z3` ledgers, but
only in the archive representation.  Geometry and every edge decoration remain
immutable; retirement toggles active eligibility rather than projecting the
incidence complex onto its active handles.  On the minimal causal diamond, the
full archive has one oriented `H1` direction and one unsigned-incidence
cokernel direction.  Retiring one edge leaves all 81 archive decorations and
vertex registers unchanged.  The rejected active-only projection changes the
vertex register on `2/3` of decorations and collapses `H1` from rank one to
zero.  Every visible three-edge record is compatible with all three missing
holonomies, so pointer-only reconstruction has genuinely lost `log2(3)` bits.

This gate also retains the earlier distinction:

```text
unsigned coker(B)       ambient incidence-image constraint;
oriented H1             cycle/cut-flux memory;
active status           growth eligibility only.
```

They must not be identified.  All 1,944 tested squares between an incidence
shift and retirement of a disjoint handle commute exactly on decorations and
vertex registers.  Reactivating archived memory in a later causal read restores
the stored decoration exactly.  At a disconnected overlap, the archived
reduced-`H0` cut flux must re-enter as an orthogonal read sector; coherent flux
erasure retains its inherited order-one Bell failure.

More importantly, the decoration now has a nontrivial dynamical role that
avoids the normalized-selector obstruction.  Let a cap read

```text
g=z_0-z_1 mod 3
```

on its incidence boundary and choose the charge-conjugation-symmetric local
retirement hazard

```text
rho(0)=1/5,       rho(1)=rho(2)=1/3.
```

The globally normalized pair selector remains constant.  The decoration
changes only whether the already-selected merged lineage persists.  Disjoint
incidence shifts have hazard residual zero, while overlapping shifts change it
on `2/3` of cases.  Every survive-left/right/retire product square commutes.
Unread boundary-neutral cycles factor with identity and give zero Bell-odds
residual; a positive normalized hidden-cycle control fails.

Any local hazard with `rho(g)>=rho_min>0` inherits the infrared theorem.
Retirement is pointwise more stabilizing than survival for both `M^2` and `Q`,
so the constant-`rho_min` process upper-bounds their drift.  The exhaustive
audit gives zero violations and, for `rho_min=1/5`, active mass scale at most
`3K`.

This is the cleanest dynamical connection yet between decoration and the
growth law:

```text
decoration does not choose the competing pair;
decoration controls causal persistence after the local cap fires.
```

Consistency no longer blocks this mechanism.  Selection does: covariance,
charge conjugation, Bell locality, and stability allow a family of positive
functions `rho(g)` and do not fix its values or overall scale.  The next gate
should classify that family using fusion/composition and evaluation-state
consistency rather than fitting it.

## Fusion classification of the decorated retirement hazard

There are now two logically distinct versions of decorated retirement.  If
overlapping binary growth histories remain distinct physical histories, the
preceding output-charge hazard is a consistent local Bell-causal model.  If
instead their all-survival branches are required to define one
bracket-independent regional cap, survival must obey the additional fusion
equation

```text
c(g,h)c(g+h,k)=c(h,k)c(g,h+k),    c=1-rho.
```

The exact positive `Z3` classification has nine log-survival variables, rank
six, and nullity three.  Every solution is a coboundary

```text
c(g,h)=a(g)a(h)/a(g+h).
```

Exchange symmetry is automatic.  Charge conjugation leaves
`a(0)=q,a(1)=a(2)=x`, hence the three survival values `q,x,x^2/q`; strict
survival and retirement require `0<x<sqrt(q)<1`.  The old output-only choice
`rho(0)=1/5,rho(1)=rho(2)=1/3` fails this stronger equation with maximum
relative defect `1/6`.  More generally, output-charge-only fusion forces a
charge-independent hazard.  No positive final-boundary/Doob reweighting can
repair a nonzero cocycle defect.

For a valid cocycle, every binary tree telescopes exactly:

```text
product_caps c = product_leaves a(g_i) / a(sum_i g_i).
```

This was checked on all 323,175 bracketings of all `Z3` charge strings through
seven leaves.  A concrete choice `q=1/2,x=1/3` has survival values
`1/2,1/3,2/9`, retirement floor `1/2`, exact disjoint products, and inherits
the non-gel active-mass bound `3K/2`.

The conceptual conclusion is sharper than a fitted hazard.  Regional fusion
selects the pair-local cocycle form, but the cocycle is cohomologically trivial:
inverse evaluation reweighting removes it.  Nonuniform decorated persistence
is therefore boundary/evaluation-state shaped, not a new bulk `H2` coupling.
Fusion does not select `q`, `x`, or `x/q`.  The next selector question is
whether the already-constructed cone-completion/Hartle-Hawking evaluation state
fixes that reflection-state ratio or leaves it as cosmological state data.

## First-availability incidence state: one free ratio remains

The history cone cannot answer the preceding selector question directly.  Its
certified map is `Q=<Omega_history| tensor I3`, so normalized contraction
transports every internal state unchanged.  The physical test must instead use
the first actual incidence-cycle carrier, which appears on the four-event
causal diamond at stage four.

For edge order `(01,02,13,23)`, the cycle read is

```text
g=(1,-1,1,-1) dot z mod 3.
```

All 81 archive decorations are reachable.  The 27 vertex-gauge shifts divide
them into exactly three 27-element orbits, precisely the three values of `g`.
The causal automorphism exchanging the middle events sends `g` to `-g`.
Consequently the complete gauge- and reflection-invariant diagonal state
family at first availability is

```text
p=(t,(1-t)/2,(1-t)/2),
x/q=p(1)/p(0)=(1-t)/(2t),       0<=t<=1.
```

Every point has a constructive causal extension from the acyclic parent.  If
the old edge labels are `a,b`, choose `g` with law `p`, choose one new top-edge
label `c` uniformly, and set `d=a-b+c-g`.  The top-birth conditional is
normalized, its parent marginal is unchanged, and the two middle-birth orders
agree exactly.  Thus nonselection at register birth is not merely regional
state-space counting.

For every strict positive ratio, `a(g)=alpha p(g)` can be scaled so that the
fusion cocycle `c(g,h)=a(g)a(h)/a(g+h)` has maximum survival `1/2`; all such
models retain retirement floor at least `1/2` and the infrared bound.  Neither
fusion, positivity, nor the cone narrows the ratio.

Full stationarity under holonomy translations would uniquely select the
uniform state and `x/q=1`.  That translation is not vertex gauge: it changes
the physical `H1` value.  The prior incidence-flow result established closure
of such motions, while its overlapping-weight control showed they are not a
symmetry of the current measure.  Uniformity would therefore be a new axiom if
imposed now.

This is a first-availability theorem, not an all-depth extension theorem for
every `t`.  The next legitimate selector is repeated-cycle append/reflection
stationarity: determine whether cross-scale composition dynamically forces the
uniform fixed point or continues to transport the full state segment.

## Repeated-cycle stationarity: the state segment extends to all depths

The minimal legal repeated-cycle family resolves that question negatively.
Let `P_N` have one minimum, two incomparable middle events, and `N`
incomparable tops above both middles.  Each new top appends one independent
cycle and exact incidence gives

```text
H1(P_N;F3)=F3^N.
```

The causal automorphism group is `S2(middles) x S_N(tops)`.  It permutes the
cycle coordinates and reverses all of them together; it contains no shear.
For every reflection-symmetric one-cycle state `p`, both

```text
P_N(g_1,...,g_N)=product_j p(g_j)
```

and the correlated construction with all `g_j` equal to one common draw from
`p` are normalized, automorphism covariant, and cylindrically consistent for
every `N`.  Marginalizing the newest cycle returns the ancestral state exactly.

The product family also has a full archive realization.  Retain the two shared
old labels `a,b`; at each top choose `g_j~p` and `c_j` uniformly, then set
`d_j=a-b+c_j-g_j`.  Exact enumeration through four tops (59,049 archive
states at the largest stage) gives zero normalization, parent-marginal,
holonomy-product, reflection, and top-order residuals.  The holonomy theorem
was exhausted through seven tops and holds algebraically at all depths.

There is a sharp conditional selector.  The oppositely oriented theta causet
with three middle branches and one top has four genuine shear automorphisms.
A product state on its two named cycle coordinates is shear invariant only at
the uniform state `p0=1/3` and the zero-flux endpoint `p0=1`; strict positivity
would leave uniformity.  But that causet is not isomorphic to the two-top
repeated-cycle causet, so DGC cannot transfer its shear equation.

Moreover, theta symmetry alone does not select the marginal.  Its complete
conjugation-symmetric invariant joint state has weights

```text
J(0,0)=a,
J(g,h)=b for g!=h,
J(1,1)=J(2,2)=c,
a+6b+2c=1.
```

Every reflection-symmetric marginal occurs, with one correlation coordinate
remaining at fixed interior marginal.  Uniformity was produced by the joint
assumption of shear covariance **and product/Markov factorization**.  The latter
is dynamics, not a consequence of append covariance.

Thus `x/q` is now known to extend as genuine global state data on an infinite
legal causet family.  A state assignment on every causet is not yet proved.
The next possible selector is the smallest common larger causet containing a
repeated-top region and a shear-rich theta region: classify its global positive
states and compatible restrictions without assuming product factorization.

## Common `K3,3` cross-context state: covariance still does not select

That common carrier is the six-event causet with one minimum, three middles,
and two incomparable tops.  Its nine Hasse edges have incidence rank five and
`H1=F3^4`.  Writing the four holonomies as a `2 x 2` matrix makes the two
contexts literal restrictions of one carrier: a row is a shear-rich theta
region, a column is a repeated-top region, and one entry is their shared
diamond.

The actual `S3(middles) x S2(tops)` action, together with charge conjugation,
has 24 elements on the 81 global records.  Exact enumeration gives ten orbits
of sizes

```text
1,12,4,6,6,12,12,24,2,2.
```

The corresponding invariant-state simplex has affine dimension nine.  Orbit
states realize every `p0=Pr(g=0)` between zero and one, and strictly positive
states on all 81 records exist for every tested interior value.  Hence the
complete one-cycle ratio `x/q=(1-p0)/(2p0)` survives on the first common
cross-context carrier.

The regional maps make the reason precise.  The theta invariant state space
has affine dimension two, the repeated-top space dimension three, and their
combined restriction image dimension four—the maximum possible after imposing
their one shared scalar equation, equality of the common diamond marginal.
The map from global states retains a five-dimensional kernel of correlations
invisible to both regional reads.

Two exact orbit families demonstrate this freedom.  They have the same theta
restriction and the same one-cycle marginal but place the nonzero top fluxes
in aligned versus anti-aligned two-point orbits.  Their repeated-top
restrictions differ by TV `1-p0`, while their theta TV is zero.  Global
correlations therefore reconcile shear covariance with every common marginal;
product factorization was precisely what removed those correlations in the
conditional uniformity argument.

This closes the most plausible finite-kinematic selector route.  Fusion,
positivity, Bell locality, repeated append, actual shear covariance, and
cross-context agreement determine the state spaces and restriction maps but
not `x/q`.  The remaining options are:

1. prove an all-tower invariant-state theorem on `K_(N+1,3)` and see whether a
   projective-limit condition narrows the finite freedom;
2. derive a primitive positive transfer whose unique stationary state supplies
   the ratio;
3. adopt an explicitly named state principle such as maximum caliber; or
4. retain the ratio as cosmological boundary-state data.

Finite covariance and positivity alone should no longer be expected to select
the numerical retirement contrast.

## Projective-limit classification and the law/state dichotomy

The full common-context tower settles the last kinematic selector.  Let `C_N`
have one minimum, three middles, and `N` incomparable tops above every middle.
Its Hasse graph is `K_(N+1,3)` and exact incidence gives

```text
H1(C_N;F3)=F3^(2N).
```

The holonomies form `N` rows in `X=F3^2`.  Actual middle automorphisms act by
the certified theta representation on every row, top automorphisms permute
rows, and charge conjugation negates them.  Assuming the explicit projective
rule that marginalizing a top returns the ancestral state, every invariant
one-row law `mu` has the all-depth extension

```text
P_N=mu^tensor N.
```

The one-row causal/conjugation orbit sizes are `(1,6,2)`, with `p0` values
`(1,1/3,0)`.  Their convex hull is the full interval.  Full-support product
towers exist at every interior `p0`, and common-latent towers with the same
marginals retain order-one correlations.  Exact finite censuses give
`3,10,26,66` global orbits through four tops and reproduce the `K3,3` result
at `N=2`.

Classical finite-alphabet de Finetti gives the complete diagonal projective
classification:

```text
P_N = integral mu^tensor N dLambda(mu).
```

The mixing measure `Lambda` must be invariant under the induced finite middle
and conjugation action.  It is cosmological state data; its nontrivial support
stores durable relational correlations.  Projectivity classifies this state
space but cannot select `x/q`.

This supplies a qualified composition--marginalization dichotomy for the
architecture.  Law-side maps meet nonlinear composition and coherence
equations, which can isolate their parameters.  These diagonal state-side
objects meet affine restriction maps, and the explicit product section
preserves every invariant marginal.  This is not a universal theorem that all
regional state assignments extend; it is the mechanism theorem for the
certified incidence tower.

The maximum-entropy calculation is exact but conditional.  Uniform counting
measure on the 81 `K3,3` records gives `p0=27/81=1/3`, hence `x/q=1`.  At every
depth, `H(P_N)<=N log 9`, with equality only for the iid uniform tower.  Thus
maximum **record** entropy selects the symmetric point, but only after adding
a counting/Haar prior with no further dynamical constraints.  This is the
zero-extra-constraint specialization of maximum caliber, not a derived path
caliber law.

The finite and projective kinematic state-selection funnel is therefore
closed.  The remaining physical choice is recorded once in
`state_selection_principles.md`: maximum record entropy, a separately derived
primitive reflection-positive transfer, or cosmological boundary-state data.

## Reflection-transfer classification: the metric is the state

The final dynamical selector audit finds no hidden parameter-free primitive
transfer in the certified maps.  Normalized cone contraction, schedule use on
diagonal probabilities, and ancestral row transport act as identity.  Charge-
conjugation averaging projects onto the full reflection-state segment.  The
fusion hazard retains its evaluation weights, and the positive incidence heat
kernel was already rejected as the measured growth transfer.  None is
primitive on the one-cycle probabilities.

There is an exact conditional selector.  Every counting-self-adjoint,
charge-conjugation-covariant Markov kernel on `Z3` has the form

```text
K(b,d)=((1-2b,b,b),
        (b,(1-b+d)/2,(1-b-d)/2),
        (b,(1-b-d)/2,(1-b+d)/2)),
```

with spectrum `(1,1-3b,d)`.  In the positive region
`0<=b<=1/3, 0<=d<=1-b`, every `b>0` member is primitive and has the unique
uniform stationary state.  Thus a whole rate family robustly predicts
`x/q=1` once the counting/Haar reflection metric is adopted.

The converse closes the loophole.  For every strictly positive reflection
state `pi=(t,(1-t)/2,(1-t)/2)` and `0<epsilon<=1`,

```text
K_(pi,epsilon)=(1-epsilon)I+epsilon 1 pi
```

is primitive, `pi`-reversible, and positive self-adjoint in the `pi` reflection
metric.  Its unique stationary state is `pi`.  Reflection positivity and
primitivity therefore cannot select the evaluation state until their inner
product has been fixed independently.  Choosing the counting metric is the
maximum-record-entropy/Haar prior in transfer language.

The fork/join selector does not evade this result.  Its one-cycle shadow
`k=g+h` sends iid branches by convolution, but an allowed common-latent joint
state with `h=g` gives `k=-g` and preserves every reflection marginal.  An
anti-latent state with the same marginals and `h=-g` gives `k=0`.  The join is
not a closed map of the marginal without a correlation law.  Fresh branch
independence was the load-bearing selector in the previous diamond theorem.

Consequently the transfer route is closed with the present architecture.
State selection now requires either the explicit Haar/maximum-entropy
principle or genuinely new dynamics that fixes both a primitive transfer and
its reflection metric without using the desired state.  Otherwise the
symmetry-invariant de Finetti mixing measure remains cosmological boundary
data.

## Integrated toy-model status and the law/state compatibility cone

The shared archive, locality, comparison, and state interfaces now define a
closed finite model family, but not one unique geometry kernel.  The honest
specification has two variants:

```text
passive decorated CSG    ordinary precursor append; unread geometry classical
bounded retirement      effective active-block dynamics; diagonal state feedback
```

No theorem identifies the retirement process with a CSG coupling sequence.
It is a consistent alternative coarse dynamics requiring exclusive handles,
fixed active width, replacement births, and a survival scale.

Integrating the fusion and state results produces one new exact constraint.
Let the one-cycle state be

```text
p=(t,(1-t)/2,(1-t)/2),
r=x/q=(1-t)/(2t),
```

and let `q0=a(0)` be the law's neutral survival scale.  Charge conjugation
gives `a=(q0,r q0,r q0)`, so the only survival values are

```text
(q0,r q0,r^2 q0).
```

Strict survival and retirement require

```text
0<t<1,
0<q0<min(1,r^-2),
```

or, at fixed `q0`, `t>sqrt(q0)/(2+sqrt(q0))`.  Law and state therefore form a
compatibility cone rather than a Cartesian product.  Positivity narrows but
does not select the cosmological state.  Rescaling `q0` separately for every
state restores the full interior family at the price of a state-dependent law
timescale.

The equality face is not generically a critical surface.  At the exact control
`q0=1/4,t=1/5`, the only zero-retirement pair is `(1,2)`, whose forced
survival fusion produces charge zero and destroys the exceptional pair.
Exact unordered charge chains through width 20 remain irreducible, aperiodic,
and positive-retirement for three extreme two-newborn correlation laws.  At
width 12 the gap is `0.184374` on the face and `0.182842` immediately inside;
there is no face-specific collapse.  The face should therefore be called the
loss-of-uniform-ellipticity face.  Only its closure endpoint
`(q0,t)=(1,1/3)` has zero retirement in every channel and recovers the old
gelling boundary.  See `support_law_state_cone_boundary_gate_result.md`.

The endpoint itself now has a quantified scaling law.  Put
`s=sqrt(q0)=1-epsilon` along the equality face.  Its endpoint retirement
activity is `(4/3)epsilon+O(epsilon^2)`.  The exact constant-hazard moment
closure gives `E[Q]/E[M^2] -> 1/(1+z)` when `rho=z/K`; retaining the full Z3
charge/mass process therefore predicts `1/(1+4K epsilon/3)`.  A 57-run scan
through `K=128` finds activity coefficient `1.325204`, mean-mass exponent
`-0.931083`, and maximum parameter-free condensation-curve residual
`0.034379`, with equal and conjugate two-birth controls preserving the effect.
This is an internally selected mean-field **mass-condensation crossover** of
the bounded-front extension, not a spacetime continuum: at small
`K epsilon`, one or a few causal blocks carry macroscopic active mass.  A
continuum claim now requires an intrinsic geometric observable that scales on
this partition.  See
`support_law_state_endpoint_mass_scaling_gate_result.md`.

The causal-geometry audit prevents promoting that mass crossover to a
dimension estimate.  Fixed-width retirement never specifies the precursor
down-set of a replacement singleton.  One birth over two opaque inputs has
three parent-exchange precursor orbits; two exchangeable births have seven;
and even a common-future requirement leaves three retirement orbits.  All 336
local disjoint branch combinations commute, while the same mass update spans
three-event ordering fractions `0,1/3,2/3`.  Hence a geometry simulation would
currently measure an inserted precursor convention.  If the ambient decorated
causet is retained, block union is simply its induced order; the load-bearing
missing construction is then a coupled ambient-CSG precursor law plus
retirement eligibility/backreaction.  See
`support_retirement_geometry_precursor_nonselection_gate_result.md`.

The follow-up identifies the cleaner construction.  Ordinary
transitive-percolation CST already has an intrinsic active frontier:
`Max(C_n)`.  Its exact recursion is
`K_(n+1)=1+Binomial(K_n,1-p)`; at fixed `p` it has limiting mean `1/p`,
variance `(1-p)/[p(2-p)]`, and one causal retirement per append on average.
An exhaustive finite audit closes all 376,292 disjoint append squares and
recovers final-causet path weight `p^L(1-p)^I`.  On the prior tuned
`p(N)~log(N)/N` trajectory the frontier grows as `N/log(N)`, hence diverges
while occupying a vanishing fraction of the immutable archive.  This demotes
the filler-restored fixed-width process to an optional effective block model:
its `q0` law is not identified with `1-p`.  What remains missing is no longer
causal geometry itself but a decoration/state-sensitive modification of the
ambient CSG weights that preserves Bell causality and DGC.  See
`canonical_maximal_frontier_csg_retirement_theorem.md` and
`support_canonical_maximal_frontier_csg_retirement_gate_result.md`.

The ambient backreaction classification now has a positive answer at the
abstract marked-causet level.  A newborn type `b` sampled from `mu` selects an
old typed event `a` with probability `p(a,b)`.  Transitive closure gives an
exact normalized precursor law.  Bell spectators cancel, and the two-birth
antichain proves that full-support DGC forces the endpoint kernel to be
symmetric.  The final history weight is a product of `mu` over events, `p`
over Hasse links, and `1-p` over incomparable pairs.  A nonconstant symmetric
kernel produces genuine diagonal state-to-geometry backreaction and a typed
Poisson-binomial maximal frontier; a source-only old-tip hazard is rejected.
The finite audit closes 111,573 DGC squares and 59,976 Bell comparisons.

This theorem assumes a primitive immutable endpoint type.  The project's
provenance tower and holonomy/provenance Fourier pairing supply a candidate on
certified supports, but their all-causet chart-independent realization inside
this kernel remains the next bridge.  See
`symmetric_endpoint_kernel_decorated_csg_theorem.md` and
`support_symmetric_endpoint_kernel_csg_backreaction_gate_result.md`.

The first realization attempt separates a genuine carrier success from a
support failure.  The newborn provenance trit is anchor-interchanger
invariant, and on the peer cylinder it admits a covariant nine-outcome
three-edge incidence refinement.  Both the raw endpoint weight and final `E6`
archive refoliate.  But the fixed tower omits every linked-cap outcome.  Those
outcomes have positive kernel weight and change the Hasse support and cycle
rank; the peer cylinder therefore carries only `109/576` of the normalized
law.  Conditioning back onto it yields 162 DGC failures, maximally `4/665`,
while the constant-kernel control passes.  The exact obstruction is
`Z_equal-Z_different=(q_same-q_different)^2/3`.

Accordingly the next architecture is not another scalar correction to the
peer tower.  It is a geometry-indexed provenance functor: linked and unlinked
causal branches carry different archive fibers and must be compared on their
common completed boundary.  See
`endpoint_kernel_provenance_support_closure_no_go.md` and
`support_endpoint_kernel_provenance_tower_realization_gate_result.md`.

The minimal geometry-fibered repair now passes.  Add a common future cap to
the linked and peer interiors and impose zero internal divergence on oriented
`F3` edge flows.  Both bulk spaces cover the same `A4` boundary; the peer has
an `F3^3` cycle torsor of 27 fillings per boundary, whereas the linked bulk has
one.  Uniform-fiber coisometries compare their common invariant sectors while
an exact Fourier basis retains all 26 nontrivial peer cycle modes.

For endpoint types `a,b`, the direct sum with amplitudes
`sqrt(1-p(a,b))` and `sqrt(p(a,b))` is normalized.  A complete two-outcome cap
rotation makes the comparison unitary and supports a nonzero gauge-invariant
geometry cross term without postselection.  Disjoint copies commute and Bell
spectators cancel.  This closes one local linked/peer decision, not the full
multi-junction law.  See
`geometry_fibered_incidence_provenance_junction_theorem.md` and
`support_geometry_fibered_incidence_provenance_junction_gate_result.md`.

The first overlapping composition square now gives an exact answer.  Glue
two cells along their common source and cap but no edge.  Their disconnected
intersection has Mayer--Vietoris dimension one.  In the peer/peer,
peer/linked, linked/peer, and linked/linked sectors, the local/global cycle
dimensions are `6/7`, `3/4`, `3/4`, and `0/1`.  Thus a no-seam tensor product
misses an exact factor three of the scalar conserved-flow archive in every
geometry branch.  Boundary contraction can hide this failure, so the
cap-only square is not a sufficient pseudonaturality test.

Every merged boundary label has exactly three compatible pairs of local
source/cap flow allocations.  Retaining this already-present `F3` allocation
seam supplies all three missing cosets and is both necessary and sufficient;
it is not a new primitive datum.  The full `F3^2` decoration therefore retains
the
corresponding nine-state doubled seam, exactly in line with the earlier
Mayer--Vietoris and pointed-double ledgers.  The seam is branch independent,
so it changes neither normalized endpoint probabilities nor Bell spectator
odds.  The architecture has therefore passed its first full-archive overlap
composition gate, conditional on the existing Gauss/counting bridge.
See `overlapping_geometry_junction_seam_composition_theorem.md` and
`support_overlapping_geometry_junction_seam_composition_gate_result.md`.

The three-cell associator now passes as well.  The union has a two-dimensional
scalar seam in every one of its eight peer/linked branches.  Each of its 2,187
merged boundaries has nine local allocation triples.  The seam trees adapted
to `((UV)W)` and `(U(VW))` differ by the same determinant-one `GL(2,3)` matrix,
and all 19,683 allocation comparisons satisfy exact roundtrip and strict
three-chart cocycle identities.  This affine permutation retains the entire
Fourier archive: eight nontrivial scalar modes, or 80 on the 81-state full
`F3^2` seam.  It also leaves all three endpoint probabilities normalized.

Thus parenthesization is chart choice, not a new dynamics, phase, or register.
The archive is pseudonaturally associative with a strict chart cocycle, not
literally strict in one fixed coordinate basis.
See
`three_geometry_junction_seam_associator_theorem.md` and
`support_three_geometry_junction_seam_associator_gate_result.md`.

The four-cell pentagon now closes.  Each of the five binary trees constructs
its own rank-three seam basis and independently completes the global incidence
archive in all sixteen peer/linked branches.  Every merged scalar boundary
has 27 allocation states.  The five tree changes are `GL(3,3)` permutations;
the long and short Stasheff routes agree exactly on all seam coordinates, and
all five-chart cocycles close.  The full `F3^2` seam preserves all 728
nontrivial modes of its 729-state archive, while four endpoint decisions stay
normalized.

This is the canonical phase-free incidence pentagon.  It requires no new
register but does not forbid or select a separate quantum comparison
3-cocycle.  The next obligation is arbitrary-cover coherence or, first, an
all-rank theorem for the common-source/cap carrier—not another local scalar
normalization.  See `four_geometry_junction_seam_pentagon_theorem.md` and
`support_four_geometry_junction_seam_pentagon_gate_result.md`.

The entire common-interface family now closes analytically.  For `n`
edge-disjoint connected cells sharing only source and cap, the seam dimension
is `n-1`, every merged boundary has `3^(n-1)` allocations, and every ordered
binary tree is an affine coordinate chart obtained from left-subtree source
totals.  Recursive decoding proves the strict chart-groupoid law, so every
associahedron commutes.  Source-to-cap paths realize every chart as an actual
incidence-cycle complement, not merely a label convention.  The census through
`n=7` checks 196 trees and all 252 peer/linked branches with zero failures.

No larger-rank test on this same carrier is informative now.  The next useful
gate must change the nerve: unequal pairwise overlaps, a nontrivial triple
intersection, or a genuine overlap cycle.  See
`all_n_common_interface_geometry_junction_functor_theorem.md` and
`support_all_n_common_interface_geometry_junction_functor_gate_result.md`.

The first genuine overlap cycle now gives the expected correction.  Three
connected cells arranged on a triangle nerve have three disconnected
two-vertex pairwise interfaces and empty triple intersection.  In every one
of the eight peer/linked branches, the global incidence-cycle rank is four
above the sum of local ranks.  The original pairwise seam cycles supply only
three of those dimensions.  An explicit path lift of the unique triangle-
nerve `H1` class supplies the fourth and completes the global archive.

This is also visible before choosing bulk cycles.  Every one of 243 conserved
global boundary labels admits 81 compatible local allocation triples.  The
three original pairwise reads distinguish only 27 classes, with a uniform
threefold ambiguity.  One additional nerve coordinate gives a bijection.
Each of the three iterated-gluing orders instead sees one seam at its first
step and three at its second, because the composite intersection with the
last cell has four components.  Those three complete charts are affine
`GL(4,3)` transforms and satisfy the strict cocycle on all 19,683 allocations.

So the failure is precise and the repair is conservative: original pairwise
seams are not a complete descent ledger on cyclic covers, but the full local
boundary allocation already contains the missing information.  Recompute
composite intersections or retain an equivalent derived Cech/chain ledger.
No new primitive register or incidence-sector phase is needed.  The scalar
archive deficit is a factor three; for `F3^2` it is a factor nine.  Arbitrary
nerves, higher Cech degrees and nonempty triple intersections remain open.
See `triangle_nerve_geometry_junction_cech_theorem.md` and
`support_triangle_nerve_geometry_junction_cech_gate_result.md`.

The nonempty-triple control now confirms that this extra coordinate is truly
topological rather than an artifact of arranging three cells in a picture.
Give all three pairwise interfaces one common vertex.  The nerve now contains
its triangular 2-simplex.  In every peer/linked branch, the seam quotient
drops from four dimensions to three, and the three pairwise seams already
complete the global incidence archive.  The lifted edge loop is still a
closed flow, but it lies in the pairwise-plus-local span: the filled face kills
its `H1` class.

At the boundary level, 27 global labels each have exactly 27 compatible local
allocations, and the three pairwise reads are bijective.  All three gluing
orders are affine `GL(3,3)` charts satisfying the strict cocycle on all 729
rows.  Iteratively this is `1+2=3`: after the first pair is glued, the
composite intersection with the last cell has three components because its
two interfaces meet at the triple point.

The empty/filled pair therefore establishes the first genuine Čech-boundary
relation in the geometry-junction archive.  Empty triangle: one extra scalar
nerve trit.  Filled triangle: that trit is redundant.  For `F3^2`, the archive
shrinks by an exact factor nine.  This supports the derived Čech/chain ledger,
but does not yet prove arbitrary-cover descent or physical gauge flatness.
See `filled_triangle_geometry_junction_cech_boundary_theorem.md` and
`support_filled_triangle_geometry_junction_cech_boundary_gate_result.md`.

These examples now collapse into a general theorem.  For every finite
connected union of connected edge-disjoint cells with vertex-only overlaps,
build the bipartite incidence multinerve `K`: cells on one side, shared global
vertices on the other, and one edge per membership.  Then

```text
H1(global)/direct_sum H1(local cells) = H1(K).
```

The proof is the conserved-flow ledger itself.  Once local cycles are
quotiented, each cell contributes only a zero-sum divergence allocation on
its shared vertices.  Global merging sets the sum at each shared vertex to
zero.  Those two constraint families are exactly the incidence equations for
a cycle flow on `K`.  Thus the seam is not an added register: it is the kernel
already implicit in compatible local boundary allocations.

For a connected cover the dimension is

```text
sum_v (number of cells containing v - 1) - number of cells + 1.
```

This formula recovers the two-cell seam, the `n-1` common-interface family,
the four-trit empty triangle and the three-trit filled triangle.  It also
explains why the ordinary nerve is inadequate: it forgets multiplicity and
disconnected components of overlaps.

The census exhausts 1,167 connected cover patterns through four cells/four
shared vertices, 18,872 tree/cycle cell branches and 50,126 insertion orders,
then checks structured families through seven cells.  Every multinerve basis
lifts and every Mayer–Vietoris order agrees.  This closes finite kinematic
descent for the declared vertex-overlap category.  Shared edges require a
full Čech–cellular total complex; quantum phases and dynamics remain separate.
See `general_vertex_overlap_incidence_multinerve_theorem.md` and
`support_general_vertex_overlap_incidence_multinerve_gate_result.md`.

The first shared-edge extension now closes the complete two-cell graph-cover
problem.  For overlap subgraph `I=U intersection V`, local archives do not
embed as a literal direct sum: a cycle in `I` appears in both cells and must be
identified.  Simultaneously, disconnected components of `I` still create
relative allocation seams.  The exact statement is

```text
0 -> H1(I) -> H1(U) direct_sum H1(V) -> H1(U union V)
  -> reduced_H0(I) -> 0.
```

Thus `H1(I)` is the local-record relation space and `reduced_H0(I)` is the new
seam space.  The associated mapping cone has `C1(I)` in total degree two and
`C0(I)` in total degree one.  It adds relative overlap allocations, identifies
the two shared-edge copies, and quotients the boundary directions induced by
those edges.

This makes C41's boundary exact.  Its vertex multinerve predicts `|V(I)|-1`
directions; shared edges remove `|V(I)|-c(I)`, leaving the correct `c(I)-1`.
The test exhausts 1,099 labeled overlap graphs and 4,396 local geometry
branches with zero failures.  Connected shared trees add no seam, disconnected
components add seams, and shared cycles impose local relations.

The mapping-cone terms are existing intersection chains, not new decoration.
The remaining kinematic frontier is three-or-more-cell shared-chain descent,
where pairwise and higher intersections populate the full Čech–cellular total
complex.  See `two_cell_shared_edge_cech_mapping_cone_theorem.md` and
`support_two_cell_shared_edge_cech_mapping_cone_gate_result.md`.

That multi-cell frontier now closes at graph-chain level.  For any finite
subgraph cover, put the cellular chains of every `(p+1)`-fold intersection in
Čech degree `p` and use

```text
d=partial_cellular+(-1)^q partial_Cech.
```

The augmented total complex is quasi-isomorphic to the union graph.  Each
individual global vertex or edge proves the statement: the cells containing
it form a nonempty simplex, whose augmented Čech chain complex is exact.

The first nontrivial three-cell realization makes the higher columns
operational.  Triple `C0` imposes the relation among three pairwise seam
ledgers.  Triple `C1` imposes the relation among three pairwise shared-edge
identifications.  Pairwise mapping cones alone overcount `H1` in 467 of 515
overlap configurations; omitting triple `C1` leaves spurious `H2` in 98.
With all columns retained, 4,120 private-cycle branches reproduce global
`H1` and have zero higher homology defects.

Thus finite graph-chain descent is complete: local cycles, seams, shared-edge
relations, and all higher-overlap coherences are different degrees of one
canonical total complex.  There is no residual freedom to invent additional
seam decorations.  The remaining bridge is physical rather than homological:
derive which completed-region cover and comparison amplitudes the CST growth
law actually supplies.  See
`finite_graph_cover_cech_cellular_total_complex_theorem.md` and
`support_three_cell_shared_chain_cech_total_complex_gate_result.md`.

The intrinsic maximal-shadow cover now supplies the classical dynamical half
of that bridge.  A single append sends every old maximal cell either to its
surviving cell or to the newborn shadow containing it, and this subordinate
map induces a chain map on the full total complex.  Disjoint births do not
always commute on raw cover coordinates: an old maximum selected by both
precursors maps to the first newborn along one path and the other newborn
along the other path.  The discrepancy is exactly a Čech chart change.  Both
newborn shadows contain the complete old cell, so the two maps are contiguous
and the standard signed prism is an explicit chain homotopy.

Consequently the shadow archive is functorial under append/refoliation in the
homotopy category, while its global `H1` conserved-flow ledger transports
strictly and injectively.  The exhaustive certificate checks 3,645 disjoint
append squares and 4,510 distinct shadow complexes; all 1,275 noncommuting raw
path pairs have nonzero prism homotopies and no old cycle is erased.  This is
the event-sourced architecture in its correct mathematical form: active
maximal-event indexes may be retired and rechosen, but immutable causal
incidence history remains the source of truth.

What remains is specifically quantum: lift the prism-natural chain transport
to the quotient Hilbert/instrument layer, determine whether coherent `Q` maps
respect it without an extra phase cocycle, and only then ask about amplitudes
between inequivalent final causets.  See
`causal_shadow_append_homotopy_naturality_theorem.md` and
`support_causal_shadow_append_naturality_gate_result.md`.

That quantum lift now exists in the declared counting/Haar branch.  Dualizing
the injective append map on `H1` gives a surjective restriction on the finite
holonomy group.  Its normalized pushforward

```text
Q_r|x>=|r(x)>/sqrt(|ker r|)
```

is a coisometry, and its adjoint creates the coherent uniform superposition
over every compatible extension record.  Kernel cardinalities multiply for
composable surjections, so direct and sequential `Q` maps agree.  The two C44
birth orders therefore produce literally the same quantum operator.  Keeping
the orthogonal complement of `Q^*Q` as a second outcome gives an
outcome-complete instrument; all non-diagonal descended effects are also
order independent.

The census passes all 3,645 squares through final cycle rank four and Hilbert
dimension 81.  This closes existence of the finite classical-and-quantum
transport on the intrinsic shadow/Haar branch.

It does not make phase selection disappear by rhetoric.  Translation
covariance forces label-dependent phases to be constant, but a scalar
projective swap phase can survive the three-birth braid.  The current branch
is strictly phase free because its positive counting-cone `Q` has
nonnegative entries and the cross-context comparison theorem fixes the
remaining scalar to one.  Thus an extra phase is unnecessary in the adopted
model, while bare chain homotopy does not forbid projective alternatives.

The remaining fork is now selection versus observability: either derive the
positive counting branch from the causal dynamics, or construct a coherent
superposition of refoliations that could operationally detect the optional
square cocycle.  Inequivalent-final-causet amplitudes remain beyond this
transport theorem.  See `causal_shadow_quantum_prism_lift_theorem.md` and
`support_causal_shadow_quantum_prism_lift_gate_result.md`.

The observability test resolves that fork for the frozen schedule algebra.
Before order is recorded, a coherent two-path control measures a scalar square
phase by `X` and `Y` fringes.  Once which order occurred is copied into durable
orthogonal schedule records, the phase becomes GHZ-like global information:
every proper subsystem and every classical schedule observable is exactly
blind to it.  A joint `X`/`YX` parity measurement on every copy recovers the
full oriented phase, but that measurement belongs to a larger nonclassical
completed-region recovery algebra.

The result holds through five redundant copies and on the nontrivial
`3 x 27` C45 coisometry.  The geometry/archive marginal is phase independent,
all local order-record marginals are phase independent, and disjoint
spectators cannot signal through the phase.  Both complementary eraser
outcomes are retained, so the positive result is not postselection.

Thus optional projective phases are operationally superselected by the
existing append-only database-log architecture.  They are not destroyed—the
complete dilation retains them—but no current observer can read them.  Making
them physical requires both coherent alternative birth orders and a new
global instrument with access to every schedule copy.  The existing cap and
classical record algebra do not provide that bridge.  See
`refoliation_phase_superselection_quantum_eraser_theorem.md` and
`support_refoliation_phase_observability_gate_result.md`.

There is now a precise positive answer for inequivalent boundaries that
actually reconverge.  For stems `P,P'` inside a specified common future `R`,
the positive-Haar transport defines

```text
K_R(P,P')=Q_r Q_s^*.
```

This normalized common-extension operator is a partial isometry.  Its rank
is `3^c`, with `c` the dimension of the cycle information shared by the two
embeddings; its nonzero singular values are all one, and its initial
projector plus complement form a complete positive instrument.  Subsequent
common growth cannot change it because the added coisometry cancels as
`Q_t Q_t^*=I`.  Hence comparison is local to causal reconvergence rather than
to a preferred final cap.

The census checks 8,852 nonisomorphic incomparable stem cospans through five
events, with zero failures.  A larger shared-diamond example has rank three,
whereas independent diamond/theta cycles have rank one.  This contrast is
also the limitation: the abstract endpoints alone do not choose how their
cycles meet.  The causal cospan is physical comparison data.  An amplitude
between unrelated universes would still require a law or state selecting or
summing cospans.  See `common_future_causal_boundary_comparison_theorem.md`
and `support_common_future_cross_comparison_gate_result.md`.

Common refinability now has a complete finite answer.  Strip any cospan down
to the union `D` of its two endpoint images.  Two cospans over fixed endpoints
have a common stem refinement iff these colored boundary spans agree up to an
endpoint-compatible isomorphism.  When they agree, their free amalgam over
`D` is a common future; when they do not, an injective common refinement would
have to change an endpoint equality or order relation and is impossible.

The quantum comparison sees the derived subdirect relation

```text
L_D=im[H^1(D)->H^1(P)+H^1(P')]
```

exactly: `support(K_D)=L_D`.  It therefore distinguishes every cohomological
relation, including equal-rank relations with different cycle matching.  It
does not see every classical span distinction.  Identified and distinct
singleton endpoints both give `K=(1)` although they lie in incompatible
causal refinement sectors.

This separates the architecture cleanly.  Boundary-span sectors are the full
causal gluing data; positive-Haar `K` is their rigid, future-stable quantum
cycle comparison.  The remaining freedom is a law/state measure over spans,
not per-cospan normalization.  The 17,406-leg causet census and all 107 small
subdirect relations pass.  See
`common_refinement_boundary_span_sector_theorem.md` and
`support_common_refinement_comparison_sector_gate_result.md`.

The growth law does not by itself close the remaining measure question.
CSG supplies a normalized DGC measure on complete causet histories.  A span
measure additionally needs a comparison query: a conditional rule selecting
which two embedded stems are being compared.  Once such a relabeling-
covariant selector is declared, its pushforward to boundary spans is
automatically normalized and becomes exactly cut consistent when the selected
span is stored durably.

But covariance does not select the selector.  Uniform occurrence weighting
and size-biased weighting are both fully covariant and normalized yet differ
by total variation as much as `0.360084` in the five-event census.  The gate
checks four positive CSG coupling families, 1,628 transitions and 352
coupling-resolved unlabeled classes with exact zero normalization, DGC and
durable-cut defects.

This also settles what kind of sum the current architecture supports.  With
orthogonal span records the result is a classical block-diagonal mixture of
complete C47 instruments.  A coherent sum would require relative phases and
a global complementary measurement erasing every span record; those data are
not present in CSG probabilities.  See
`csg_history_vs_boundary_span_measure_theorem.md` and
`support_csg_boundary_span_measure_gate_result.md`.

The canonical integrated specification is
`minimal_cst_quantum_cosmology_model.md`.  Its prediction ledger distinguishes
derived contracts, finite-support theorems, state-dependent observables,
conditional bridges, and open claims.  The phase-zero `Q_raw` endpoint gate
already supplies a normalized, gauge-invariant off-diagonal between
nonisomorphic **internal** geometries sharing one completed physical boundary,
with exact complementary-record recovery.  C44--C49 now extend the finite
comparison architecture to the intrinsic maximal-shadow functor, specified
common-future cospans, boundary-span refinement sectors, and
selector-conditional classical span measures.  Unrelated endpoints, the
selector, and coherent span phases/eraser remain open.

C50 adds the first held-out geometry response: a declared biased strong D41
endpoint kernel roughly halves the large-`N` interval-abundance error at
matched ordering density.  Its frozen-kernel midpoint-scaling cross-check
fails on the largest local intervals, so this is a genuine partial locality
repair rather than manifoldlike spacetime.  The current accurate label remains
a decorated quantum-causal process toy model with finite completed-region
quantum geometry and conditional semiclassical backreaction—not continuum
quantum gravity.  The next geometry law must satisfy ordering fraction,
interval abundance and midpoint scaling jointly, while the all-causet
incidence/provenance realization and selection of its state and running remain
explicit bridges.

## Exact-sum coarse-graining stop theorem

The finite-heat blocking question now has an analytic endpoint.  Every
deterministic exact-sum CPTP channel has a provenance-record Gram dilation,
minimum environment dimension `|G|`, the classical-convolution output
diagonal, and a pure output exactly when its conditional environment vectors
are collinear.  Translation covariance leaves a full positive-definite
difference-kernel cone rather than selecting one record identification.

On the `F3^2` finite-heat cell, finite Bochner theory classifies that entire
cone.  All nine relative Fourier sectors are nonzero and cannot be character
aligned; every covariant output has purity at most `0.922460661278`.  Coherent
Haar is the exceptional permitted ray because its eight nontrivial relative
sectors vanish, but it is not selected by exact sum, trace preservation, or
translation covariance.  The conditional zero-character fold remains a
valid completed-boundary outcome, not deterministic RG.

This result is recorded as D43--D44 in the prediction passport.  It strengthens
the existing law/state separation and closes further sum-channel scans on this
cell without changing the accurate programme label.  See
`covariant_exact_sum_channel_purity_theorem.md` and
`exact_sum_coarse_graining_programme_regroup.md`.

## All-causet carrier state and materialized views

D45 constructs the first state section on every finite causet rather than a
named support family.  After choosing the coherent trivial-character/Haar ray,
place one copy on every immutable Hasse edge.  Maximal append preserves every
old edge, so the child carrier factors as the parent times the new edges;
automorphisms and independent-birth refoliations merely permute equal factors.
The resulting cycle reads are Haar and sit in the law/state cone at `t=1/3`,
`r=1`, `0<q0<1`.

Derived registers force an important refinement.  Copying a recomputed full
incidence view and then forgetting it by bare partial trace dephases the old
coherent archive by exact distance `1-9^(-rank B_+)`.  A deterministic view is
nevertheless projective under the explicit channel that uncomputes the child
view, traces new archive factors, and recomputes the parent view; those channels
compose on all nested appends.  The architecture is therefore a quantum
process with named restriction maps, not a collection of pure materialized
snapshots connected by ordinary partial trace.

This closes the immutable edge carrier and deterministic incidence/holonomy/
seam views once the state ray is supplied.  It does not derive that ray or yet
assemble stochastic payload instruments, completed-boundary outcomes, and
durable measurement records.  See
`all_causet_edge_haar_state_process_theorem.md` and
`support_all_causet_edge_haar_state_gate_result.md`.

## First stochastic all-causet process layer

C51 attaches a genuine sharp record to the minimal rank-one diamond closure.
Conditional on the new rule “publish the fresh holonomy at closure,” the
gauge-invariant `F3^2` read has nine equiprobable branches on the D45 state.
The branch instrument is complete, repeatable and affine covariant; it leaves
prior geometry cylinders and disjoint durable spectators unchanged, and two
edge-disjoint closures commute branch by branch.

The distinction among maps is load-bearing.  Unread physical publication
dephases the old relative edge mode by distance `8/9`.  D45 joint uncomputation
recovers the counterfactual unmeasured parent only by erasing the fact.  A
pointer-local `do(R=0)` cannot restore coherence and leaves holonomy Haar;
conditioning on `R=0` selects zero, at TV `8/9`.  A zero-Fourier eraser branch
does recover coherence, but only conditionally with probability `1/9`.

Thus ongoing fact creation is compatible with a causal process and does not
mathematically require a distinguished final boundary.  The trigger remains
new dynamics not selected by CST, conservation, or `Omega`; overlapping
closure reads and the full contextual payload/cap net remain open.  See
`rank_one_closure_publication_process_theorem.md` and
`support_rank_one_closure_publication_process_gate_result.md`.

## Dynamics is constrained but not selected

D46 makes the remaining gap more precise without adopting CSG. A complete
growth law must distinguish (i) whether an update occurs, (ii) its holding
rate or clock, (iii) its conditional child kernel, and (iv) any publication
instrument. These are independent interfaces in the present architecture.

Hard-constraint maximum caliber cannot close the gap: it returns its chosen
reference measure conditioned on the legal append paths. The exact append-DAG
census also shows that fixed-horizon uniformity is covariant but fails
projectivity, while locally uniform append choice is projective but fails
covariance. Two familiar covariant/projective CSG laws remain inequivalent;
they are witnesses of nonuniqueness, not adopted dynamics. The fixed-carrier
identity CPTP channel further proves that the current quantum contracts do not
force growth.

Accordingly the architecture's growth layer is an admissible-law interface,
not yet a first-principles law selector. This is O4. See
`growth_drive_maxcal_nonselection_theorem.md`.

D47 closes the amplitude-level version of the question. If `a_f` is any base
append amplitude and `V_f` is the D45 edge-Haar isometry, then
`W_f=a_f V_f` has exactly the base normalization and refoliation residual.
The same tensor statement holds for operator-valued append functors. The
current fibre therefore transports but does not select “which event”
amplitudes.

Retained publication is nevertheless physically nontrivial: it multiplies
the history decoherence functional by a positive record Gram matrix, retaining
the diagonal weights and suppressing only off-diagonals whose records are
distinguishable. Future-cap conditioning can produce a “will-have-been” route
selection only when a path-sensitive record and boundary effect are supplied;
a common fibre-blind cap cannot do so. See
`amplitude_fiber_blind_lift_theorem.md`.

The first non-spectator cell also exists. C52 lets the gauge-invariant
rank-one `F3^2` holonomy of a completed diamond control amplitudes for two
legal nonisomorphic fifth-event targets. `GL(2,3)` covariance leaves exactly
two control orbits, zero and nonzero; a positive nondemolition instrument has
one geometry-amplitude vector on each orbit. A nonconstant pair passes
completeness, gauge, spectator, and refoliation tests, giving genuine
state-to-geometry correlation without CSG.

This is conditional local dynamics, not a selected or global law. The orbit
vectors remain free, and the binary cell is not normalized against every
other possible child. See
`minimal_holonomy_controlled_geometry_amplitude_classification.md`.

D48 shows that this local cell cannot simply be row-normalized into a global
law. The resulting all-child kernel passes normalization and the tested
disjoint-spectator odds but fails refoliation. The general positive path-
consistent repair is a Doob transform by a harmonic endpoint function.
Finite-cap functions work exactly but move the early amplitudes when the cap
moves, so they are boundary-conditioned processes rather than autonomous
growth. The minimal fixed inherited-holonomy exponential is harmonic only at
the fibre-blind point. See
`global_holonomy_amplitude_doob_boundary_theorem.md`.

D49 then closes the minimal autonomous-martingale loophole. Independent Haar
newborn cycle increments make accumulated holonomy a fully mixing finite
chain, whose positive harmonic functions are constant. Durable increment
records permit nonconstant product martingales, but these are precisely
likelihood ratios for alternative increment laws and remain parametrically
unselected. If their conditional mean is one in each geometry branch, they
leave the geometry distribution exactly fixed; geometry changes only when a
branch-dependent mean is inserted. Thus durable memory enlarges the measure
class without deriving a growth law. See
`newborn_increment_martingale_nonselection_theorem.md`.

D50 closes bare support selection. For any legal maximal append, old Hasse
edges persist and the new edges form a star, so restriction of the decorated
archive has a nonempty `G^k` fibre of size `9^k`. The zero assignment extends
every parent, while normalized Haar gives the entire fibre mass one. Even
fixing old incidence or the naive total charge leaves every geometry child
available. Raw fibre counting and selected nonzero newborn charges can bias
weights or support, but each is extra physical input. See
`decoration_extension_support_nonselection_theorem.md`.

D51 reorganizes the remaining possibilities in finite-instrument normal
form. A classical geometry outcome `D` is controlled by
`E_D=Phi_D^dagger(I)` and has probability `Tr(rho E_D)`. Scalar effects are
exactly state blind; non-scalar effects are primitive law data; effect kernels
permit state/resource-dependent access; terminal effects are boundary data;
and coherent geometry comparison must occur before classical publication.

C53 supplies a deliberately minimal access model. An append consumes
`ell=k-c` units, its number of independent causal-cone cycle closures, from a
finite durable resource satisfying `R+L=B`. The support is intrinsic,
projective, spectator local, and refoliation invariant. It changes the set of
allowed geometries without a fibre weight, but the resource and initial `B`
are explicit new cosmological-state/model inputs and no probabilities are
selected. See
`backreaction_origin_normal_form_and_cycle_capacity_theorem.md`.

D52 supplies the decisive geometry check. Both the chain and antichain have
`L=0` at every size, so finite cycle capacity retains the full possible
ordering, height, and width extremes even at `B=0`. It removes a substantial
finite subset but cannot alone select extended or manifoldlike geometry.
Natural-label counting averages cannot repair that conclusion without adding
a measure. C53 therefore remains a consistent conditional access example but
is not promoted into the core model. See
`cycle_capacity_geometry_insufficiency_theorem.md`.

D53 fixes the observer interpretation operationally. Observers are causal
subsystems possessing durable records and future-supported read algebras, not
external agents or privileged events. The completed-diamond public holonomy
observer sees the diagonal `F3^2` algebra; its `GL(2,3)`-invariant part is
generated by zero/nonzero projectors. The exact all-child geometry-effect cone
has dimension eight and 20 non-scalar extreme points. Controlling two valid
base growth laws by those projectors gives a global non-scalar effect family
that inherits normalization, DGC and spectator locality sectorwise. The
observer algebra therefore permits backreaction but selects neither the base
laws nor a cone point, and the publication trigger remains separate. See
`observer_location_and_geometry_effect_cone_theorem.md`.

C54 asks whether two such observers can use those effects consistently when
their causal records overlap. On theta charts `(a,b)` and `(b,c)`, literal
common-operator equality is scalar-only, but the correct fiber-product test is
weaker: both local reads must be conditional marginals of one positive effect
on `(a,b,c)`. With the canonical Haar conditional expectation, the compatible
binary effects form an exact hexagon inside the D53 square. It removes the
sharp `(1,0)` and `(0,1)` responses but retains a two-dimensional non-scalar
family with maximum contrast `2/3`. Thus observer overlap supplies a real
positivity constraint without selecting a unique backreaction law. This is an
effect-level result; multioutcome completeness and channel-level overlap
composition remain open. See
`overlapping_observer_effect_compatibility_theorem.md`.

C55 solves multioutcome completeness on the same carrier. Writing `A,B` for
the two five-orbit geometry distributions, globalization is possible exactly
when `sum_i(A_i-2B_i)_+<=1/3`; this is precisely the simultaneous family of all
C54 binary-subset conditions. The compatible polytope is still
eight-dimensional, with 105 vertices. Every sharp non-scalar D53 vertex is
removed, while 100 unsharp non-scalar vertices survive. Overlapping observers
therefore force record-sensitive geometry response to be intrinsically
probabilistic in at least one sector, but they do not determine which response
occurs. The remaining overlap question is sequential CP/refoliation
composition, not another static effect-cone calculation. See
`overlapping_observer_multioutcome_effect_theorem.md`.

C56 moves from transported effects to an actual local growth 2-cell. The
`K_(2,4)` overlap carrier has seven append orbits, producing a twelve-
dimensional 301-vertex compatibility body with 294 non-scalar unsharp
vertices. Core `G=F3^2` makes the glued record 729-dimensional and changes the
maximum geometry TV from the scalar control's `2/3` to `8/9`, without changing
the vertex classification. All 324 pairs of spacelike maximal appends reach
the same endpoint after newborn exchange. For the canonical strongly
nondemolition completion, diagonal Kraus operators commute outcome by outcome,
its nonselective channels commute, and the full public diagonal algebra is
preserved. Thus post-publication CP refoliation cannot choose among the
remaining effects. Identical effects with a record-disturbing CP completion do
fail, so this conclusion depends essentially on durability. The construction
uses one remembered two-slot base and is not yet an autonomous law on every
intermediate causet. See
`actual_carrier_observer_cp_refoliation_theorem.md`.

C57 moves the test before publication and corrects one further carrier
assumption. The old four-dimensional phase memory is a scalar-`F3` control;
the direct coherent lift of the actual `G=F3^2` core is `M4 tensor M4`, with
729 phase outcomes. Its diagonal-`S4` invariant commutant is
`M2+M3+C+C`, dimension 15, rather than an Abelian polarization pair. The 55
phase-orbit effects span a ten-dimensional noncommutative operator system and
generate that commutant. Consequently the raw positive-square-root orbit
instrument fails strict outcome-resolved refoliation for every positive
sharpness. The trace conditional expectation onto the four-dimensional
isotypic center restores CP refoliation and retains sector contrast
`(197/486)lambda`, but arbitrary classical postprocessings and `lambda` remain
free. Calling this center physical requires a new multiplicity-basis-blindness
principle, while collective multi-birth instruments or quantum interchangers
remain outside the gate. See
`prepublication_coherent_actual_core_refoliation_theorem.md`.

D54 applies the omitted internal chart gate and rejects the intrinsic reading
of that candidate. The 16 characters `C x C` span all six `F3^2` holonomy-dual
directions, but only identity and exchange of the two selected components
preserve them projectively. The other 46 elements of `GL(2,3)`, including an
elementary shear and a one-component sign change, admit no unitary
intertwiner. C57 therefore remains valid only after a decoration-component
frame is supplied; its four-sector center is not `GL(2,3)` canonical. This is
not a no-go for coherent carriers—the 729-character regular carrier is an
existence upper bound—but it stops adoption until the minimum jointly
`GL(2,3)`/`S4`-closed character carrier is classified. See
`full_core_coherent_gl2_covariance_obstruction_theorem.md`.

D55/C58 solve that minimum-carrier problem while separating intrinsic
minimality from continuity with the rejected frame. The joint
`GL(2,3) x S4` action has seven character orbits of sizes
`1,24,32,48,144,192,288`; every nonzero orbit spans the six-dimensional dual
holonomy module. Exact group cohomology gives `H^1=0`, so projective covariance
can be translated to literal covariance, and the unique 24-character orbit is
the exact minimum faithful proper carrier. Its rank-one weights pair a nonzero
decoration covector with one of three branch-pairing directions. The carrier is
multiplicity-free: its invariant algebra is Abelian with five sectors of ranks
`1,2,3,6,12`. A canonical 729-outcome holonomy phase frame reduces to seven
invariant effects, refoliates automatically, and distinguishes sectors by TV
up to `64/81`, but selects no geometry postprocessing. The 24-state carrier is
not an extension of C57; preserving all 16 old tensor weights has exact minimum
dimension 241. Neither continuity branch is adopted. See
`minimal_joint_covariant_coherent_carrier_theorem.md`.

D56/C59 resolve the operational part of that continuity fork.  On every
theta subgraph, only three of nine linear sections project the 24 global
weights to 24 distinct local weights, and no section is causal-`S3`
equivariant.  Section choice is therefore not an intrinsic restriction rule.
Canonical Haar marginalization is: it decomposes the 24-state carrier into
eight rank-three blocks, each exactly the old theta `M3` phase observer after
merging identical effects.  The local algebra is `M3^8`, dimension 72, with
`GL(2,3)` permuting the decoration-covector sectors.  Two overlapping theta
charts sew into four `M6` sectors indexed by projective decoration axes, and
their further marginals to the shared cycle agree exactly.  No scalar read
contains the old global `M4` simplex (maximum overlap `3/4`).  Thus the
24-state intrinsic carrier preserves the earlier local observer phenomenology
while replacing its frame-relative global scaffold; 241 is needed only if
literal old-frame inclusion is imposed.  Arbitrary-cover Haar descent remains
open. See `intrinsic_carrier_theta_descent_theorem.md`.

D57/C60 perform the first genuine rank extension. The absolute intrinsic
`K_(2,5)` carrier has dimension 40 but fails support locality: every character
reads the omitted branch, so no `K_(2,4)` face contains D55. Exhaustive
projective classification instead selects a unique minimum support-natural
carrier of dimension 120. It partitions into five disjoint literal 24-state
D55 sectors, one per four-branch face, permuted by `S5`. Its invariant algebra
is still Abelian, now with eleven sectors, and its conditional 6,561-outcome
phase frame reaches sector TV `502/729`. All twenty
`K_(2,5)->K_(2,4)->K_(2,3)` Haar squares commute exactly after retaining the
intrinsic parent-face sector. Independent rankwise minimality is therefore
replaced by minimum support-natural induction; the capacity increase is
durable causal provenance, not unexplained degeneracy. Arbitrary-rank closure
remains open. See `k25_intrinsic_carrier_tower_theorem.md`.

D58/D59 settle that arbitrary-rank question in two different directions. In
zero-sum branch-charge coordinates, D55 is the four-support type `(0,2,2)`;
therefore the literal support-natural family is exactly one 24-state atom per
four-branch subset, with `dim C_n=24 binom(n,4)` and
`C(R) intersect C(S)=C(R intersect S)`. At `n=6` the carrier has 360 states,
not the naive 720: each atom belongs to two five-branch faces, face pairs
intersect in D55, and unique parent-face provenance is replaced by minimal
four-support plus an overlapping parent cover. Exhaustive enumeration confirms
the carrier and all `S6` covariance. But its commutant is
`C^13 direct-sum M2 direct-sum M2`; the uniform phase effects generate the
whole non-Abelian algebra. Thus support-natural kinematics generalize while
C58/C60 strict phase refoliation does not. No center quotient or alternative
composition rule is adopted. See `four_support_carrier_gluing_theorem.md`.

D60/D61/C61 resolve the first interpretation of that obstruction. A
four-support cell is equivalently an unordered pair of five-branch parents;
no covariant rule selects one parent. The D59 effects and roots have large
off-cell blocks, so the two `M2` factors are coherent inter-support recoupling
channels, not two classical parent bits. Support expectation collapses them
to one common D55 `C^5` algebra. Compressing the old roots retains only
`0.791643` completeness weight, so it is not a channel repair. Conditional on
publishing support first, however, fifteen literal C58 instruments give a
normalized 105-outcome covariant commuting algebra `direct-sum_15 C^5`.
This construction is valid but its publication trigger remains unselected.
See `overlap_context_conditional_refoliation_theorem.md`.

D62 proves that this support-first choice is a natural tower on all thirty
rank-six-to-five-to-four chains, but it is already inequivalent to C60 at rank
five; descent validates both families and selects neither. D63/C63 then place
occasional observer-events inside the architecture. An eligible event reads
support with hazard `p`, giving reduced channel
`(1-p)rho+p Delta(rho)` while the record-included state remains pure.
Inter-support coherence survives by `product(1-p_k)`. Crucially, every
support-diagonal record-blind geometry law is unchanged: observation affects
classical topology only through later coherent recombination or a chosen
record-conditioned append kernel. Event eligibility, hazard and feedback are
therefore the next law variables, not consequences already hidden in CST.
See `context_first_phase_tower_theorem.md` and
`occasional_observer_event_theorem.md`.

## Occasional observers on an actual future append square

D64 puts the D63 observer channel on the first causally honest **serial
record-feedback** geometry cell. A durable record produced by `o` cannot be
used by a spacelike event merely because one linear extension generates `o`
first. Append a full-past observer `o` and an anchored spacelike event `x` in
either order, then let a descendant `g` of `o` choose whether `x<g`. Both
`o/x` orders reach the same endpoint; the link/no-link children differ by one
intrinsic causal relation. Allowing `x` to read `o` gives a conditional square
defect `0.4` and is rejected. This does not exclude a single same-update joint
birth/read instrument supported on a completed parent region; C52 already
licenses that separate mechanism.

On this cell, support-diagonal geometry remains exactly insensitive to the
observer hazard. Two nontrivial conditional responses nevertheless exist. A
positive `S6`-covariant coherent effect comparing the sectors `j in T` and
`j not in T` loses its interference by exactly `1-p`. A published-record
kernel may instead use that same relational membership in the causal future.
Both possess pure retained-record dilations and close the append square under
all 720 top permutations. For the registered witness, increasing `p` from
zero to one shifts `Pr(x<g)` by `-0.377123617` in the coherent law and by
`+0.2` in the record law. Thus observation is neither automatically attractive
nor repulsive geometrically: the response law selects the sign. The derived
content is future-directed serial-record use and passive nonresponse; the two
response kernels are C64 conditional extensions, not adopted dynamics. See
`occasional_observer_future_append_square_theorem.md`.

## Two-observer induction trilemma

D65 tests whether the D64 serial response can be promoted to a repeated
projective induction. Two spacelike observers read the overlapping membership
questions `j in T` and `k in T` of one four-support `T`; a common descendant
uses both records to decide an intrinsic later relation. The joint fibers have
sizes `1,4,4,6`, so centered membership has conditional-expectation eigenvalue
`-1/5`. A one-record additive response with coefficient `beta_1` therefore
extends martingalely to two records only after the exact renormalization
`beta_2=(5/4)beta_1`. Reusing the same coefficient fails by `1/30`.

The sharper theorem is a trilemma. If both one-record marginals must be
recovered for every input state by one state-independent classical response,
the mixed record patterns force the response to be scalar. A nontrivial
response survives relative to a chosen `Omega`; for uniform support its
positive two-record lifts form a nontrivial interval, so even overlap does not
select the law. But this `Omega`-relative induction is a martingale: all
sixteen observer-hazard pairs leave the unread geometry probability exactly
fixed while retaining `0.107553884` bits of record/geometry correlation.
Consequently conditional information can guide the realized branch, but it
cannot change the ensemble growth law. Unconditional geometry drive requires
active publication backreaction, coherent joint dynamics, or another explicit
nonmartingale input. See
`two_observer_geometry_induction_trilemma_theorem.md`.

## Predictable drift and durable-context rank

D66 asks for the smallest active term after the D65 martingale decomposition
`Q=M_Omega+A`. In the homogeneous affine two-record cell, positivity permits
exactly `-1/24<=delta<=7/48`. With two distinct optional records the choice
`A=delta R` changes the unread relation law to
`Pr(y<g)=1/2+delta(p0+p1)`, so genuine ensemble geometry drift is compatible
with the established finite causal and quantum contracts.

The decisive control is duplicate publication. A kick per observer event
counts two copies of the same fact twice, producing the exact excess
`delta p0 p1`. It is therefore not a well-defined append-only fact law. C66
conditionally replaces event count by `log2` of the number of nonempty atoms
in the durable commutative record algebra accessible to the common descendant.
This valuation is `0,1,1,2` for no record, one record, a duplicate
join, and two distinct records; it is order independent, spectator local,
`S6` covariant, and compatible with a pure retained-record dilation on the
finite cell. The coupling itself and `delta`—including its sign—remain new
dynamics, not consequences of CST, conservation, or observation. See
`two_observer_geometry_drift_theorem.md`.

D67 supplies the first non-Boolean correction. Three distinct membership
records on the same four-of-six carrier have seven joint atoms, because `000`
is impossible. Thus log algebra dimension is `log2(7)`, while the minimum
number of binary generators is `3`; their exact separation is
`3-log2(7)=0.192645077942...`. Both agree on every lower context, are
duplicate-idempotent endpoint coboundaries, close all six observer orders and
all 30,240 `S6` transports. In fact every symmetric triple value in `[2,3]`
is monotone, subadditive, lower-face compatible, and composable. Composition
therefore preserves the mechanism but does not select its constitutive
valuation. The literal C66 formula is retained under the narrower name
**accessible Hartley capacity**; its identification with integer new-generator
count is withdrawn beyond Boolean cells. See
`three_observer_record_valuation_nonselection_theorem.md`.

## Disjoint products do not force additive response

D68 separates algebra extensivity from causal locality. Sharp three- and
five-outcome record instruments are complete, commuting and spectator fixing
on both a full fifteen-atom Cartesian carrier and a correlated five-atom
carrier retaining every local outcome. Bell/refoliation locality therefore
does not itself prove carrier factorization.

Even on the full product, the common-future response

```text
q_xy=1/2+(x+y)/12+gamma x y
```

passes every zero- and one-region restriction, both causal orders, region
swap, positivity and pure completion for exactly
`-2/3<=gamma<=1/3`. Its mixed second difference is `gamma`, so strict
additivity is the special point `gamma=0`, not a consequence of locality.

C68 proves a conditional uniqueness theorem. If a state-independent capacity
depends only on `C^n`, is normalized and monotone, and is additive on full
tensor products, it must be `log2(n)`. Minimum binary-generator count fails
because `R(3)+R(5)=5` while `R(15)=4`. This selects Hartley capacity only after
full-product extensivity is adopted; additive geometry still requires the
separate no-synergy axiom. See
`disjoint_record_capacity_additivity_and_synergy_theorem.md`.

## Intrinsic typed-event normal form

D69 confirms that decorations can carry different geometry-building meanings,
but as composable operational features rather than hand-labelled species.
Transport, cycle closure, publication, seam join and common-future join have
five linearly independent signatures built from causal append status,
`beta_1` jump, public write, seam quotient and read arity. Closure-copy is the
sum of the closure and publication signatures.

For `F3^2`, hidden cycle creation, public access to a copied holonomy and seam
allocation each have scalar size `log2(9)`, although publication adds no new
physical state-space atoms. Scalar capacity therefore loses their different
meanings. Conditional Hartley--Möbius inversion does retain interaction type:
it gives zero for a full product, `-log2(3)` for the correlated three-by-five
support, `-(3-log2(7))` for the fixed-cardinality triple, and `+log2(9)` for
the Mayer--Vietoris seam.

The algebra derives this vector ledger but not the covector mapping it to
geometry. Cycle-only, publication-only, seam-only, balanced and opposite-sign
couplings all remain positive, while the existing C51 and C35 processes give
explicit nonzero-feature/zero-immediate-response controls. C69 conditionally
sets geometry interaction to `delta` times the signed Hartley/seam increment;
that fixes relative signs and ratios only after the constitutive rule is
adopted. See `intrinsic_typed_event_capacity_potential_theorem.md`.

## Stratified typed growth

D70 tests that candidate potential as an actual finite growth kernel. On a
V-shaped bounded active front, covariance permits a locally normalized family

```text
P(T_left)=P(T_right)=1/(2+rho),  P(C)=rho/(2+rho),
```

for every positive closure-to-transport ratio `rho`; the D69 ledger does not
select it. More importantly, publication outcomes and Mayer--Vietoris seam
values cannot be flattened into the same competition. They are conditional
nine-state fibers of already selected closure and gluing cylinders. Flat
counting overweights either cylinder by nine and, at the Hartley witness
`rho=9^(1/12)`, spuriously changes the closure probability from `0.375183` to
`0.843853`.

Disjoint local kernels tensor and commute, but one global softmax over all
available moves fails a refoliation square whenever the two local partition
functions differ. A separate symmetric scheduler repairs the finite square,
but is not selected. C70 is therefore a consistent stratified finite process
after supplying proposal domain, response map, publication trigger and
scheduler; it is not an all-causet growth law. See
`stratified_typed_growth_normalization_theorem.md`.

## Overlap/locality audit: pause the scalar-capacity extension

D71 distinguishes ambient cycle increment from the precursor-local cost:
`Delta beta_global=ell(I)+c(I)-c_C(I)`. The second term can depend on a
spacelike top outside the newborn's precursor. Raw overlap squares select
`f(k)=f(0)rho^k` within the ambient-rank-only ansatz, but precursor-deletion
Bell locality then forces `rho=1` (indeed it forces any positive rank-only
response to be constant). The local alternative is exactly the old C53
`ell(I)`, not a new geometry selector; D52's chain/antichain insufficiency and
D48's normalization obstruction remain in force.

The literal nonempty current-maxima-only proposal rule is also an additional
support restriction: it removes shared-parent incomparable births, and from
a singleton seed gives only chains. Changing a continuous-time clock leaves
the embedded jump probabilities unchanged. Accordingly C70 stays a fixed-cell
example. No overlapping-front extension or replacement law is adopted, and
the scalar-capacity/clock scan is paused. See
`overlap_capacity_locality_and_clock_obstruction.md`.

## Geometry-effect assembly audit

`geometry_effect_assembly_audit.md` now separates formal normalized existence,
causal/current-parent assembly, and law selection. D53's all-depth example
uses a formally central controller and checks sector-conditioned spectator
odds; it does not establish access to that control at every newborn. C56 is
a complete remembered-base two-slot instrument, whereas C64 locates serial
feedback in a prescribed observer/descendant experiment. Their different
carriers and proposal-context updates are not already one process family.
The next bounded task is one actual C64 successor interface, with explicit
read support, retained context and complete declared outcomes. Restricted
support and regional instruments remain allowed; no new law is adopted.
