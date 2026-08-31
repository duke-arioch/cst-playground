# Geometry-fibered incidence/provenance junction theorem

## Conditional finite theorem

Take three boundary sources, two internal events `x,y`, and one common future
boundary cap `z`.  Consider the two causal fillings

```text
peer:    sources -> x || y -> z,
linked:  sources -> x -> y -> z.
```

They induce the same causal order on the four boundary events.  Put an
oriented `F3` label on every Hasse edge and impose the declared Gauss condition
that divergence vanishes at `x,y`.

Then:

1. both bulk-flow spaces map surjectively to the common boundary augmentation
   module `A4`, containing 27 labels;
2. each peer boundary fiber is an affine `F3^3` cycle torsor with 27 fillings;
3. each linked boundary fiber contains exactly one filling;
4. the normalized uniform-fiber maps `V_peer,V_link` are isometries from the
   boundary counting space into their bulk spaces, and their adjoints are
   boundary coisometries;
5. cycle-translation invariance uniquely selects the peer uniform-filling
   line, while the other 26 Fourier modes remain orthogonal archive states;
6. for endpoint types `a,b`, the symmetric endpoint kernel defines the exact
   normalized direct-sum birth

   ```text
   J_ab|q> = sqrt(1-p(a,b)) V_peer|q,a,b>
              direct-sum sqrt(p(a,b)) V_link|q,a,b>;
   ```

7. on the invariant peer/link code subspace, for every phase `phi`,

   ```text
   B0=sqrt(1-p) P0 + exp(i phi)sqrt(p) L,
   B1=sqrt(p) P0 - exp(i phi)sqrt(1-p) L
   ```

   is a complete orthonormal cap basis.  Together with the 26 peer cycle
   modes it gives a unitary completion with no postselection.

This is the smallest geometry-indexed provenance junction repairing one
linked/peer endpoint decision.  It is conditional on the Gauss constraint,
counting metric, primitive endpoint types and kernel, and coherent cap phase.
It does not yet establish composition of overlapping junctions.

## Flow classification

Write peer edge labels as

```text
u_i : source_i -> x,
v_i : source_i -> y,
r   : x -> z,
s   : y -> z.
```

For boundary divergence `q=(q0,q1,q2,qz) in A4`, choose arbitrary
`u=(u0,u1,u2) in F3^3` and set

```text
v_i=-q_i-u_i,
r=sum_i u_i,
s=sum_i v_i.
```

The boundary constraint implies `r+s=qz`.  This parameterizes all 27 peer
fillings and displays the cycle torsor explicitly.

For the linked graph, write the three source-to-`x` labels as `u_i`, with
`r:x->y` and `s:y->z`.  Internal conservation forces

```text
u_i=-q_i,
r=sum_i u_i,
s=r=qz,
```

so there is one filling.

For the full `F3^2` incidence group, the two characters tensor independently:
there are 729 boundary labels and 729 peer fillings per boundary, while the
linked fiber remains a singleton.

## Boundary comparison and information retention

For either geometry `G`, define

```text
V_G|q> = |fiber_G(q)|^(-1/2) sum_(g in fiber_G(q)) |g>,
Q_G=V_G^dagger.
```

Disjoint fibers imply `V_G^dagger V_G=I`.  Translation by the peer cycle
group is transitive, so its invariant subspace in each fiber is one
dimensional.  Therefore the comparison

```text
T=V_link Q_peer
```

maps the unique invariant peer vacuum to the linked filling at the same
boundary and annihilates nontrivial cycle characters.  It compares the common
boundary sector without pretending that the unequal raw archives are
isomorphic or deleting their additional cycle information.

## Endpoint normalization and coherent completion

Because the peer and linked summands are orthogonal and

```text
[1-p(a,b)]+p(a,b)=1,
```

`J_ab` is an isometry.  This closes the one-decision support defect found in
the fixed peer tower while retaining type-sensitive geometry probabilities.

The `B0,B1` rotation is unitary for every `p` and `phi`; the second outcome is
the complement required by trace preservation.  A coherent peer/link input
therefore exhibits a boundary-measurable geometry cross term, while an
incoherent mixture does not.  The cross term is invariant under peer cycle
translations because it uses only the unique uniform cycle mode.

## Locality and covariance

Named peer births commute: exchanging `x,y` leaves every final named flow and
boundary label unchanged.  The linked filling has one causal order and creates
no spurious refoliation square.  Disjoint junction factors commute, and an
unread spectator multiplier cancels from linked/peer odds.  These finite
checks certify the local junction, not arbitrary overlap coherence.

## Open composition gate

The previous three-peer cylinder omitted total linked-sector probability
`467/576`.  The present theorem repairs one local binary decision.  It has not
proved that several overlapping junctions compose to reconstruct that entire
mass, nor that their boundary coisometries satisfy associativity without a new
seam register.  That overlapping-junction square is the next decisive test.

Machine certificate:
`support_geometry_fibered_incidence_provenance_junction_gate.py` and its
JSON/result artifacts.
