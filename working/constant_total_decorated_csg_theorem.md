# Constant-total decorated CSG extension theorem

## Status

This is a **conditional finite-history theorem**, not a derivation of a unique
growth law.  It isolates the precise conditions under which a conserved
decoration may bias causal-set growth without spoiling normalization, label
invariance, register-aware Bell causality, discrete general covariance (DGC),
or strong positivity.

The theorem captures the successful seven/eight-event Wilson construction,
but it deliberately does not assume that the construction extends to every
causal set.  Extending it requires checking the stated naturality and cocycle
conditions on every relevant spectator comparison and growth diamond.

## Premortem boundary

Two assumptions must remain visible.

1. The response function, such as the present \(p(0)=3/4\) and
   \(p(h\ne0)=1/4\), is a coupling choice.  Symmetry permits the two orbit
   values but does not select them.
2. The responsive block must be selected intrinsically and transported
   coherently on arbitrary parents.  The current core/full block has passed
   automorphism and one peer-cylinder tests, not an arbitrary-causet theorem.

Therefore the result below is a theorem about a class of decorated extensions,
not yet a proof that CST uniquely produces the member realized in nature.

## 1. Setup

Let \(X=(C,h)\) be a finite causal set \(C\) together with a durable decorated
register \(h\).  Let \(E(X)\) be its legal maximal-element births.  Begin with
a positive CSG law

\[
 P_X(e)=\frac{w_X(e)}{Z_{|C|}},\qquad
 \sum_{e\in E(X)}w_X(e)=Z_{|C|},
\]

where, for ordinary CSG,

\[
 w_X(e)=\lambda(\varpi_e,m_e)
 =\sum_{k=m_e}^{\varpi_e}
 \binom{\varpi_e-m_e}{k-m_e}t_k,
 \qquad t_k\ge0.
\]

The decoration may be transported by a birth,
\(h\mapsto T_eh\).  A nondemolition read is the special case \(T_eh=h\).

At each \(X\), choose disjoint responsive blocks
\(\mathcal B_\alpha(X)\subseteq E(X)\).  Define their undeformed totals

\[
 W_\alpha(X)=\sum_{e\in\mathcal B_\alpha(X)}w_X(e).
\]

For each block choose a positive response kernel

\[
 r_{\alpha,X}(e\mid R_\alpha X)\ge0,
 \qquad
 \sum_{e\in\mathcal B_\alpha(X)}r_{\alpha,X}(e\mid R_\alpha X)=1,
\]

depending only on an allowed causal read \(R_\alpha X\).  Replace the raw
weights by

\[
 \widetilde w_X(e)=
 \begin{cases}
 W_\alpha(X)r_{\alpha,X}(e\mid R_\alpha X),
     &e\in\mathcal B_\alpha(X),\\
 w_X(e),&e\text{ is unresponsive}.
 \end{cases}
\]

Write the deformation multiplier as

\[
 F_X(e)=\frac{\widetilde w_X(e)}{w_X(e)}.
\]

Zero baseline weights may be handled by deleting forbidden moves or by taking
the continuous boundary of the positive-coupling cone.  The statements below
use positive weights so that all ratios are defined.

## 2. The theorem

### Theorem (finite-history constant-total extension)

The deformation above has the following properties.

**A. Normalization.**  Constant-total redistribution is sufficient and, if
all weights outside a block are held fixed, necessary for preserving the
parent normalization for every register value:

\[
 \sum_e\widetilde w_X(e)=\sum_e w_X(e)=Z_{|C|}.
\]

**B. Positivity and dilation.**  The normalized kernel
\(\widetilde P_X(e)=\widetilde w_X(e)/Z_{|C|}\) has the isometric dilation

\[
 V_X|h\rangle
 =\sum_e\sqrt{\widetilde P_X(e\mid h)}
 |h,e,T_eh\rangle.
\]

