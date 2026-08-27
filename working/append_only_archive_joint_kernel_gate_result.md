# Joint Wilson archive kernel and bounded-summary gate

## Verdict: **matured joint kernel passes; strict local genesis has a no-go**

Replacing the two overlapping binary responses by one three-archive kernel
works exactly once the eligible archive family is durably present.  The kernel
keeps the total CSG weight of all three archives, assigns a Wilson-dependent
fraction to the core-equivalent geometry class, and distributes the complement
among the two nontrivial archives in their baseline CSG proportions.

Across `1728` family/Wilson/diamond instances and
`27540` Bell multiplier comparisons:

| matured-family diagnostic | result |
|---|---:|
| normalization residual | 6.661e-16 |
| archive-total drift | 0.000e+00 |
| failed DGC diamonds | 0 |
| maximum probability cocycle residual | 1.735e-18 |
| maximum amplitude cocycle residual | 1.388e-17 |
| failed Bell comparisons | 0 |
| maximum Bell residual | 0.000e+00 |
| geometry-memory amplitude rank | 2 |

This removes the order dependence of sequential pairwise archive updates.  It
is a legitimate local improvement over the old core/full binary block.

## Dynamic-family control

Recomputing the joint family from the current parent still normalizes, but it
fails `1584` DGC instances and
`26928` Bell comparisons.  The largest probability
and Bell residuals are `3.618405e-02` and
`7.109486e+01`.  The worst DGC pair is
`(0, 1, 4, 5) | (0, 1, 2, 3, 4)`; the worst Bell comparison is
`(0, 1, 4, 5) | (0, 1, 2, 4, 5)` with spectator
`(0, 1, 4, 5)`.

This failure is independent of the chosen nonzero response probability.  For
a two-class joint kernel, every cross-class Bell ratio contains the baseline
class odds \(W_1/W_0\).  Those odds change on
`68` family/parent controls, with
maximum log drift `3.201267e+00`.
The factor \(p/(1-p)\) cancels from the before/after comparison, so tuning
\(p\) cannot repair it.

## Exact strict-genesis obstruction

Let \(A_0\subset A_1\subset A_2\) be the three readable archives.  If
Wilson-dependent raw deformations \(\delta_i\) are local to those readable
moves, unreadable weights remain fixed, and every parent keeps its CSG total,
then the three genesis stages impose

\[
\begin{pmatrix}
1&0&0\\
1&1&0\\
1&1&1
\end{pmatrix}
\begin{pmatrix}\delta_0\\\delta_1\\\delta_2\end{pmatrix}=0.
\]

The matrix has determinant
`1`, rank
`3`, and nullity
`0`.  Therefore
\(\delta_0=\delta_1=\delta_2=0\).  No positive joint redistribution supported
only on the successively appearing readable archives can turn on from genesis
while satisfying those strict assumptions.

This is conditional, not a universal no-go.  If an archive-completing append
writes a physical register on the matched interface, the before/after states
are different decorated interfaces and the Bell comparison used above is not
licensed.  But then the theory must provide a local archive-write map and prove
its DGC coherence; merely calling the append a register write is not enough.

## Bounded-summary obstruction

The two class totals \((W_0,W_1)\) are sufficient to evaluate the matured
three-archive class probabilities, but they are not an exact CRDT union state.
Merging the same unit-weight archive with itself and merging two distinct
unit-weight archives give identical summary inputs, yet the union totals are
one and two.  Exact union therefore requires archive identity/overlap metadata,
a restricted disjoint-atom decomposition, or a lossy approximation.  A fixed
number of ordinary additive totals cannot by itself remove the unbounded-set
cost.

## Covariance boundary

Cycle support alone fails to preserve the retained three-archive family under
`2` automorphisms on
`1` peer parents.  Treating
the family as durable decorated state restores covariance.  This is again a
conditional local pass, not derivation of the family from bare CST.

## Premortem ledger

| Check | Status | Result |
|---|---|---|
| Analytical test first | CLEAN | The triangular genesis matrix and summary collision expose the two exact obstructions. |
| Observable well-defined | CLEAN | All DGC paths end at the same sewn causet and compare the same archive policy. |
| Smuggled assumption | FLAG CONTAINED | Matched-interface strictness is stated explicitly; register-changing genesis is left open. |
| Physical vs artifact | CLEAN | Fixed and recomputed policies are tested separately under all peer orders. |
| Effect size | CLEAN | Accepted residuals are roundoff; rejected residuals are finite. |
| Simplest alternative | CLEAN | Changing class odds explains the dynamic failure without a phase ansatz. |
| Falsifiability | CLEAN | A nonzero genesis nullspace or stable class odds would have reversed the conclusion. |

## Consequence

The overlap problem has been solved locally: use one joint response, not two
binary updates.  The genesis problem has not.  Under strict spectator locality,
it has an exact triangular no-go; under register-aware locality, it becomes a
construction obligation for an explicit archive-write channel.

The next useful gate is therefore sharply forked:

1. construct a bounded, locally supported archive-write register whose peer
   updates form an idempotent commutative join and test its DGC squares; or
2. accept the strict locality result and conclude that Wilson-conditioned
   backreaction cannot switch on after cycle formation within this ansatz.

Nested caps should still wait: the state-update law they would reuse is the
remaining missing piece.
