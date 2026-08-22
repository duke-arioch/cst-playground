# Combined charge-cycle Bell census

## Correction to the earlier Bell verdict

The exhaustive register inventory found a real error in the earlier T1 gate.
The legal second-top comparison was not vacuous, but it marginalized the wrong
outcome fibre. Holding the second global holonomy fixed is not equivalent to
holding the decorated newborn read fixed.

For current middle-charge differences `Q`, newborn read flux `R`, and the old
and new global theta holonomies, incidence bookkeeping gives exactly

```text
h_new = Q + R - h_old                 over Z3^2.
```

Bell causality must be tested on this anti-diagonal affine fibre.

## Exhaustive decorated census

For the clock character of `Z3 x Z3`, the scalar component contains 19,683
labelled configurations, 729 event-read classes, 27 spectator decompositions
per read, and nine distinct old/new holonomy pairs per read. The unused
character component has the same incidence census and factorizes. Consequently
the full-group audit covers exactly

```text
387,420,489 Z3xZ3 labelled configurations,
531,441 full read classes,
729 spectator decompositions per full read.
```

The affine relation has zero residual, and every matched read contains all nine
old `Z3^2` holonomies. The spectator set is genuinely register-adjacent and
maximally nontrivial.

## The old pure-newborn map fails

On the correct fibre, the charge-blind `M3 -> M9` embedding has

```text
local-frame residual       = 0.1335389,
Bell-effect non-scalarity  = 0.09072184,
effect operator-span rank  = 7.
```

A Bell-invisible spectator factor would have rank-one operator span. All nine
phase-frame pure initializations were tested in all 81 `(Q,R)` sectors. Every
sector lacks a passing initialization; no affine charge-dependent phase rule
exists. The failure is structural, not a phase convention or a tunable value
of `lambda`.

The earlier fixed-coordinate marginal identity remains mathematically true,
but its Bell interpretation is withdrawn.

## Minimal coherent repair

Initialize the newborn qutrit maximally entangled with a retained local shield:

```text
|Omega> = (|00>+|11>+|22>)/sqrt(3).
```

The enlarged birth is a pure isometry, while the newborn reduced state is
`I3/3`. On every affine read fibre this gives `F_(Q,R)=I3/9` with all-`lambda`
residual `4.16e-17`. No ancestral information is erased because the purifier
is retained, but an unread old cycle cannot affect the newborn Bell ratio.

## Revised verdict

> Cycle memory may drive growth only when its coherently transported
> representative belongs to the new event's register-aware causal read.
> Incomparable or unread interface memory must be carried identically and
> cannot enter the growth effect.

The original pure `M3 -> M9` global phase-frame birth violates this rule. The
purified retained-record architecture satisfies it exactly. The broader
decorated-CST escape survives, but Bell causality selects a more specific memory
architecture than we previously stated.

## Reproduction

```text
python working/combined_charge_cycle_bell_census.py
```

Machine-readable output is in `combined_charge_cycle_bell_census.json`.

