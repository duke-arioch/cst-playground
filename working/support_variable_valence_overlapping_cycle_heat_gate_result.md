# Variable-valence overlapping-cycle heat gate

## Verdict

**The immutable birth mechanism survives, but the proposed complete
multicycle heat reduction fails exactly at valence three over F3.  The
surviving heat process is a lawful coarse shadow, not the full cycle memory.**

For `K_(1,m,1)` the top birth appends `m` fresh upper Hasse edges and closes
cycle rank `m-1`.  Exhausting `m=2,3,4` gives:

| top valence m | cycle rank | edge configurations | `(q,h)` fibre size | radical dim | equivariant retractions | heat endpoint residual | naive product TV | serial first-cycle supports |
|---:|---:|---:|---|---:|---:|---:|---:|---:|
| 2 | 1 | 81 | `[1]` | 0 | 3 | 4.16e-15 | 0.000000 | 1 |
| 3 | 2 | 729 | `[3]` | 1 | 0 | 2.78e-16 | 0.016711 | 3 |
| 4 | 3 | 6561 | `[1]` | 0 | 3 | 2.08e-16 | 0.019021 | 6 |

For `m=2` and `m=4`, every edge configuration is reconstructed uniquely by

```text
(public incidence boundary q, multicycle flux h).
```

For `m=3`, this statement is false: 729 edge ledgers collapse to only 243
`(q,h)` values, with every fibre having size three.

## The characteristic-three obstruction

The missing mode is explicit:

```text
lower marks = (1,1,1)
upper marks = (-1,-1,-1).
```

It is nonzero, has zero public incidence, and has zero value under every
path-difference read.  It spans

```text
ker(B) intersect Im(B^T),
```

whose dimension is one only at `m=3` in this census.  This is not repaired by
choosing another reference path.  Exhausting the full four-parameter family
of `S_m`-equivariant maps between the two path modules finds

```text
m=2: 3 equivariant retractions
m=3: 0 equivariant retractions
m=4: 3 equivariant retractions.
```

Therefore the incidence extension does not split equivariantly when the
valence equals the field characteristic.  The full durable edge ledger cannot
be compressed covariantly into an independent public-charge register times an
`m-1` component path-flux register.

## Correlated multicycle heat

Choose one of the `m` bottom-to-top paths as a temporary reference and read

```text
h_i = (lower_i-upper_i) - (lower_ref-upper_ref).
```

The path-difference map still pushes the independent edge preparation to a
continuous convolution semigroup on `Z3^(m-1)`.  Its partition is strongly
lumpable for every microscopic edge state, with worst residual
`0.000e+00`.  Its endpoint agrees with the fresh-edge
measure within `4.163e-15`.

Every individual cycle marginal is still the scalar heat kernel with area
`4 tau`, residual `7.216e-16`.  But cycles sharing a
reference path are correlated: treating them as independent heat variables
misses by TV `0.016711` to
`0.019021` for ranks two and three.

The shared path contributes generator directions `(1,1,...)`.  That seam term
is not an extra interaction; it is the unavoidable pushforward of one edge
record being used by several cycle reads.  Multiplying separate face kernels
would double-count that record.

But at `m=3` this correlated heat is only a quotient shadow: it entirely misses
the uniform alternating closed mode.  It must not be identified with complete
topological memory.

## Basis and refoliation covariance

All choices of reference path give permutation-conjugate generators and
transported endpoint measures.  The maximum covariance residual is
`0.000e+00`.

Pairwise fresh-edge append channels commute with residual
`0.000e+00`.  This generates all middle-event
orders and all internal serializations of the top edge bundle.

There is one important refinement.  If an implementation publishes the first
individual cycle as the top bundle is serialized, that record depends on which
two upper edges happened to be processed first: there are respectively
`1, 3, 6`
possible first supports for `m=2,3,4`.  Those are algorithmic histories, not
different causal births.

The covariant closure record is instead the whole basis-free incidence kernel,
published atomically after the event and all its incident edges exist.  Every
middle permutation preserves that kernel exactly, including the modular mode
that coordinate heat reads miss.

## Bell locality and structural scope

The variable-bundle channel passes `66420` spectator comparisons:

```text
trace residual                 0.000e+00
Bell ratio residual            1.421e-14
Bell cross residual            1.388e-17
asymmetric-spectator control   16.290174.
```

Summing over fresh marks again returns an arbitrary structural CSG transition
unchanged, residual `0.000e+00`.  Therefore the result
is a variable-valence **passive decorated kinematics**, not backreaction.

## Meaning and scope

The part of the mechanism that survives has the form

```text
atomic causal birth
    -> append immutable incident edge bundle
    -> fold public incidence
    -> if rank closes, publish basis-free closed ledger
    -> correlated heat shadows appear under chosen quotient reads
    -> the unsplit durable ledger remains the complete state.
```

This both strengthens and limits the diamond result.  Overlapping cycles do
not require independent face couplings, and naïve factorization is wrong.  But
the diamond's clean `(q,Phi)` splitting was not generic: it fails at the
programme's especially important characteristic-three, triple-valence case.
The CRDT-like unsplit ledger is not optional bookkeeping; it is what prevents
the invisible mode from being erased.

The premortem observable check is therefore **FLAGGED**.  Nothing is adopted
into the programme, and we should not proceed directly to an arbitrary-graph
heat theorem.  The next step is to classify the nonsplitting itself across
group characteristic and append valence: compute when
`ker(B) intersect Im(B^T)` is nonzero, whether its modes coincide with earlier
three-top characteristic-three memory, and what basis-free convolution object
acts on the resulting extension.  Only after that classification should we
resume globalization or backreaction.

Reproduce with:

```text
python working/support_variable_valence_overlapping_cycle_heat_gate.py
```
