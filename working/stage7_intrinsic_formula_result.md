# A compact intrinsic stage-7 backreaction law

## Decision

The formula-search gate passes, with an important qualification. The full
38-dimensional stage-7 extension family contains a compact quadratic law of
local causal incidence. Linear incidence is exactly inconsistent, while the
quadratic ansatz reduces the physical family from 38 dimensions to 3. It does
not yet select a unique law.

The premortem control mattered. The earlier 28-class sparse representative
was produced by setting elimination coordinates to zero. Fitting that table
directly could therefore have mistaken an algorithmic choice for physics.
This search instead imposed candidate intrinsic functions on all 1,622 read
classes and solved the original Bell/read-local/sewing equations.

## The law

Let `G` be one only when the birth jointly reads both durable archive records
and its retained intrinsic precursor core is full; otherwise let `G=0`.
Inside that core define

```text
R = number of post-archive events that jointly read the archive
S = number of those reader events with no outgoing reader Hasse link
I = total incoming new-event Hasse incidence at readers
O = total outgoing new-event Hasse incidence from readers
B = boundary incidence leaving reader events
N = boundary incidence leaving nonreader events.
```

One exact solution is

```text
f = G [4(S-R) + O(I+2) + B(3-I-2B-2N)].
```

All quantities are isomorphism-invariant counts of the intrinsic read class.
No ambient stage label, birth order, parent identifier, canonical vertex
number, or lookup-table entry appears. Boundary incidence on the old archive
cancels algebraically.

The structure is naturally a reader-current/divergence law. The first term
penalizes reader propagation away from reader sinks; the second counts internal
reader transport; the third couples outgoing reader current to both reader and
nonreader boundary load. This interpretation is structural, although the
particular numerical coefficients are presently selected by the finite exact
constraints rather than an independent action principle.

## Exact gates

```text
intrinsic read classes                                 1,622
unrestricted stage-7 affine dimension                    38
linear local-incidence law                       inconsistent
quadratic feature evaluation rank                         86
quadratic constraint rank                                 83
quadratic induced physical dimension                       3
linear/read-local/sewing residuals                          0
fixed stage-6 profile residuals                             0
spacelike two-birth comparisons                         4,464
quadratic/cubic sewing violations                          0.
```

The explicit law has 29 nonzero classes, with values

```text
-2 :  2 classes
-1 : 16 classes
+1 : 10 classes
+4 :  1 class.
```

Thus `max |f|=4`; with `||H||=1`, strict factor positivity holds for
`|epsilon|<1/4`.

At `epsilon=1/8` and selected qutrit expectation `<H>=-1/2`, the operational
audit gives

```text
responding parent classes                         13
responding cylinder outcomes                      39
maximum absolute probability shift              1/44
maximum relative probability shift                1/4
unread leakage                                      0
normalization residual                              0.
```

## What changed

The previous result established existence by an exact but partially arbitrary
sparse representative. The new result replaces that lookup description with
a local event/register rule. In the database-log analogy, the relevant objects
really do look more like causal activities: events acquire the ability to read
a durable archive, reader-to-reader Hasse links transport that ability, and
boundary links record dependencies still leaving the retained transaction
core. Geometry responds to this causal incidence pattern, not directly to a
spatial position.

This remains a finite-horizon result and a modelling ansatz. Quadratic local
incidence narrows the choice to three physical directions but does not explain
why nature chooses this particular point, the uniform scalar baseline, or the
coupling scale and sign.

## Next gate

That gate has now been run. The exact intrinsic basis is three-dimensional and
the whole family passes stage-7 nonlinear sewing. Stage-8 projective extension
then reduces it to the affine line

```text
f_compact + 2 d2 - 2 d3 + a d1.
```

The line has exact rational linear lifts but its free-zero lift has five
nonlinear violations among 68,417 comparisons. The next gate is to determine
whether the 281-dimensional new-stage linear kernel can cancel those five
obstructions without creating others. See
`stage8_quadratic_persistence_result.md`.
