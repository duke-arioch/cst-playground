# Tail-cut/Wilson exchange-square gate

## Verdict: **PASS, but as braided kinematics—not backreaction**

The premortem changed the candidate before the dynamics test.  The exploratory
phase \(\omega^{a\cdot h}\) is not canonical: when both \(a\) and \(h\)
transform as incidence-decoration vectors, only **8**
of the 48 \(GL(2,3)\) matrices preserve the dot product.  Exhausting all
bilinear forms finds no nonzero untwisted \(GL(2,3)\)-invariant form.

The already-derived Weyl carrier supplies the correct alternating phase

\[
\chi(a,h)=\omega^{p_a f_h-p_h f_a}.
\]

It is the unique nonzero form up to scale under \(SL(2,3)\).  Under the other
24 transformations it conjugates, exactly compensated by swapping the two
certified orientation sectors.  The conjugate doublet is fully
\(GL(2,3)\)-covariant in all 3888 tested cases.

## Strict DGC: rejected as a local growth phase

Among the 81 \((a,h)\) exchange squares, \(\chi=1\) on 33 and is a nontrivial
cube root on **48**.  The tail-first cycle move may read \(a\), but the
cycle-first tail move sees zero public cycle boundary and has no local access
to hidden \(h\).  It therefore cannot acquire the compensating phase as an
ordinary tail-growth kernel.

Rephasing the initial, intermediate, or final state representatives changes
the square-holonomy residual by only `4.578e-16`.  Thus
strict scalar DGC forces \(\chi=1\); the nontrivial phase is not a coboundary.

## Braided DGC: exact

The phase is nevertheless not an invented repair.  For the certified Weyl
doublet \(D_a,D_h\),

\[
D_aD_h=R(a,h)D_hD_a,
\qquad
R=\operatorname{diag}(\chi I_3,\bar\chi I_3).
\]

The measured exchange residual is `1.337e-15`.  Both
bicharacter hexagons pass to `6.497e-16`, the three-move braid
passes to `1.570e-16`, and the controlled exchange is an exactly
unitary CP/TP channel to `1.140e-16`.  So the exchange square has a
mathematically complete **projective DGC transport**.

## Why this still does not produce geometry backreaction

As a raw controlled gate on independently fixed \(a\) and \(h\) registers,
\(\chi\) is maximally entangling: the Schmidt rank is 9 and the entropy is
`2.197224577336=\ln 9`.  But the two arms here are natural growth
slicings of the same final decorated causet.  Their system and observable
algebras must be transported by \(R\), not compared in one frozen chart.

The commutant of all arm transports \(\operatorname{diag}(1,\chi(a,h))\)
has dimension **2**: only arm-diagonal effects survive.
A fixed coherent arm eraser has covariance residual
`0.866025403784` and produces the slicing-dependent probability
range `[0.25, 1.0]`.
A phase-matched transported eraser sews, but returns probability one for every
\((a,h)\); it is the gauge identification itself, not a geometry-sensitive
observable.

Therefore the exchange phase is genuine quantum structure, but in this square
it is **kinematical transport**.  It neither selects the chain/V multiplicity
nor makes Wilson memory drive a later birth.

## Premortem ledger

| Check | Status | Result |
|---|---|---|
| Analytical test first | CLEAN | All 81 squares and all bilinear forms were exhausted. |
| Observable well-defined | CLEAN | Cut flux, Wilson class, and arm order were separated. |
| Smuggled assumption | FLAG RESOLVED | Dot product rejected; certified Weyl alternating form used. |
| Physical vs artifact | CLEAN | Frozen-chart interference fails covariance; transported reads are constant. |
| Effect size | CLEAN | Exact cube roots; raw controlled entropy is \(\ln9\). |
| Simplest alternative | CLEAN | Existing Weyl/DGC transport explains the result. |
| Falsifiability | CLEAN | An invariant off-diagonal arm effect would reverse the conclusion; none exists. |

## Consequence

This is a positive completion of the exchange-square question and a negative
answer to its dynamical interpretation:

```text
cut flux x Wilson memory
    strict scalar growth phase       forbidden
    certified Weyl interchanger      exact
    positive/coherent carrier        yes
    invariant geometry-arm read      none
    derived growth backreaction      no
```

The next useful finite search is now clear: inspect the other four cyclic
six-event common futures for a **timelike** interaction—one where Wilson memory
is actually inside the causal register read of a later birth.  Another
spacelike exchange square will only reproduce this interchanger.
