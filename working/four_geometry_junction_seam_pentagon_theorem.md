# Four geometry-junction seam-pentagon theorem

Let four C34 incidence/provenance cells over `F3` share a source and cap but no
edge.  Each cell independently has the peer or linked filling.  Impose the
declared internal Gauss constraint and counting metric, and retain the
C35/C36 relative boundary-flow allocations.

## Theorem

In every one of the sixteen peer/linked geometry branches:

1. the glued graph maps onto a nine-dimensional boundary image with
   `3^9=19683` labels;
2. its cycle dimension is the sum of the four local cycle dimensions plus
   three;
3. every merged boundary has exactly `3^3=27` compatible local source/cap
   allocations;
4. each of the five binary parenthesizations independently supplies a basis
   of that three-dimensional seam quotient;
5. every edge of the Stasheff pentagon is an affine `GL(3,3)` permutation of
   the 27 seam states;
6. the long and short routes around the pentagon are identical on the full
   retained archive.

For the full `F3^2` decoration the seam has dimension six, 729 states, and 728
nontrivial Fourier modes, all of which are retained.

## Proof certificate

For a binary tree, assign to each internal node the total source flow in its
left subtree.  The three node values form a coordinate chart on the affine
allocation torsor `a_U+a_V+a_W+a_X=Q`.  Each chart is bijective.  Directly
decoding one chart and encoding another produces the five affine pentagon
edge maps, all with nonzero determinant over `F3`.

Independently, decode each coordinate basis vector at `Q=0` and realize its
leaf-allocation change as a difference of directed source-to-cap paths in the
four cells.  Each resulting seam basis has rank three and, together with the
embedded local cycle spaces, reaches the full global cycle rank in all sixteen
geometry branches.  Thus the chart construction acts on actual incidence
flows, not merely on abstract labels.

Exhaustive evaluation on all 27 seam coordinates and all three `Q` values
shows that

```text
P0 -> P1 -> P2 -> P3 = P0 -> P4 -> P3.
```

All five-chart cocycles also vanish.  The associated permutation unitaries
preserve the uniform seam state and transport the complete Fourier basis.

This is a canonical phase-free solution in the incidence seam sector.  It
does not prove that the separate quantum comparison layer has no admissible
3-cocycle phase, nor does it select such a phase.

## Scope

This is an exact finite theorem for the common-source/cap four-cell carrier,
conditional on the C34--C36 Gauss/counting/type/kernel bridge.  It does not
yet prove arbitrary-cover coherence, an all-causet geometry functor, recovery
of the full multi-decision CSG law, or selection of the cosmological state,
kernel, or cap phase.

Machine certificate: `support_four_geometry_junction_seam_pentagon_gate.py`
and its JSON/result artifacts.
