# Context-first phase tower gate result

## Verdict

**PASS WITH A FORK: the support-first instruments form a strict natural tower and agree with C58 at rank four, but at rank five they are not C60; adopting C61 therefore selects a different conditional instrument family rather than repairing only rank six**

The support-first construction descends literally through all thirty

```text
K_(2,6) -> K_(2,5) -> K_(2,4)
```

support chains. Every six-branch face retains five support cells and 120
states, and every local phase block is exactly C58.

At rank five, however, the two conditional instruments differ:

| Instrument | Outcomes | Effect span | Generated algebra |
|---|---:|---:|---:|
| C60 global coherent | 12 | 8 | 11 |
| support-first | 35 | 20 | 25 |

Their full effect spaces intersect in only 2 dimensions.
C60 has nonzero inter-support blocks, while the support-first instrument
contains the five individual support projectors; neither can be obtained from
the other by classical postprocessing.

Only after applying support dephasing to C60 does a four-dimensional effect
span appear that equals the result of forgetting the support label of the
context-first instrument; both then generate the same five-dimensional D55
algebra. That common quotient is created by the conditional expectation and
does not identify the full instruments.

Therefore C61 is a coherent all-rank choice, but it revises the conditional
phase instrument from rank five onward. Naturality does not select it over the
global coherent family.
