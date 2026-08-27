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
    construct a genuine two-cap completion and ask whether its raw
    append-and-fold comparison canonically induces a joint cap effect.  Compare
    the induced marginals with the exact compatibility family above.  A
    successful induction would derive observer ordering/resolution; failure
    would locate that freedom cleanly in boundary-observer structure rather
    than bulk growth.
```

That is the shortest honest route from the present CST construction toward a
toy theory deserving the name quantum gravity.
