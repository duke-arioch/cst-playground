# The neutral decorated sector closes the finite-register repair

## Decision

The actual `Z3 x Z3` incidence/homology lift does not repair the 60 residual
stage-9 conflicts. The obstruction is analytic: the existing growth law
allows the identity decoration on every newborn Hasse edge, so every causal
history has an all-zero decorated lift. In that lift every present conserved
decoration value is trivial.

The machine gate verifies the counterexample on every residual diamond:

```text
residual conflicts                              60
two-birth paths                                120
decorated birth events                         240
identity-decoration events with weight 1       240
neutral cokernel syndromes                     240
neutral cycle-character values                 240
second births omitting the intermediate        120
same final causet under newborn exchange         60.
```

Thus every one of the 60 undecorated contradictions embeds unchanged in a
legal, nonzero-amplitude sector of the decorated theory. A separator for the
full reachable theory must work in that sector too. No function only of the
present incidence charge, cokernel class, or homology character can do so.

## Why nonzero sectors need not be scanned

This is an exact counterexample, not a statistical failure or an incomplete
search. Nonzero decorations may distinguish some histories, but universal
stationary dynamics must also be defined on the reachable neutral histories.
One unresolved neutral sector is sufficient to reject the proposed register.

The boring alternative explanation wins: a conserved group-valued record can
carry information only when a nontrivial group increment occurred. It cannot
encode causal provenance on the identity branch.

## Scope

This closes the attempted all-depth repair of the frozen stage-8 transducer by
the **present finite incidence/homology values**. It does not undo the broader
decorated-CST escape from the Surya–Sorkin assumptions. Growing supports,
conditioned quantum fibers and non-scalar retained records still lie outside
the fixed-support scalar no-go. What fails here is the stronger claim that the
specific four-field/potential interface can be made stationary merely by
adjoining its current conserved group value.

Three logical alternatives remain, all requiring a change of architecture:

1. exclude identity edge labels or impose an affine background flux;
2. add a genuine causal-provenance record that changes even on identity
   operations;
3. abandon fixed finite-register stationarity in favor of the previously
   supported growing/fibered quantum archive.

The first two add new physics and require fresh Bell-causality, covariance and
sewing tests. Excluding the identity is especially unnatural because it is not
closed under group composition. The third is the conservative conclusion from
the current evidence.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | The all-zero sector is an exact counterexample. |
| Observable well-defined | CLEAN | Vertex incidence, cokernel syndrome and cycle characters are gauge-invariant and all trivial. |
| Smuggled assumptions | CLEAN | The identity label and its weight are part of the existing growth rule. |
| Physical vs algorithmic | CLEAN | Both birth orders and the raw final-causet exchange were checked. |
| Effect size | CLEAN | The obstruction occurs on all 60 conflicts and all 240 tested births. |
| Simplest alternative | DECISIVE | The trivial reachable decoration sector explains the failure. |
| Falsifiability | TRIGGERED | No conflict path lacked a legal unit-weight zero lift. |