The first register is the retained pre-write record.  It may be omitted only
when each coherent transport \(T_e\) is itself an isometry.  Consequently every
finite history family equipped with its retained append record has a
positive-semidefinite Gram matrix.  Coherent archive quotients
remain strongly positive when their sewing maps are isometries satisfying the
same path-coherence equations below.  This statement guarantees a consistent
quantum carrier; it does not by itself create interference between distinct
geometries.

**C. Label invariance.**  The deformed law is covariant under a causal-set
isomorphism \(g:X\to gX\) if the block selection, register read, register
transport, block total, and response obey

\[
 g\mathcal B_\alpha(X)=\mathcal B_{g\alpha}(gX),\qquad
 r_{g\alpha,gX}(ge\mid gR_\alpha X)
 =r_{\alpha,X}(e\mid R_\alpha X).
\]

In particular, a hand-selected natural label is forbidden even when the
resulting numbers normalize.

**D. Register-aware Bell causality.**  Consider a Bell comparison of two
moves \(e,f\) before and after adjoining a disjoint spectator \(s\), with the
decorated interface registers matched.  If baseline CSG obeys Bell causality,
then the deformation obeys it **if and only if**

\[
 \frac{F_{sX}(se)}{F_{sX}(sf)}
 =\frac{F_X(e)}{F_X(f)}.
 \tag{BC}
\]

Thus causal readability is necessary but not alone sufficient: the selected
block and its relative response must also be natural under the spectator
embedding.

**E. Discrete general covariance.**  Let \(e,f\) be independent births forming
a commuting diamond, with transported moves \(f_e,e_f\).  If baseline CSG
sews on that diamond, then the deformed probabilities sew **if and only if**

\[
 F_X(e)F_{X+e}(f_e)
 =F_X(f)F_{X+f}(e_f).
 \tag{DGC}
\]

Here each multiplier is evaluated on its transported register.  This is a
multiplicative one-cocycle condition.  Coherent square-root amplitudes obey the
same equation with any additional phase included; probability sewing alone
does not certify amplitude sewing.

On a growth complex generated by commuting diamonds, equation (DGC) makes the
deformation path-independent on every contractible loop.  Noncontractible
loops, higher overlap relations, or nontrivial archive interchangers require
their own holonomy/coherence checks.

### Proof

For A, sum inside each responsive block:

\[
 \sum_{e\in\mathcal B_\alpha}\widetilde w_X(e)
 =W_\alpha\sum_e r_{\alpha,X}(e)=W_\alpha.
\]

All other weights are unchanged.  Conversely, if all weights outside one
block are fixed, equality of the parent sums forces equality of that block's
total.

For B, orthogonality of the retained pre-write/outcome records gives

\[
 V_X^\dagger V_X
 =\sum_e\widetilde P_X(e\mid h)|h\rangle\!\langle h|=I.
\]

Every finite decoherence matrix built as inner products of the resulting
history vectors is therefore a Gram matrix and is positive semidefinite.

C follows by substituting the equivariance equations in \(\widetilde w\).

For D, divide the deformed Bell ratio by the baseline Bell ratio.  The
remaining factor is precisely the ratio of multipliers in (BC), proving both
directions.

For E, divide the two deformed diamond products by the equal baseline diamond
products.  The remaining equality is exactly (DGC), again proving both
directions.  Multiplication around a tiled contractible loop cancels each
internal edge, giving path independence.  Nothing in that cancellation
controls untiled global loops, which is why the final qualification is needed.

## 3. Binary Wilson corollary

Suppose a nondemolition Wilson register \(h\) is causally readable by a binary
block \(\{A,B\}\), and set

\[
 \widetilde w(A)=W p(h),\qquad
 \widetilde w(B)=W[1-p(h)].
\]

For a peer square in which:

1. both births remain independent;
2. the Wilson register is unchanged;
3. the transported block is intrinsic;
4. its total is stable on the two intermediate parents; and
5. the baseline CSG signatures and rank denominators transport normally,

