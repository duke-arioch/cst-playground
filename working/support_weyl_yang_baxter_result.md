# Support intersection, Weyl actions, and the colored Yang--Baxter defect

## Question

The flat bicharacter model treated the overlapping partial supports
`P={m0,m1}` and `Q={m1,m2}` with commuting clocks.  This test asks whether the
actual theta support geometry supplies an oriented pairing that can assign
complementary qutrit clock and shift actions, and whether their pairwise
interchangers sew across three-event growth.

## The support pairing

The branch-difference space spanned by `e01,e12` is the standard two-dimensional
representation of the middle-event permutation group.  Over `Z3`, a three-cycle
and a reflection act as

```text
r = [[0,2], [1,2]],       det(r)=+1,
s = [[0,2], [2,0]],       det(s)=-1.
```

All `3^4=81` bilinear forms were enumerated.  Exactly three are alternating
and satisfy the orientation-twisted covariance law

```text
g^T J g = det(g) J:

J0 = [[0,0], [0,0]],
J+ = [[0,1], [2,0]],
J- = [[0,2], [1,0]].
```

For the two partial support vectors, `J+(P,Q)=1` and `J-(P,Q)=2=-1 mod 3`.
Thus the incidence representation determines a unique nonzero alternating
pairing up to orientation.  Causal reflections exchange its two signs; CST
does not select one sign by itself.

This is not an ordinary topological intersection form on a graph.  It is the
orientation line of the theta support representation.

## Complementary Weyl realization

Let the `P` crossing act on the shared full-top qutrit by the clock `Z^p`, and
let `Q` act by the shift `X^(j q)`, where `j=1,2` labels the orientation sector.
The qutrit relation is

```text
Z X^j = omega^j X^j Z.
```

The Weyl residual is `6.50e-16` for both nonzero sectors.

Two colored braid routes take `F,P,Q` to `Q,P,F`.  Their action on a basis
state differs because the `F-Q` crossing shifts the qutrit label before the
other route performs its `F-P` clock crossing.  The raw colored Yang--Baxter
residual is

```text
sqrt(3) = 1.732050807568877...
```

in both orientation sectors.  The zero pairing is the expected strict control
and has zero residual.

## Pairwise no-go and associator repair

Could a direct partial--partial phase repair strict Yang--Baxter?  Every
label-preserving cube-root phase on the four `(p,q)` sectors was tested:

```text
3^4 = 81 pairwise phase interchangers.
```

The minimum residual remains `sqrt(3)`.  Such a phase appears once on each
braid route and cancels from their ratio.  Therefore no context-independent
diagonal `P-Q` interchanger repairs the defect.

The route ratio is instead the three-object associator candidate

```text
A_j(f,p,q) = omega^(-j p q).
```

It is identity on nine of the twelve sectors and nontrivial on the three
sectors with `p=q=1`:

```text
j=1: eigenvalue 1 (multiplicity 9), omega^2 (multiplicity 3),
j=2: eigenvalue 1 (multiplicity 9), omega (multiplicity 3).
```

The computed braid defect equals this operator below `6.5e-16`; inserting it
repairs the colored sewing to the same tolerance.  The two associators are
complex conjugates to `6.48e-16`.

## Interpretation

This is the first place in the CST funnel where pairwise connection data is
provably insufficient.  Overlapping causal support plus an orientation sector
produces a projective colored braid relation and demands an `F`-like
three-object coherence map.

This is structurally analogous to the earlier Fibonacci `F/R` gluing, but it
is not Fibonacci data: it is a `Z3` Weyl/clock associator arising from the
theta support representation.  It supplies a concrete bridge between the CST
growth arm and categorical quantum coherence.

The result remains scoped:

- choosing a nonzero orientation sector is extra global data, or requires a
  doubled reflection-invariant theory;
- the complementary Weyl realization is the minimal realization of the
  pairing, not yet a uniqueness theorem for all pure instruments;
- the 81-case no-go covers label-preserving diagonal `P-Q` interchangers;
- `lambda` factors out and is still not selected;
- the repairing operator is only an associator **candidate** until it passes a
  four-object pentagon.

## Next gate

The pentagon has now passed.  Adding `R={m2,m0}` gives a legal 24-order growth
geometry with carrier `M72`.  Causal `S3` admits exactly one coefficient-system
extension for each local value.  Both nonzero orientation sectors satisfy the
physical pentagon exactly and all `27^4=531441` equations of their `Z3^3`
completion.  Their alternating tricharacter exponents are `1` and `2`, proving
that they are nontrivial conjugate 3-cocycle classes rather than coboundaries.

The revised next gate is the pair of braided hexagon identities relating the
full colored crossing data to this now-certified associator.

Machine source and certificate:

- `support_weyl_yang_baxter.py`
- `support_weyl_yang_baxter.json`
- `support_associator_pentagon.py`
- `support_associator_pentagon.json`
