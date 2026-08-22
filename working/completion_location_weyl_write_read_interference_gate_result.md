# Weyl write-loop / cylinder-read interference gate

## Question

Can two intrinsic incidence/archive writes be coherently composed in opposite
orders so that their Weyl exchange phase is later detected by the intrinsic
three-cylinder growth read?

## Premortem

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | The two write orders obey an exact central-factorization identity. |
| Observable well-defined | CLEAN | The decision observable is the complete cylinder marginal; order ports are retained as a labelled control. |
| Smuggled assumptions | CLEAN | No port is discarded, postselected or identified with a geometric child. |
| Physical vs artifact | CLEAN | All `81` ordered Weyl pairs are enumerated exactly. |
| Effect size | CLEAN | Order-port visibility and geometric redistribution are reported separately. |
| Simplest alternative | CLEAN | Central-phase factorization is the explicit null model. |
| Falsifiability | CLEAN | Any nonzero complete-port cylinder redistribution rejects the no-go. |

## Exact result

For two legal Weyl writes, let

```text
U = W_g W_h,
V = W_h W_g.
```

The certified projective representation gives

```text
U = chi(g,h) V,
```

where `chi` is the nontrivial alternating commutator character.  Hence for
every archive density matrix `rho`,

```text
U rho U^dagger = V rho V^dagger.
```

No later archive-only POVM can distinguish the two orders, regardless of
whether its effects commute.

Now coherently compare the orders using both balanced ports,

```text
L_+ = (U+V)/2,
L_- = (U-V)/2.
```

For every cylinder effect `E_s`,

```text
p(s,+) = |chi+1|^2 p(s)/4,
p(s,-) = |chi-1|^2 p(s)/4.
```

The order port sees the phase, but the joint distribution factorizes:

```text
p(s,port) = p(port) p(s).
```

Summing the complete ports returns the original cylinder law.  Conditioning
on either nonzero port also leaves the normalized cylinder distribution
unchanged.

## Machine audit

The calculation used all six scalar baselines, all `81` ordered Weyl-write
pairs and `19` qutrit states per baseline.  Both the noncommuting `M3`
triangle and the diagonal commuting control were tested with their actual
positive root-cylinder effects.

```text
                                         noncommuting M3      commuting control
maximum exact-identity residual              9.55e-16             9.55e-16
largest order-port probability shift          0.75                 0.75
complete-port cylinder redistribution        1.67e-16             2.22e-16
maximum port/cylinder correlation             1.67e-16             1.11e-16
```

The order-phase signal is order one, so this is not a small-effect failure.
It is confined exactly to the order factor.

## Verdict

```text
intrinsic projective write loop                 YES
coherent order-phase signal                     YES
phase detectable by later cylinder POVM         NO
complete-port geometric backreaction            NO
commuting control excluded                      NO
```

Discarding or postselecting an order port would change total weights, as would
declaring a port to be a particular geometric child or adding a joint
order/archive effect.  None of those operations is supplied by the current
CST cylinders, so each would be new dynamical data.

This closes the bare central-loop route.  The already classified decorated
diamond decoherence kernel remains importantly different: its order overlap
`z(g)` varies with the conserved final interface and redistributes interface
sectors while preserving total normalization.  The next possible bridge is
therefore not another Weyl commutator experiment.  It is to ask whether that
parameter-free interface redistribution has a canonical, Bell-local action on
the three future cylinder effects without introducing an arbitrary map from
interface labels to qutrit states.

Machine artifact:
`completion_location_weyl_write_read_interference_gate.json`.