the two path products contain the same factor
\(W_XW_{\rm intermediate}p(h)[1-p(h)]\).  Hence the square satisfies (DGC)
for every positive function \(0<p(h)<1\).  This explains why the eight-event
peer cylinder could not select \(p_0,p_1\): consistency cancels them rather
than determining them.

The corollary does **not** cover a nested cap automatically.  A nested birth is
not the peer exchange of \(A\) and \(B\), and may change the read, the block,
or the block total.

## 4. What each condition prevents

| Missing condition | Failure produced |
|---|---|
| constant block total | parent normalization changes with the decoration |
| intrinsic/equivariant selector | natural labels become physical |
| allowed causal read | unread spectators signal into local ratios |
| spectator naturality (BC) | register-aware Bell causality fails |
| diamond cocycle (DGC) | path probability depends on birth order |
| coherent phase cocycle | probabilities sew but amplitudes acquire holonomy |
| higher coherence | local diamonds pass while a global loop can still fail |
| derived response law | absent: the model remains a family, not a prediction |

## 5. Placement of the existing results

- The uniform-ideal all-birth model preserved a one-step sum but failed a peer
  cylinder by \(18/20=0.9\).  Its state-dependent denominators did not define a
  DGC baseline.
- Genuine CSG \(\lambda\) weights satisfy their exhaustive parent-sum identity.
- The seven-event core/full response is positive, normalized, automorphism
  invariant, and genuinely timelike: the complete Wilson cycle is in the
  cap's causal past.
- The eight-event peer square satisfies the constant-total and cocycle
  conditions for four positive CSG coupling families, with residuals at
  floating-point roundoff.
- The full local census exhausts all 153 commuting diamonds at the six-event
  parent and all 33 diamonds touching the responsive block.  The durable
  activation-archive policy has zero failures across 18,972 Bell multiplier
  comparisons and every responsive DGC square.  The archive-free
  core/current-parent policy fails all 18,972 Bell comparisons and all 1,116
  nontrivial responsive-square instances despite normalizing at every parent.
- The activation archive is therefore part of the decorated Markov state.
  It is not recoverable from the bare causet in every intermediate parent, and
  cycle support alone is insufficient in one of the 17 cases.  Calling it
  disposable bookkeeping would make the successful law noncovariant.
- The archive-genesis gate rejects the simplest way of creating that state.
  Across the 32 linear extensions of the six-event parent, first cycle
  readability yields three different archives with multiplicities 4, 10, and
  18.  Fourteen of 57 adjacent refoliation swaps change the archive.  All 17
  peer parents remain ambiguous, with 836 archive-changing adjacent swaps.
- First-read archives do descend correctly when a spectator is deleted, but
  that is only history functoriality: it consistently records an arbitrary
  serialization.  It does not make the serialization physical.
- Switching on a fixed binary archive response when an eligible ideal first
  appears fails 72/72 genesis Bell controls, with multiplier residual as large
  as 2.27 despite exact parent normalization.  A local full-context seal also
  cannot feed a later core-only branch because downward closure forces the
  full archive into every seal-reading precursor.
- The order-independent object that survives is the family of all eligible
  archive ideals.  Its old slice descends through every peer append.  At the
  root it contains three archives, two of which give nontrivial geometry
  branches.  Their pairwise constant-total updates overlap at the core and are
  order-dependent in all 36 family/Wilson controls, reaching normalized
  residual 0.0335.  They require one joint response kernel.
- One joint three-archive kernel now supplies that local repair.  It preserves
  the combined CSG archive total, assigns a Wilson-dependent weight to the
  core-equivalent geometry class, and divides the complement among nontrivial
  archives in baseline proportions.  Once the family is durable it has zero
  failures across 1,728 DGC instances and 27,540 Bell comparisons, with
  geometry-memory amplitude rank two.
- Recomputing the family from each current parent fails 1,584 DGC instances
  and 26,928 Bell comparisons.  For any nonzero binary class response, the
  Bell comparison is independent of the chosen \(p\): the factor
  \(p/(1-p)\) cancels, while the baseline class odds change on every one of the
  68 family/parent controls.
