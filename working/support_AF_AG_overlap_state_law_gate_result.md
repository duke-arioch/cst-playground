# Shared-record overlap: state data versus append law

## Verdict

**The two-patch overlap does not select x, but it supplies the first observable
that distinguishes arbitrary boundary-state data from repeated use of the
local Markov append kernel.**

Glue `A+F` and `A+G` along `A`, with `Pr(A=F)=Pr(A=G)=x`, and measure

```text
y = Pr(F=G)
z = Pr(A=F=G).
```

A general positive state invariant under common label permutations and
`F<->G` permits

```text
max(0, 2x-1) <= y <= 1.
```

At fixed interior `x`, this extension space has affine dimension
`2`.  Repeated use of the
same local kernel is sharper: conditional independence of `F` and `G` given
`A` predicts both

```text
y_M(x) = x^2 + (1-x)^2/2.
z_M(x) = x^2.
```

| x | general allowed y | Markov y | Markov z | I(F:G given A) | root/order residual |
|---:|---:|---:|---:|---:|---:|
| 0.000000 | [0.000000, 1.000000] | 0.500000 | 0.000000 | 0.000e+00 | 0.00e+00 |
| 0.200000 | [0.000000, 1.000000] | 0.360000 | 0.040000 | 0.000e+00 | 0.00e+00 |
| 0.333333 | [0.000000, 1.000000] | 0.333333 | 0.111111 | 3.290e-17 | 0.00e+00 |
| 0.500000 | [0.000000, 1.000000] | 0.375000 | 0.250000 | 0.000e+00 | 0.00e+00 |
| 0.800000 | [0.600000, 1.000000] | 0.660000 | 0.640000 | 0.000e+00 | 0.00e+00 |
| 1.000000 | [1.000000, 1.000000] | 1.000000 | 1.000000 | 0.000e+00 | 0.00e+00 |

All 27 triples, six common label permutations, leaf exchange, both leaf
append orders, and all three tree roots are exhausted.  The maximum root/order
defect is `0.000e+00`.  The Markov state is the
unique maximum-entropy extension of the two specified pair marginals.

## Exact state polytope

There are four symmetry orbits:

```text
all equal                         size 3
F=G distinct from A               size 6
exactly one of F,G equals A       size 12
all distinct                      size 6
```

For their total masses `(p0,p1,p2,p3)`, the constraints are

```text
p2 = 2(x-p0)
p3 = 1-2x+p0-p1
y  = p0+p1
```

At `x=1/2`, a general global state permits every `0<=y<=1`; the reusable
kernel predicts `(y,z)=(3/8,1/4)`.  This is an order-one, observable
distinction.

## What is and is not selected

The overlap tree does not constrain `x`.  Instead it makes the Markov-law
reading falsifiable and, within this symmetric family, completely testable:

```text
I(F:G | A)=0  iff  y=y_M(x) and z=z_M(x).
```

A mismatch in `y` alone falsifies the reusable kernel, but agreement in `y`
alone does not confirm it.  The explicit same-`y` control in the machine
record has positive conditional mutual information; `z` removes that
remaining ambiguity.

Only after adding a genuine third overlap `F+G` *and* requiring the same
tree-Markov factorization in every rooting does one obtain

```text
y_M(x)=x  =>  x=1/3 or x=1.
```

That two-point result is not attributed to the present two-patch geometry.
Equal pair marginals without the factorization premise still allow every `x`.

## Consequence

```text
tree of relational patches     -> continuous x survives
cycle + reusable Markov law    -> candidate fixed points x=1/3 or x=1
general global boundary state  -> extra multipartite correlation remains
```

The next CST task is geometric: construct a legal three-patch causal carrier
and determine whether its overlap nerve really contains the cycle.  The cycle
must not be imposed merely because it selects a pleasing answer.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Four orbit masses solve the positive extension problem exactly. |
| Observable well-defined | CLEAN | `x` and `y` are relational equality probabilities. |
| Smuggled assumptions | CAUGHT | Conditional independence defines the reusable-law hypothesis; triangle closure is not assigned to two patches. |
| Physical vs algorithmic | CLEAN | All states, symmetries, append orders, and roots are exhausted. |
| Effect size | CLEAN | At `x=1/2`, the allowed `y` interval has width one. |
| Simplest alternative | CLEAN | The selected point is the ordinary maximum-entropy Markov extension. |
| Falsifiability | CLEAN | Either `y` or `z` away from its Markov value rejects the memoryless reusable kernel. |

Reproduction:

```text
python working/support_AF_AG_overlap_state_law_gate.py
```
