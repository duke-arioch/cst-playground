# Conditional oriented-doublet frame/Weyl bridge gate

## Verdict

**THE ORIENTED DOUBLET PRODUCES A REAL, REFLECTION-COVARIANT FRAME/WEYL
INTERACTION, BUT IT DOES NOT EXTEND THE CERTIFIED TYPE-III SUPPORT
ASSOCIATOR TO A BRAIDED GROWTH FUNCTOR.**

This is a split result, not a failed construction.  Adding the explicit bridge

```text
M(a)=diag(omega^a C^a, omega^-a C^-a)
```

does three things that the previous external product could not do:

1. it moves the three cap effects in opposite cyclic directions in the two
   orientation sectors;
2. antiunitary reflection exchanges the sectors exactly; and
3. the action remains observable after orientation averaging.

The bridge is conditional data: bare CST does not identify support orientation
with the cyclic order of a three-cap observer frame.

## Exact finite audit

The six-dimensional doublet carrier was checked over every one of the
`27^3=19,683` label triples entering each quasi-monoidal hexagon.

| check | maximum residual / effect size | result |
|---|---:|---:|
| unitarity | `6.67e-16` | PASS |
| antiunitary reflection covariance | `8.46e-16` | PASS |
| opposite cap-effect covariance | `9.99e-16` | PASS |
| ordinary first hexagon | `7.02e-16` | PASS |
| ordinary second hexagon | `7.02e-16` | PASS |
| conjugate-sector pentagons | `0` | PASS |
| cap/bridge commutator norm | `0.734846923` | nonfactorizing |
| orientation-averaged effect change | `0.728115295` | survives averaging |
| type-III first mixed hexagon | `sqrt(3)` | OBSTRUCTED |
| type-III second mixed hexagon | `sqrt(3)` | OBSTRUCTED |

The two associator sectors have alternating-tricharacter exponents `1` and
`2`.  Reflection therefore conjugates the obstruction; it does not cancel it.
Equivalently, orientation doubling repairs the earlier reflection failure but
leaves an order-one coherence defect in both blocks.

All eight classification gates pass because the last gate asks that this
obstruction be detected, not that it be hidden.

## What this rules out

It rules out the simplest commuting cyclic realization in which the existing
Weyl exchange is promoted directly to a braiding of the oriented frame carrier
while retaining the certified nontrivial support associator.

It does **not** rule out every interacting completion.  In particular, it does
not classify nonabelian matrix-valued enlargements, nor does it require the
observer frame to be braided with the history category at all.

## Narrowed next move

The structurally natural next gate is a **module-action gate**.  Treat the
completed-cap observer/archive as a module for append-like decorated histories
and test the module pentagon (or pseudonatural action square), rather than
demanding a symmetric braid between observer and history objects.  That keeps
the successful nonfactorizing action while asking for the coherence actually
needed by an append-only process.  If the module pentagon also has the same
type-III defect, a larger carrier or a compensating module associator is then
genuinely required.

## Scope and premortem conclusion

The identification of orientation with cyclic cap order was declared before
the test.  Reflection, physical effect motion, ordinary bicharacter coherence,
and associator coherence were measured separately.  The obstruction is exact
and order one, not a finite-scan near miss or gauge convention.

Reproduction:

```text
python working/support_oriented_doublet_frame_weyl_bridge_gate.py
```

