# Three geometry-junction seam-associator theorem

Let three C34 incidence/provenance cells over `F3` share a source and cap but
no edge.  Each cell independently has the peer or linked filling.  Impose the
declared internal Gauss constraint and counting metric, and retain the C35
relative boundary-flow allocations.

## Theorem

In every one of the eight peer/linked geometry branches:

1. the glued incidence graph maps onto the same seven-dimensional boundary
   image of `3^7=2187` labels;
2. its cycle dimension is the sum of the three local cycle dimensions plus
   two;
3. every merged boundary label has exactly `3^2=9` compatible triples of
   local source/cap allocations;
4. the seam paths adapted to `((UV)W)` and `(U(VW))` are two bases of that
   same two-dimensional allocation torsor;
5. their basis change is an element of `GL(2,3)`, and the induced affine map
   is a nine-state permutation unitary;
6. all three root charts obey a strict cocycle, so the full retained archive
   is independent of the chosen parenthesization.

For the full `F3^2` decoration the seam tensors to four trits and 81 states.
All 80 nontrivial Fourier modes are transported by the associator.

## Proof certificate

Write `P_U,P_V,P_W` for a directed source-to-cap path in each cell.  The left
seam basis is

```text
(P_V-P_U, P_W-P_U),
```

and the right basis is

```text
(P_W-P_V, P_U-P_V).
```

The right basis columns in the left basis are

```text
M=[[2,2],[1,0]],  det(M)=1 mod 3.
```

Adding either basis to the embedded local cycle spaces reaches the full
global cycle rank in all eight branches.  If `Q` is the merged source flow,
the allocation charts are related by `(x,y)->(y,Q-x-y)`, whose linear part
also has determinant one.  Direct enumeration of all 2,187 boundaries and
19,683 compatible allocations gives zero chart-roundtrip, associator,
permutation, and three-chart cocycle failures.

The nonidentity map is therefore a coordinate change fixed by retained
boundary data, not a new physical transition.  The archive is
pseudonaturally associative, with a strict cocycle among its coordinate
charts; it is not literally strict associativity in one fixed coordinate
basis.  No associator phase or primitive register is needed.  The uniform
seam state is invariant, the complete Fourier archive is preserved, and the
normalized endpoint geometry weights are untouched.

## Scope

This is an exact finite three-cell theorem conditional on the C34/C35
Gauss/counting/type/kernel bridge.  It does not prove the four-cell pentagon,
arbitrary-cover geometry functoriality, the full multi-decision CSG law, or
selection of the cosmological state, kernel, or cap phase.

Machine certificate: `support_three_geometry_junction_seam_associator_gate.py`
and its JSON/result artifacts.