- Strict local genesis has an exact finite no-go.  For nested readable families
  \(\{A_0\}\subset\{A_0,A_1\}\subset\{A_0,A_1,A_2\}\), local raw
  deformations supported only on readable moves obey a unit lower-triangular
  normalization system of rank three and nullity zero.  If unreadable moves
  remain fixed, all three deformations vanish.
- This no-go is conditional on treating archive-completing appends as Bell
  spectators on a matched decorated interface.  If such an append writes a
  physical interface register, the comparison is not licensed—but an explicit
  local archive-write map and its DGC coherence must then be supplied.
- Two additive class totals evaluate the matured kernel but are not an exact
  bounded CRDT state: duplicate and disjoint singleton unions have identical
  summary inputs and different totals.  Exact union requires identity/overlap
  metadata, a restricted disjoint-atom representation, or approximation.
- This complete local pass is still not proof that compatible archives and
  cocycles exist on arbitrary causets.

## 6. Decisive next tests

The theorem changes the research programme from searching for more attractive
response functions to testing a finite list of structural obligations.

1. **Resolve the genesis locality fork.**  Either construct a bounded-local
   archive-write operation whose register is genuinely on the matched
   interface, or accept the triangular result and reject late-onset scalar
   Markov backreaction in this ansatz.
2. **Redesign the geometry alternatives if a local write is used.**  A seal
   above the full archive cannot feed the old core-only branch.  Both competing
   future motifs must share the archive-write event in their causal past,
   probably requiring multi-event rather than one-birth alternatives.
3. **Test non-Markov quantum normalization.**  If per-parent trace preservation
   is the constraining assumption to relax, formulate a cylinder-level strongly
   positive process rather than inserting another scalar transition kernel.
4. **Nested timelike test.**  Only after one of those genesis routes passes,
   determine whether a later cap reuses the resulting state coherently.
5. **Multiple-cycle overlap.**  Test intersecting Wilson supports.  Disjoint
   constant-total blocks are easy; overlapping blocks require a joint
   stochastic response or an explicit compatibility law.
6. **Coupling selection.**  Seek a renormalization, continuum, or fixed-point
   condition that constrains \(p(h)\).  Until then, \(p\) is a phenomenological
   coupling.
7. **Global quantum measure.**  Verify archive sewing and strong positivity on
   the generated history complex.  The local isometric dilation is necessary
   infrastructure, not yet a nonclassical continuum dynamics.

## 7. Premortem ledger

| Check | Status | Note |
|---|---|---|
| 1. Analytical test first | CLEAN | Normalization, Bell locality, and DGC reduce to exact algebraic identities. |
| 2. Observable well-defined | CLEAN | The tests compare matched decorated interfaces and identical final causets. |
| 3. Smuggled assumptions | FLAG CONTAINED | Intrinsic block selection and \(p(h)\) are explicit hypotheses, not derived facts. |
| 4. Physical vs artifact | CLEAN | Equivariance and archive sewing remove natural-order dependence. |
| 5. Effect size | CLEAN | The theorem is exact; numerical residuals only diagnose implementations. |
| 6. Simplest alternative | CLEAN | Ordinary CSG normalization explains the retired uniform-model defect. |
| 7. Falsifiability | CLEAN | Any failed block sum, BC ratio, diamond cocycle, or positivity eigenvalue rejects the extension. |

## Bottom line

Decorated growth can escape the order-only S&S setting without abandoning the
successful CSG scaffold.  The mathematically controlled operation is not an
arbitrary memory-dependent reweighting.  It is a constant-total,
automorphism-equivariant, causally readable block redistribution whose
multipliers form a spectator-natural cocycle on the growth complex.

That is a real class of consistent finite dynamics.  Our Wilson construction
is presently one certified local member of that class.  The open problem is
whether the member extends globally and whether any deeper principle selects
its response law.
