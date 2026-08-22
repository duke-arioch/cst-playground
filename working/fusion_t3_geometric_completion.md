# Geometric completion of the finite-web PBC converse

## Result

The finite Fibonacci web has an exact, sharply localized geometric deficit.
Sampled edge-disjoint product Bell causality, canonical parallel covariance,
and full-density kernel consistency do not imply support completeness.  Over
both embeddings of `Q(phi)` into `F_101` and `F_181`, the ranks are

```text
physical PBC + canonical parallel covariance       3014
+ full-density 1->3 kernel equations               3721
+ all support-allowed rectangles                   4069
remaining independent rectangles                    348.
```

Every member of one exact 348-row basis compares two `after_R`
configurations with different ancestral edge labels.  None compares two
branches with the same original chain labeling.  This identifies the missing
operation: future growth must bury and forget branch-specific labels, rather
than merely append an edge-disjoint spectator that preserves them.

## Relative-coning lemma

Let `K` be a triangulated 2-sphere and let `tau` be the triangular read face
of a protected event.  Then `K \ int(tau)` is a triangulated 2-disk.  Choose a
triangle shelling of this disk and a new apex `v`.  For every disk triangle
`sigma` in shelling order, append the tetrahedron `v * sigma`.

Each tetrahedron is glued along:

1. its old face `sigma`; and
2. one additional cone face for each edge shared with the already shelled
   subdisk.

A triangle shelling meets the old subdisk in zero edges for the first
triangle and one or two edges thereafter.  Hence every tetrahedron is a legal
one-, two-, or three-face growth event.  After the shell is complete, all of
the old sphere outside `tau` is internal and the new boundary is

```text
tau union (v * boundary(tau)),
```

the standard four-face tetrahedral sphere.  Its geometry depends only on the
protected face, not on the erased background.

The construction is relative: it leaves the labels on `boundary(tau)` fixed
and sums/buries the labels outside the protected patch.

## Literal covariance square

Let `e` be the protected tetrahedron birth on `tau`, with a new event vertex
different from the cone apex.  The event tetrahedron and every relative-shell
tetrahedron have disjoint created edges and share only fixed boundary labels.
Attaching `e` first and then the relative cone, or the relative cone first and
then `e`, produces the identical marked final complex.  At resolved component
level their scalar state-sum factors therefore multiply in either order.

`fusion_t3_geometric_completion.py` constructs these squares for all five
geometries in the finite web:

| context | complement triangles | shell move arities |
|---|---:|---|
| base/E | 7 | 1,2,2,2,3,3,3 |
| base/F | 7 | 1,2,2,3,2,3,3 |
| base/R | 7 | 1,2,2,2,3,3,3 |
| after_R/E | 9 | 1,2,2,2,2,3,3,3,3 |
| after_R/F | 9 | 1,2,2,2,2,3,3,3,3 |

Every event-first/shell-first square closes literally and has the same six
final boundary faces.

## The required locality principle

Strict edge-disjoint PBC does not apply to the last tetrahedra of a relative
shell: they meet the protected patch along its fixed boundary edges.  The
geometric completion therefore requires the following explicit extension.

> **Closure-preserving relative-shell invariance.**  A shell may be erased
> from an event comparison when it changes no datum in the event's minimal
> read closure, even if the shell and event both condition on the closure's
> fixed boundary labels.  Transport through the shell may contribute a
> background factor, but that factor is independent of the resolved event
> outcome.

This is conditional independence given a common Markov boundary, not
unconditional disjointness.  For Barrett--Westbury components it is realized
by the literal covariance squares above: the shell reads the common boundary
labels, creates disjoint data, and its factor is independent of the protected
event's created labels.

## Completion theorem

Assume closure covariance and closure-preserving relative-shell invariance on
triangulated sphere interfaces.  Relative coning transports every supported
event component to the standard tetrahedral sphere determined by its minimal
read closure.  The shell factor depends on the parent background but not on
the resolved closure outcome.  Alternating products of four such transports
cancel the two background factors, giving every support-allowed incidence
rectangle.  Thus PBC is support-complete.

Combining this geometric statement with
`fusion_t3_exact_converse.md` gives:

> **Exact finite-web categorical normal form.**  On the Fibonacci sphere web,
> closure covariance, closure-preserving relative-shell invariance, and
> nonzero-rate full-density elementary kernel consistency imply the exact
> multiplicative categorical read-local normal form.

The proof contains no rational-rank or infinitesimal residue: the integral
cycle quotient, nonlinear holonomy, and geometric support completion are all
decided.

## Honest fork

There are now two defensible theories:

1. **Strict theory:** Bell comparisons require edge-disjoint read sets.  The
   current web has 348 unresolved rectangle directions after consistency, and
   the stronger normal-form theorem does not follow.
2. **Markov-boundary theory:** spectators may share fixed closure data but may
   neither change nor create data read by the protected event.  Relative
   coning supplies support completeness and the exact normal-form theorem
   follows.

The second principle is natural for a boundary/state-sum theory, but it is a
real locality axiom and should be named and defended rather than folded
silently into “Bell causality.”

## Reproduction

```text
python working/fusion_t3_geometric_completion.py
python working/fusion_t3_exact_converse.py
```
