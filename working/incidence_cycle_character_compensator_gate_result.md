# Incidence-cycle character compensator

## The construction works algebraically

The orientation-coherence operator `|+><-|` carries the nontrivial exchange
character

```text
chi(g,h)=omega^(p_g f_h-p_h f_g).
```

The existing `Z3` cycle-holonomy qutrit supplies the inverse character. If
`X_cycle,Z_cycle` are its Weyl shift and clock, then an exchange acts by

```text
Z_cycle^s,   s=p_g f_h-p_h f_g,
```

and `X_cycle` transforms by `chi^-1`. Therefore

```text
A = |+><-| tensor X_cycle
  + |-><+| tensor X_cycle^dagger
```

is invariant. This is representation matching, not an assigned cancellation
phase: the alternating form was previously classified from the causal support
representation and is unique up to the two conjugate orientations retained in
the doublet.

The exact gate gives

```text
bare orientation residual             1.7320508
compensated exchange residual          1.29e-15
combined hexagon residual              1.92e-15
combined braid residual                1.57e-16
antiunitary J residual                 0
disjoint-support control               0.
```

The compensator is an involution with eigenvalues `(-1,-1,-1,+1,+1,+1)`.
Consequently

```text
E_pm(eta)=(I +/- eta A)/2
```

is a positive complete two-outcome effect family for `|eta|<=1`. At
`|eta|=1` the effects are complementary rank-three projectors. Thus a new
“fundamental reads are sharp” postulate would select the endpoint up to outcome
exchange, but current CST/Bell/sewing data do not themselves select `eta`.

## The causal-stage obstruction

The compensator requires an actual `H1` cycle register. The exact decorated
growth census is

| stage | states | states with `H1>0` | maximum `dim H1` |
|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 |
| 2 | 10 | 0 | 0 |
| 3 | 181 | 0 | 0 |
| 4 | 4,912 | 630 | 1 |

Among the 14,788 raw decorated stage-3-to-4 births, 7,290 create the first
cycle. No earlier birth has a pre-existing or newly completed cycle register.

Therefore the compensator cannot alter the exact horizon-2-to-3 stationarity
obstruction: that test lives entirely on acyclic causets. Making it act earlier
would require preallocating an unsupported register or reading future closure,
which would violate the locality premise being tested.

## Verdict

```text
incidence supplies the inverse exchange character  YES
nontrivial invariant coherent effect               YES
positivity, J, hexagon and braid                    PASS
continuous eta selected                            NO
sharp endpoint conditionally canonical             YES, AS NEW POSTULATE
first activation stage                             4
repair of acyclic horizon-three obstruction        NO
complete fundamental growth dynamics               NOT YET.
```

This is the first local algebraic construction in the recent tensor line that
retains orientation coherence without a cosmological phase frame. It is a real
advance, but not yet a full model. A full affine register-aware Bell census on
cycle-creating births remains required, as does a state/update law capable of
generating the needed orientation-cycle coherence.

## Interpretation of the small-horizon failure

There are now two honest possibilities:

1. Exact stationarity from horizons two and three is fundamental. Then a
   separate acyclic precursor mechanism is still required, and the cycle
   compensator can only be a later topological sector.
2. The cycle mechanism is fundamental but activates only when topology first
   exists. Then early finite causets are boundary transients, and the correct
   next test is stage-four-and-beyond blocking rather than exact stationarity
   from the one-event seed.

The present results do not justify choosing between these interpretations.

Reproduce with:

```text
python working/incidence_cycle_character_compensator_gate.py
```

