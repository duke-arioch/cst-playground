# Six-event Wilson transfer gate

## Verdict: **PASS: real Wilson memory, neutral-sector factorization**

The first cyclic chain/V common future really does carry hidden decorated
memory.  Its unsigned incidence matrix has rank 5 on six edges, hence one
scalar cycle generator.  Over \(K=\mathbb Z_3^2\), every public charge sector
has nine hidden lifts, resolved by

\[
h=e_{04}-e_{14}+e_{15}-e_{05}\in K.
\]

The cycle flow

\[
(e_{02},e_{04},e_{05},e_{14},e_{15},e_{23})
=(0,t,-t,-t,t,0)
\]

has zero public vertex charge and zero aggregate newborn-event write for every
one of the nine \(t\)'s, while its Wilson read is exactly \(h=t\).  This is a
genuine edge-cycle observable, not the natural-order Weyl artifact rejected in
the five-event tree.

## Quantum-consistency checks

- all 48 \(GL(2,3)\) transformations preserve the character pairing
  \(c\cdot h\) when \(c\mapsto M^{-T}c\) and \(h\mapsto Mh\);
- swapping the two square tops, \(4\leftrightarrow5\), sends \(h\mapsto-h\)
  and therefore conjugates every character phase;
- the Hesse \(O_6\) translation kernel has eigenvalues
  `[-0.0, -0.0, -0.0, 1.5, 1.5, 1.5, 1.5, 1.5, 1.5]`, so it is positive
  semidefinite with rank six;
- individual character pair Grams have minimum eigenvalue
  `0.000e+00`;
- the event-aggregate writes vanish, so changing the natural growth slicing
  creates no Weyl-order phase for the cycle flow.  No fitted interchanger is
  being used to manufacture the result.

## The decisive Bell-locality result

The V path creates events 5 and 4 before the tail.  The chain path creates the
same two events after carrying the extra tail
\(0\to2\to3\).  But event 4 has the same precursor \(\{0,1}\), the same
pre-closure core \(0\to5\leftarrow1\), the same core charges, and the same new
edge labels in both arms when the tail has zero interface flux.  Both the
opening and closing reads are then identical for
**18/18**
local moves.

Consequently, in that neutral sector, any stage-independent register-aware Bell
kernel \(\kappa(h)\) must be shared.  For an explicitly nonuniform complex
\(\kappa\), the joint
arm/cycle amplitude has singular values
`[1.0, 0.0]` and rank
**1**.  The positive joint Gram is exactly

\[
G_{\rm geometry}\otimes G_{\rm Wilson}
\]

to residual `0.000e+00`.  The Wilson sector survives,
but it factorizes from the chain/V geometry multiplicity.

The positive control is important.  Multiplying only the V arm by the
nonconstant phase \(\omega^{h_1}\) raises the Schmidt rank to
**2**, with singular values
`[0.770048032345, 0.637985915112]`.  It does so
only by assigning different kernels to identical Bell-local reads.  A
chain-versus-V Wilson phase is also reproduced unchanged within the chain arm
itself, proving that it labels decoration, not shape in this neutral slice.

## The surviving coupling channel

The neutral qualification matters.  A general decoration \(a\) on the tail
edge \(0\to2\) contributes cut flux to the public register at the shared event
0.  The chain-first path sees this register before births 5 and 4; the V-first
path, where the tail is appended later, does not.  Across all 81 pairs
\((a,h)\), the two-step reads agree in
**9** cases—exactly
the nine with \(a=0\)—and disagree in the remaining
**72**.

Thus nonzero tail flux is not an unread spectator and Bell locality does not
forbid a read-dependent coupling to it.  The natural candidate
\(\omega^{a\cdot h}\) is nontrivial, with pairing counts
`{0: 33, 1: 24, 2: 24}`.  This script does **not** yet certify it as
dynamics: the V-first path must acquire a compensating phase when the tail is
added later.  Whether that compensation is a natural DGC cocycle or an illicit
order-dependent interchanger is the next gate.

## Premortem ledger

1. **Identity check:** the incidence kernel and Wilson coordinate were derived
   before fitting any phase; all 729 scalar assignments were exhaustively
   partitioned into 243 fibres of size three.
2. **Observable check:** \(h\) changes within a fixed public charge sector and
   is therefore a real hidden read, not a charge relabelling.
3. **Assumption check:** the \(O_6\) response is an optional Hesse model choice.
   Neutral-sector factorization holds for arbitrary shared \(\kappa\); it has
   not been extrapolated across nonzero cut flux.
4. **Artifact check:** aggregate event writes vanish and the two growth paths
   are legal linear extensions, excluding natural-order phase contamination.
5. **Scale check:** nonzero character phases are cube roots of unity—an
   order-one effect, not numerical residue.
6. **Simplest alternative:** in the neutral slice, the data fit independent
   topological quantum memory; outside it, ordinary public cut flux is the
   minimal alternative explanation for any coupling.
7. **Falsifier:** a legal coupling must sew around the complete tail/cycle
   exchange square and define a positive normalized instrument; merely using
   the arm name or absolute stage fails this gate.

## Conclusion

This is a useful narrowing, not a failure of the decorated program.  The
six-event witness establishes a nontrivial, positive, covariant Wilson-memory
sector.  It simultaneously shows that this sector does **not** by itself solve
the geometry-multiplicity problem in the neutral slice.  The sharpened next
test is the finite tail/cycle exchange square: can visible cut flux \(a\) and
hidden Wilson memory \(h\) carry a natural bicharacter cocycle while preserving
DGC, positivity, and normalization?
