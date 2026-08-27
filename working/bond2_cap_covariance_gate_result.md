# Bond-two cylinder gate: cap/refoliation covariance

## Headline result

The minimal bond-two contraction is positive and covariant at any **chosen**
common-future cap, but the present append-history construction does not derive a
cap-independent local measurement.  With the physical unread future represented
by the raw coherent sum over all completion histories, the cap ray changes with
the reconvergence geometry.  The current construction therefore lands on the
**distinguished final-boundary-condition** side of the pre-registered fork.

This is not a failure of the bond-two cylinder.  It is a classification of what
the cylinder presently means.  A local-measurement reading can still be recovered
only if natural-label/completion multiplicity is first shown to be gauge and a
specific quotient/group-averaging rule is derived.  Choosing one by convention
would simply assume the desired answer.

## Pre-registered decision rule

1. Contraction available at any reconvergence event, with cap/refoliation
   covariance and no hidden history-normalization choice: **local measurement**.
2. Positive contraction consistent only after a terminal cap/history aggregation
   is selected: **final-boundary-condition theory**.
3. No positive covariant terminal contraction: **bond-two cylinder failure**.

The result is case 2.

## Census and construction

The test exhausts all naturally labelled posets through six events and every
embedded three-event chain/V stem that is an order ideal:

| size | naturally labelled posets | labelled common futures | unlabelled common futures |
|---:|---:|---:|---:|
| 5 | 357 | 9 | 1 |
| 6 | 4,824 | 271 | 12 |

There are 15 inequivalent embedded cap comparisons.  Their chain/V completion
counts range independently over 1, 2, and 3; all of

\[
(1,1),(1,2),(1,3),(2,1),(2,2),(2,3),(3,1),(3,2),(3,3)
\]

occur.

For each cap $F$, CSG family, and stem pair, the two-component cap row was
formed four ways:

- one representative completion;
- orbit average (the same projective representative after quotienting);
- raw coherent sum over all completion orders;
- square-root multiplicity weighting.

The normalized rank-one effect $E_F=r_F^\dagger r_F/\lVert r_F\rVert^2$, its
complement, the induced carrier kernel, $GL(2,3)$ record covariance, basis
rephasing covariance, and cap motion under a universal future top were tested.

## Results

The first three numerical columns below use distance from the five-event
reference cap, matching the pre-registered implementation.  The last column
adds the full pairwise raw-cap diameter.

| CSG family | representative reference distance | raw reference distance | square-root reference distance | raw full diameter |
|---|---:|---:|---:|---:|
| percolation 0.2 | $3.09\times10^{-16}$ | 0.6541 | 0.3731 | 1.1297 |
| percolation 0.7 | $2.29\times10^{-16}$ | 0.6861 | 0.3789 | 1.1170 |
| percolation 1.4 | $4.00\times10^{-16}$ | 0.7038 | 0.3743 | 1.0920 |
| generic positive | $1.47\times10^{-16}$ | 0.7013 | 0.3762 | 1.0984 |

Additional gates:

- maximum aggregation-convention disagreement: **0.7038**;
- maximum DGC residual: $1.39\times10^{-17}$;
- maximum cap-motion residual after adjoining a universal top:
  $3.42\times10^{-16}$;
- minimum cap-effect eigenvalue: $-8.33\times10^{-17}$;
- minimum complementary-effect eigenvalue: $-2.22\times10^{-16}$;
- minimum carrier-kernel eigenvalue: $-2.10\times10^{-15}$;
- maximum $GL(2,3)$ covariance residual: exactly 0;
- maximum basis-rephasing residual: $4.46\times10^{-16}$.

The small negative eigenvalues are roundoff.  Every tested cap defines a valid
positive two-outcome instrument.  This positivity is primarily a construction
check: normalizing a nonzero row produces a rank-one projector, so cap covariance,
not positivity alone, is the discriminating part of this gate.

## Why covariance fails

DGC makes every representative completion of a fixed stem projectively
collinear.  If $a_C,a_V$ are representative chain/V completion amplitudes and
$N_C(F),N_V(F)$ their numbers at cap $F$, the raw unread-future row is

\[
r_F^{\rm raw}\propto\bigl(N_C(F)a_C,\;N_V(F)a_V\bigr).
\]

Thus DGC removes dependence on **which** completion represents an orbit, but it
does not remove the relative orbit multiplicity $N_C(F)/N_V(F)$.  That ratio
varies across reconvergence geometries and rotates the normalized cap effect.
Adjoining a universal top changes neither relative multiplicity nor the effect,
which explains why ordinary forward cap motion passes while cap-shape covariance
fails.

This also explains why the representative-path calculation looked perfectly
covariant: it silently set both multiplicities to one.

## Interpretation and assumption audit

The result rules out the claim that the current append amplitudes already supply
a normalization-independent measurement at every reconvergence.  It does **not**
prove that fundamental causal-set quantum theory must have a final boundary.
There remains one principled fork:

- If distinct natural labelings/completion orders are physical alternatives,
  their coherent multiplicities are part of the cap and the terminal-boundary
  reading is forced for this construction.
- If they are gauge copies, one must derive the physical group average or orbit
  measure.  The representative/orbit ray then passes cap covariance, but the
  quotient and its normalization—not merely DGC—must be supplied by the theory.

The premortem therefore changed the headline gate by requiring agreement across
history-normalization conventions.  Without that requirement, a representative
completion would have produced a false positive.

## Programme consequence and next gate

The positive news is substantial: the rank-two future carrier really does close
as a positive quantum boundary instrument and respects the decoration symmetries.
The obstruction has moved to one sharply identified place: **the physical measure
on refoliation/natural-label orbits**.

The next gate should not add another growth coupling.  It should construct the
minimal labelled-history groupoid for these caps and ask whether consistency of
gluing, DGC, and strong positivity uniquely selects an orbit measure.  There are
three decisive outcomes:

1. a unique quotient measure restores the cap ray: derived local measurement;
2. the raw coherent measure is selected: genuine final-boundary theory;
3. several positive measures survive: interpretation remains extra structure.

Machine record: `bond2_cap_covariance_gate.json`.  Reproducer:
`bond2_cap_covariance_gate.py`.
