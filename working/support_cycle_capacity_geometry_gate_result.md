# Causal-cycle-capacity geometry gate

## Decision

**FAIL AS A STANDALONE GEOMETRY SELECTOR.** Finite causal-cycle capacity is a consistent support restriction, but it does not force a narrow or manifoldlike geometry class.

## Analytic obstruction

For every event number `n`:

- the antichain has no causal-past cycle closures, so `L=0`, ordering fraction `0`, height `1`, and width `n`;
- the chain has no causal-past cycle closures, so `L=0`, ordering fraction `1`, height `n`, and width `1`.

Thus even the strongest budget `B=0` retains both causal extremes. It cannot bound ordering density away from zero or one, cannot select a height/width scaling, and cannot by itself imply a finite dimension or extended spacetime.

This analytic counterexample made a large simulation unnecessary.

## Exact seven-event support census

There are `96428` naturally labelled seven-event causets. The capacity supports retain:

| B | retained | excluded | excluded fraction |
|---:|---:|---:|---:|
| 0 | 67277 | 29151 | 29151/96428 |
| 1 | 88475 | 7953 | 7953/96428 |
| 2 | 95026 | 1402 | 701/48214 |
| 3 | 96208 | 220 | 55/24107 |

The cost histogram is `{0: 67277, 1: 21198, 2: 6551, 3: 1182, 4: 197, 5: 21, 6: 2}`. The filter is nontrivial, but its measure-independent ranges remain:

| support | ordering fraction | height | width |
|---|---|---|---|
| all | `0..1` | `1..7` | `1..7` |
| B=0 | `0..1` | `1..7` | `1..7` |

They are identical on all three decisive observables.

## Counting-measure diagnostic only

Uniform natural-label counting gives the following exact means:

| observable | all | B=0 | B=1 | B=2 | B=3 |
|---|---:|---:|---:|---:|---:|
| relations | 8.886962293109885 | 7.984586114125184 | 8.596812658943204 | 8.826626396986088 | 8.876153750207884 |
| ordering fraction | 214238/506247 | 537179/1412817 | 760603/1857975 | 838759/1995546 | 853957/2020368 |
| height | 3.0918094329447876 | 2.948437058727351 | 3.059824809268155 | 3.0873866099804266 | 3.091333361051056 |
| width | 3.602698386360808 | 3.703791786197363 | 3.6271037016106247 | 3.6066550207311683 | 3.603328205554632 |
| Hasse edges | 6.494389596382794 | 6.071941376696345 | 6.325990392766318 | 6.453423273630375 | 6.486040661899218 |

The support filter changes these means, but C53 supplied no probability law. Uniform natural-label counting weights an unlabelled causet by its number of natural labellings, so these shifts are diagnostics, not physical predictions.

## Consequence

The candidate survives as a mathematically consistent resource constraint but fails the reason we introduced it: by itself it does not narrow causal geometry enough to point toward spacetime. Making it predictive would require a separate branch measure or another constraint, returning us to the unselected input problem.

We should therefore **not promote finite cycle capacity into the core programme**. Its useful residue is D51's normal-form lesson: genuine diagonal backreaction requires a non-scalar geometry effect, state/resource kernel, or boundary condition. The particular C53 resource is a worked counterexample showing that consistency and nontrivial support are still far weaker than geometric selection.
