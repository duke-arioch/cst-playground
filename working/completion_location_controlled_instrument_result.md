# Completion-location controlled geometry instrument

## Question

Does keeping the cycle-completion location as a separate public causal record
turn the abstract compensated cycle observable `A` into an actual, positive,
complete and causally covariant geometry instrument?

## Construction

For a geometric precursor support `S` and public completion location `c`, use

```text
F_{S|c} = p_S I + epsilon g_[S] R(c,S) A.
```

Here `R(c,S)` is the census-derived statement that support `S` can read the
cycle completed at `c`, and `g_[S]` is constant on actual causet-automorphism
orbits. Completeness requires

```text
sum_S g_[S] R(c,S) = 0
```

for every completion location. The kernel of this read-incidence matrix is
computed before choosing any amplitude or baseline. A uniform `p_S` is then
used only as a transparent positivity control, and the corresponding Lüders
operators are constructed from the positive square roots of the effects.

## Exact support directions

Both cyclic four-event parents have read-incidence rank one and nullity one.
The unique orbit-symmetric direction, up to scale and sign, is `(0,0,0,+1,-1)`.

| parent | readable support receiving `+A` | support receiving `-A` | positivity bound for uniform control |
|---|---|---|---:|
| two-level `K2,2` (mask 204) | location-matched partial top: ideal 7 or 11 | full parent: ideal 15 | `1/7` |
| `1-2-1` diamond (mask 2190) | three-event precursor: ideal 7 | full parent: ideal 15 | `1/6` |

For `K2,2`, the public location selects ideal 7 or ideal 11. The construction
does not identify or coherently mix those two history records. For the diamond
there is only one completion location.

## Gate results

```text
maximum effect-completeness residual       2.22e-16
maximum Lueders-completeness residual      3.33e-16
maximum unread-archive A leakage           0
maximum automorphism-covariance residual   0
endpoint probability range, K2,2           2/7
endpoint probability range, diamond        1/3
```

All effects remain positive throughout the allowed amplitude interval. At the
positivity endpoint one eigenvalue reaches zero, while the response is order
one relative to the uniform control. Setting `epsilon=0` exactly recovers the
previous dynamically inert complete-port model.

## Decision

This is the first actual support-indexed realization of compensated-cycle
backreaction in the census. Complete-port inertness is therefore **not** forced
once the physical completion location is retained. The geometry can respond to
`A` without touching an unread cycle archive and without violating the actual
parent automorphisms.

It is an existence and classification result, not yet a fundamental growth
law. The causal/read structure fixes the one-dimensional direction, but does
not select:

- the magnitude `|epsilon|`;
- its overall sign;
- the scalar baseline probabilities `p_S`.

The construction is also block diagonal in the public location record. It
therefore gives history-conditioned access, not a measurement of coherence
between alternative completion histories.

## Premortem ledger

| risk | result |
|---|---|
| fit manufactured the direction | clean: nullspace solved before amplitudes |
| graph topology confused with causal data | clean: location, orientation and cycle registers remain separate |
| uniform baseline smuggled in as dynamics | controlled: used only for positivity; selection remains explicitly open |
| labeling artifact | clean: exact covariance under all actual parent automorphisms |
| tiny numerical effect | clean: endpoint response is order one |
| simpler inert explanation | retained as the exact `epsilon=0` control |

## Next gate

Compose these two derived support directions across successive births and
coarse-grain the public records. The question is whether blocking sends the
amplitude to zero, fixes a nonzero endpoint/fixed point, or generates further
read-incidence directions. A continuum of surviving amplitudes would mean that
locality and covariance classify the coupling but do not select the dynamics;
an action principle, state/boundary condition, or additional continuum demand
would then be genuinely necessary.

Machine-readable output:
`completion_location_controlled_instrument.json`.
