# Q_raw and append-composition gate for the A+F state coordinate

## Verdict

**Neither `Q_raw` face consistency nor the append-composition square fixes
the relational state coordinate (x=Pr(A=F)).**

They do something more precise:

```text
resolved Q_raw face:     preserves every x exactly
parent missing A or F:   forgets x
parent missing P,Q,R:    retains x
two append orders:       agree for every 0 <= x <= 1
```

Across the tested values `[0.0, 0.2, 0.3333333333333333, 0.7, 1.0]` and both uniform and
unequal positive missing-sector weights, all one-step and two-step
resolved-face residuals are below
`1.388e-17`; the reconstructed alignment
probability changes by at most `2.220e-16`.
The two causal append orders agree below
`0.000e+00` throughout the interval.

## Why the two kinds of face differ

The passing raw functor uses a *resolved newborn* domain.  Parent plus newborn
label is unitarily the same 72-state child carrier, so the correlation between
`A` and `F` is still present.  Normalized restriction of the coherent `Q_raw`
lift therefore returns the same internal density operator for every sector
subset.  This proves durability, not selection.

An ordinary parent-only marginal really deletes the missing tensor factor:

| missing record | status of x | trace distance between x=0 and x=1 parent marginals |
|---|---|---:|
| A | erased | 0.000000 |
| F | erased | 0.000000 |
| P | retained | 1.000000 |
| Q | retained | 1.000000 |
| R | retained | 1.000000 |

Thus an `A`-missing or `F`-missing parent contains no alignment correlation by
itself.  The correlation is supplied when the second full-top record is
appended.

## Complete covariant append square

Simultaneous relabeling of the three triangle labels and exchange `A<->F`
allow the stochastic kernel

\[
 P(F=f\mid A=a)=
 \begin{cases}
 x,&f=a,\\
 (1-x)/2,&f\ne a.
 \end{cases}
\]

Starting from uniform `A`, or starting from uniform `F` and applying the
reverse kernel, produces the same joint state:

\[
 P_x(a,f)=
 \begin{cases}
 x/3,&a=f,\\
 (1-x)/6,&a\ne f.
 \end{cases}
\]

The positive-cone amplitudes `sqrt(P_x)` also close the square for every `x`.
Hence order independence, covariance, positivity, and full-top exchange leave
the entire interval.  The special value `x=1/3` follows only after imposing
independent uniform newborn labels.  Independence is an additional dynamical
premise; it is not implied by `Q_raw` or register-aware locality.

## Interpretation

This gate does not promote `x` to a new bulk coupling.  It shows that the same
finite mathematics admits two readings:

1. `x` is a boundary-state correlation transported unchanged by resolved
   comparison; or
2. a universal conditional append kernel prepares that correlation whenever
   the second full top is born, making `x` a genuine law parameter.

The present one-carrier composition square cannot distinguish those readings.
Doing so requires reuse across overlapping `A+F` regions or scale extension,
where one already-prepared full-top record participates in more than one
alignment relation.  That is the first context in which a state assignment
and a repeatable coupling make different predictions.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | The conditional kernel and normalized-Q identities decide the interval analytically. |
| Observable well-defined | CLEAN | `x=Pr(A=F)` is a relational equality read invariant under common relabeling and top exchange. |
| Smuggled assumptions | CAUGHT | Independent newborns would force `x=1/3`; the gate reports this only as an extra premise. |
| Physical vs algorithmic | CLEAN | Every Q face, both routes to every three-sector face, and both append orders are exhausted. |
| Effect size | CLEAN | Endpoint parent marginals are either identical or trace distance one. |
| Simplest alternative | CLEAN | Q preservation is identified as resolved-label unitarity, not emergent state selection. |
| Falsifiability | CLEAN | Any face changing x or any append-order defect away from a special x would have constrained the interval. |

The caught assumption stops us from declaring `x=1/3` derived.

Reproduction:

```text
python working/support_AF_x_Q_growth_composition_gate.py
```
