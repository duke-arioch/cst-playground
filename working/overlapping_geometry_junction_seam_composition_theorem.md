# Overlapping geometry-junction seam-composition theorem

Consider two completed C34 incidence/provenance cells `U,V` over `F3` that
share a source and a cap but no edge.  Each cell may independently have the
peer or linked causal filling.  Impose the declared internal Gauss constraint
and use the counting Hilbert metric.

## Theorem

For every one of the four peer/linked geometry pairs:

1. the glued graph maps onto the same five-dimensional conserved boundary
   image, containing `3^5=243` scalar boundary labels;
2. its zero-boundary flow dimension is
   `beta(U)+beta(V)+1`;
3. the tensor product of the two local flow fibers has dimension only
   `beta(U)+beta(V)`;
4. the quotient is one-dimensional over `F3`, exactly the
   Mayer--Vietoris seam

   ```text
   s=c(U intersection V)-c(U)-c(V)+c(U union V)=1;
   ```

5. every merged global boundary label has exactly three compatible pairs of
   local source/cap boundary labels; their relative allocation is a seam
   coordinate `sigma in F3`, and retaining it gives a bijective
   parameterization of the global fiber and hence restores the full-archive
   composition square.

For the full `F3^2` edge decoration this tensors to a two-trit, nine-state seam
register.

## Proof certificate

The incidence matrices have full ranks `9` and internal-row rank `4` in every
branch.  Their cycle dimensions are `7,4,4,1` for peer/peer, peer/linked,
linked/peer and linked/linked.  The embedded local-cycle ranks are
`6,3,3,0`, respectively.  Direct modular row reduction constructs a global
cycle outside each local span.  Since the quotient dimension is one, its
three translates exhaust the global fiber.

Thus an archive formed after prematurely merging the two local boundary
ledgers is smaller by exactly a factor three per scalar character.  A local
uniform vacuum supported on a single seam coset has
overlap squared `1/3` with the direct global uniform vacuum (`1/9` for the
full `F3^2` decoration).  Boundary evaluation can nevertheless map both to
the same boundary ket, so boundary-only associativity is strictly weaker than
archive pseudonaturality.

The seam therefore does not require a new primitive degree of freedom in this
construction.  It is the relative source/cap flow allocation already present
in the pair of local boundary records.  Composition succeeds precisely when
that record is retained rather than quotienting directly to the merged
boundary charge.

The normalized seam ket is independent of the linked/peer branch.  It
therefore leaves the D41 endpoint probabilities normalized and does not alter
disjoint Bell-spectator cancellation.  The seam is neither an additional
fitted coupling nor an independent physical input; it is the minimal retained
descent datum already predicted by the global conserved-flow ledger.

## Scope

This is an exact finite two-cell composition theorem conditional on the C34
Gauss/counting/type/kernel bridge.  It does not select the cosmological state,
kernel or cap phase, recover the full three-peer missing mass, prove the
three-cell associator, four-cell pentagon, or construct an arbitrary-causet
quantum functor.

Machine certificate:
`support_overlapping_geometry_junction_seam_composition_gate.py` and its JSON
and result artifacts.
