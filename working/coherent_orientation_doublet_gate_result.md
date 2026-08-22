# Minimal coherent orientation-doublet gate

## Candidate

The smallest coherent enlargement pairs the two conjugate Weyl orientations:

```text
D_g = |+><+| tensor W_g
    + |-><-| tensor conjugate(W_g).
```

Exchanging two public marks acts on the orientation leg by

```text
R(g,h)=diag(chi(g,h),conjugate(chi(g,h))) tensor I3,
chi(g,h)=omega^(p_g f_h-p_h f_g).
```

This is not an arbitrary ansatz: the two sectors and their conjugation are the
certified `j=1,2` support-cocycle orientations.

## Sewing passes

The carrier itself is fully consistent:

```text
projective residuals                 1.25e-15
exchange-interchanger residual       1.34e-15
bicharacter/hexagon residual          6.50e-16
three-event braid residual            1.57e-16
antiunitary J residual                0
```

Thus the failure below is not a failure of the conjugate doublet or its
categorical sewing.

## Exact effect classification

The commutant of every exchange interchanger has complex dimension 18:

```text
Comm{R(g,h)} = M3 direct-sum M3.
```

Every off-diagonal orientation block is forbidden. Adding all Weyl transports
reduces the joint commutant to

```text
C direct-sum C,
```

of complex dimension two. Antiunitary `J` swaps the two scalars, leaving only
the scalar identity. Independently, the linear intertwiner equations give

```text
dim Hom(W_+,W_+) = 1,
dim Hom(W_-,W_+) = 0.
```

So a covariant eraser can select one orientation, but it cannot coherently
identify the two conjugate projective sectors.

## Controls

Keeping the orientation leg orthogonally retained changes no event
probability: the maximum factor defect is `2.22e-16`.

A deliberately coherent `|+x>` boundary read does produce interference. Its
single-event factors are

```text
1    on the exact-action line p=0,
1/2  on all six transverse labels.
```

But this read is not an observable on the sewn cylinder:

```text
maximum exchange-effect residual       0.8660254
maximum birth-order probability change 0.75
```

The witness uses marks `(0,1)` and `(1,2)`, for which the two orders have
probabilities `0.25` and `1.00`. The intrinsic archive channel also contracts
orientation coherence with spectral radius `0.8954748`, rather than preserving
it as a fixed mode.

At one event the coherent read is merely a positive line/transverse scalar
reweighting, so it also inherits the preceding analytic horizon-three no-go.

## Coordinate audit

The interference factors are covariant under the explicit causal action to
`2.78e-16`, selecting the line `{(0,0),(1,0),(2,0)}`. They violate the stored
coordinate-swapped `GROUP.aut_orbits` partition by `0.5`. The earlier scalar
tests were insensitive to this swap; phase-sensitive work is not. Future
coherent gates must use the explicit action or transform the phase convention
at the same time.

## Verdict

```text
conjugate doublet carrier                         CONSISTENT
retained orientation legs                         CLASSICAL / INVISIBLE
invariant off-diagonal orientation effect         NONE
covariant linear coherent eraser                   NONE
chosen coherent boundary read                      BREAKS SEWING
intrinsic preservation of orientation coherence   NO
minimal stationary multi-leg repair                CLOSED.
```

The next model cannot simply add a second conjugate copy of the qutrit. It
must change the exchange/read architecture so that an off-diagonal invariant
actually exists—for example a causal-context-dependent intertwiner, a
chart-transported read included in the cylinder data, or a larger fusion leg
with a nontrivial invariant multiplicity space. Any of these is a new
dynamical law.

Reproduce with:

```text
python working/coherent_orientation_doublet_gate.py
```

