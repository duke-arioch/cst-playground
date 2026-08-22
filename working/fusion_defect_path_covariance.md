# Pentagon gate for geometry--defect backreaction

## Question

`fusion_defect_backreaction.py` supplied an explicit positive,
non-factorizing three-stage family.  Its local rule multiplies each resolved
tetrahedron component by a defect rotation controlled by

```text
q(r) = (number of tau labels in the six-edge closure r) - 4.
```

Pullback consistency alone does not make that rule intrinsic.  If two legal
Pachner/reassociation histories have the same marked boundary, their coherent
maps must agree when those histories are gauge descriptions of one process.
The smallest complete test is the Fibonacci associator pentagon.

## Typed pentagon

For an associator

```text
((a b)_e c)_d  ->  (a (b c)_f)_d
```

the resolved tetrahedron closure in the repository convention is

```text
r = (e, a, d, b, c, f).
```

The four faces are exactly the four fusion constraints.  Every nonzero
associator entry is lifted to a geometry--defect block

```text
F[f,e] exp(i theta q(r) sigma_z).
```

Flat incidence-derived defect transport may be trivialized on this simply
connected coherence cell; the displayed factor is the extra
geometry-controlled transport whose holonomy is being tested.

All 27 nonempty labeled Fibonacci pentagons were assembled.  Together they
exercise all 15 supported tetrahedron closures.  The uncoupled pentagons
close to `1.11e-16`.

## The first witness does not descend

At the witness value `theta = 0.35`, the four-tau pentagons have relative
transfer discrepancies

```text
total 1:    1.182718
total tau:  0.423845
```

and the worst discrepancy over all labeled cells is `1.288435`.  This is not
merely an operator difference invisible to quantum measure.  Pulling back a
full-support positive terminal kernel along the two paths gives relative
kernel discrepancies `0.3148455` and `0.1855469` in the two sectors.

A 721-point scan over one full period of the chosen one-parameter family
finds no interior exact member.  This scan is only a finite-coupling negative
check, not a proof excluding every isolated solution.

## Exact infinitesimal classification

Allow an independent real infinitesimal coefficient for every pair

```text
(supported closure r, Pauli generator X/Y/Z).
```

There are `15 x 3 = 45` variables.  Linearizing both sides of every labeled
pentagon gives a real system with numerical rank/nullity

```text
36 / 9.
```

The smallest nonzero singular value is `1.954`, so the numerical decision is
well separated.  It is also certified exactly.  Over every splitting
embedding of the Fibonacci field tested in `F_101` and `F_181`, the scalar
system has rank/nullity `12/3`; hence the three-Pauli system has `36/9`.

Multiplicity-free changes of trivalent fusion bases act by the coboundary

```text
delta g(e,a,d,b,c,f)
  = g(b,c;f) + g(a,f;d) - g(a,b;e) - g(e,c;d).
```

The five admissible Fibonacci vertices generate a scalar coboundary space of
rank three, or rank nine after tensoring with the three Pauli directions.
Those nine directions lie in the pentagon kernel exactly.  Because the exact
kernel also has dimension nine, they exhaust it.

**Result, with scope:** near the topological point, every path-covariant
closure-local `SU(2)` insertion of this entrywise form is a trivalent-basis
gauge transformation.  There is no physical infinitesimal backreaction
direction in this ansatz.  Commuting coboundaries exponentiate and satisfy
all 27 pentagons exactly, confirming their gauge interpretation.

The original `q` is not one of them: its scalar gauge-fit residual and its
linear pentagon residual are both exactly/nondegenerately `4` in the chosen
normalization.

## Independent-event locality

Two edge-disjoint marked patches commute exactly when they act on separate
local defect factors.  Making both touch one global qubit instead gives
commutator `0.423845`.  Thus the rank-two register cannot be a single global
object updated by arbitrary independent patches; it must be locally typed
or transported on an actual defect worldline.

## Interpretation: the causality--Pachner fork is now concrete

The earlier witness remains a valid positive coherent family along a chosen
growth history, but it is not an exact path-independent law.  There are two
honest continuations:

1. **Pachner histories are gauge.**  Then the calculation is a local no-go:
   closure-controlled qubit rotations are pure gauge or inconsistent.  New
   matter must use larger framed/tube/module data, non-entrywise channel
   operators, or a covariant renormalization channel.
2. **Causal growth histories are physical.**  Then the pentagon discrepancy
   need not be set to zero.  It becomes a candidate discrete curvature or
   backreaction holonomy.  This interpretation is not automatic: the
   holonomy must still obey local composition/Bianchi-type constraints,
   admit a fixed completely positive coarse-graining rule, and have a
   controlled semiclassical scaling limit.

The fixed-channel experiment is now complete in
`fusion_defect_cp_renormalization.py`.  No defect-only trace-preserving
channel works.  A joint CPTP conditional expectation does close every
training and held-out pentagon exactly, but its range is only
`span{I, I_geometry tensor Z_defect}`: it retains one classical charge bit
while erasing local geometry and quantum defect coherence.  The next target
is therefore to enlarge this retained algebra with framed/tube/module defect
data and test multi-patch composition.

## Reproduction

```powershell
python working/fusion_defect_path_covariance.py
```
