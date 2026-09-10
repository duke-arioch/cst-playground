# Context-first phase tower theorem

## Result

The support-first C61 instruments form an exact natural tower, but they are
not the previously studied C60 global coherent instrument.

All thirty support chains

```text
K_(2,6) -> K_(2,5) -> K_(2,4)
```

commute literally. Every six-branch face retains five four-support cells and
120 states; every cell read is exactly C58.

At five branches the two alternatives are:

| Instrument | Outcomes | Effect span | Generated algebra |
|---|---:|---:|---:|
| C60 global coherent phase read | 12 | 8 | 11 |
| context-first phase read | 35 | 20 | 25 |

Their full effect spaces intersect in only two dimensions. C60 has coherent
off-support blocks, whereas the context-first instrument contains each of the
five support projectors. Neither is a classical postprocessing of the other.

After applying support dephasing to C60, its image has effect span four and
generates D55's five-dimensional Abelian algebra. Forgetting the support label
of the context-first instrument gives the same four-dimensional span. This is
a common quotient created by conditional expectation, not equality of the
original instruments.

Thus support publication defines a coherent all-rank conditional family

```text
direct-sum_(four-supports T) C58(T),
```

agreeing with C58 at rank four and diverging from C60 at rank five. Tower
naturality proves consistency but does not select between global coherence
and context-first publication.

`D62 derived_contract`: C61 descends on all thirty chains and is inequivalent
to C60 already at rank five.

`C62 conditional_extension`: choosing support publication at every rank gives
the natural direct-sum family. The publication rule remains unselected.

Certificate: `support_context_first_phase_tower_gate.py` and its JSON/result.

