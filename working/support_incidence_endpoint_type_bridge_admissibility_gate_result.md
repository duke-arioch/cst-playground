# Incidence-to-endpoint-type bridge admissibility gate

## Verdict

NO CURRENT CANDIDATE COMPLETES THE BRIDGE. A CANONICAL SURJECTIVE THREE-STATE READ OF ONE F3^2 FLUX IS SYMMETRY-OBSTRUCTED. THE FULL NINE-STATE BIRTH FLUX IS THE BEST CANDIDATE: LOCAL, COVARIANT AND UNIFORM ON NONEMPTY HAAR STARS; BUT ITS ALL-BIRTH STATIONARY STATE AND ALL-GEOMETRY SUPPORT CLOSURE ARE NOT DERIVED.

This is a classification outside the programme passport. No endpoint
type, state or kernel is added to the model.

## Exact new result

The full birth-star flux

```text
t = sum_e g_e in F3^2
```

is covariant under both `GL(2,3)` and `SL(2,3)`, and an equality/difference
kernel on its nine values is invariant. Both groups have only two orbits
on a single flux vector: `{0}` and the eight nonzero vectors. Consequently
there are only nine invariant scalar maps to `F3`, none surjective, and
there is no nonzero invariant linear covector. Exhausting all `3^9`
colorings gives no surjective three-state quotient even when the three
colors are allowed to transform by an induced permutation action. A
canonical three-state compression of one full incidence flux therefore
does not exist without additional frame data.

For `m>=1` Haar edge marks, every flux has exactly `9^(m-1)` preimages;
the vector type is exactly uniform. At `m=0`, only `t=0` exists. Thus
the attractive nine-state candidate has a canonical nonempty-star law
but not the all-birth full-support state assumed by D41.

| star edges m | distinct fiber counts | full support |
|---:|---:|---:|
| 0 | `[0, 1]` | `False` |
| 1 | `[1]` | `True` |
| 2 | `[9]` | `True` |
| 3 | `[81]` | `True` |
| 4 | `[729]` | `True` |

## Candidate classification

| candidate | canonicality | durability | newborn state | support | verdict |
|---|---|---|---|---|---|
| current unsigned vertex charge | PASS as an F3^2-valued covariant | FAIL for D41 | FAIL | not reached | **REJECT as immutable endpoint type** |
| scalar projection ell(q) in F3 | FAIL | can be stored, but choice persists | unselected | not reached | **REJECT as canonical three-state bridge** |
| named scalar birth-provenance trit | PASS on certified scalar charts | PASS on certified tower | Haar only before geometry conditioning | FAIL on fixed peer tower | **FINITE CONDITIONAL ONLY** |
| full vector birth flux t=sum_i g_i in F3^2 | PASS covariantly; equality kernel is invariant | PASS if the birth read is archived | FAIL under current all-context evidence | OPEN beyond finite junctions | **BEST CURRENT CANDIDATE, NOT ADMISSIBLE YET** |
| common Hilbert qutrit retract | PASS only after counting/Hilbert linearization | boundary-sector object, not event-local type | filling state unselected | fixed support only | **RETAIN AS BOUNDARY CARRIER, REJECT AS D41 TYPE** |
| fixed qutrit CP encoding of charge | public alphabets match only | not reached | FAIL | not reached | **RULED OUT FOR THE TESTED INSTRUMENT** |
| full archive-dependent geometry kernel | potentially PASS | archive is durable | not a fixed finite D41 alphabet | OPEN | **OPEN ALTERNATIVE OUTSIDE PRESENT D41 THEOREM** |

## Why the nine-state candidate is not promoted

It clears more structural gates than the primitive three-state read:
no covector is chosen, its equality kernel respects the full basis
symmetry, and its nonempty Haar-star fibers are uniform. It still
fails two load-bearing requirements of the existing D41 theorem:

1. the empty precursor cannot generate a full-support flux state;
2. the actual decorated chain kernel supplies nine distinct
   context-dependent mark profiles (TV diameter `0.336377`),
   rather than one iid newborn state `mu`.

In addition, the fixed peer tower is not closed under nonconstant
backreaction, and the finite linked/peer repair still takes endpoint
types as declared inputs. Using the nine-state flux today would
therefore require a new state law and an all-geometry provenance
functor. Those are precisely the missing physics, not technicalities.

## Consequence

The current three-state D41 geometry results cannot be attributed to
incidence conservation. The most canonical incidence-derived candidate
is instead nine-state and Haar only in restricted nonempty-star
contexts. We should keep D41 as an abstract existence theorem and
treat the nine-state birth flux as a priced bridge candidate—not tune
its geometry until its state and support laws are derived.

## Premortem

| check | status | note |
|---|---|---|
| 1. Analytical test first | `CLEAN` | Group orbits, covectors and star fibers are enumerated exactly before any growth experiment. |
| 2. Observable well-defined | `CLEAN` | The candidate is a covariant archived birth-star flux; only invariant kernels, not coordinate values, are treated as physical. |
| 3. Smuggled assumptions | `CLEAN` | Storing the flux, choosing a state, and extending finite junctions are separately priced; none is promoted. |
| 4. Physical vs artifact | `CLEAN` | All new results are finite-group and counting identities independent of simulation order or seed. |
| 5. Effect size | `CLEAN` | No geometry effect is claimed for the nine-state candidate before a licensed law exists. |
| 6. Simplest alternative | `CLEAN` | The scalar trit is tested against the boring explanation that it is merely a chosen covector; that explanation wins. |
| 7. Falsifiability | `CLEAN` | Failure of stationary full support or all-branch closure blocks promotion; an all-causet closed functor would overturn the conditional verdict. |

## Reproduction

```text
python working/support_incidence_endpoint_type_bridge_admissibility_gate.py
```
