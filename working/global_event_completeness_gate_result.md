# Global event-completeness gate

## Question

Can the raw decorated-CST amplitudes become a trace-preserving quantum growth
law simply by summing over **all** legal competing births, with a single
stage-dependent normalization inherited from a CSG Markov sum?

## Result

No. The gate fails already on the fixed two-event chain.

For the nine reachable chain charges `(q,q)`, the exact all-event completeness
operator is diagonal, but it is not a scalar:

```text
neutral q=0                 3.3238705831
eight nonneutral q          4.8149321481
best scalar residual        1.3253880578
off-diagonal residual       0
```

Thus this is not an interference or event-label collision artifact. The total
outgoing squared amplitude itself depends on the internal charge sector.

The state dependence grows rather than disappears:

```text
stage 1 outgoing-strength range     0
stage 2 outgoing-strength range     1.4910615650
stage 3 outgoing-strength range     9.6025751819
```

## Analytic obstruction to a geometry-only repair

On the chain, nonnegative charge-independent CSG coefficients give

```text
a_empty + (a_left + a_full) Z(q),

Z(0)       = 1.1619352916,
Z(q != 0)  = 1.9074660741.
```

Because the two values of `Z` differ, this can be charge independent only if
`a_left+a_full=0`. Positivity then forces both marked linked-birth families to
have zero weight. A positive geometry-only reweighting therefore cannot repair
completeness while retaining the decorated interaction.

## Sewing control

The raw shared-parent `V` square still commutes to `1.39e-17`. Normalizing each
intermediate state by its **total strength over every legal next birth** breaks
the same square:

```text
normalized amplitude defect     8.9770373e-3
normalized probability defect   8.7230855e-4
```

The worst witness orders marks `(0,0)` and `(0,2)`. Its two intermediate chain
states have total strengths `3.3238705831` and `4.8149321481`. This isolates
the failure to normalization: the underlying amplitude cocycle remains exact.

## Meaning

The present `event_weight` is a covariant transfer amplitude, not an ordinary
stepwise Markov or CPTP instrument. Adding a rejection/no-event Kraus operator
would make it trace preserving, but would introduce a new clock outcome and its
rate by hand. The test deliberately did not make that addition.

The most economical surviving normalization is not another scalar. It is a
projectively consistent positive metric (a quantum Doob/harmonic transform)
satisfying schematically

```text
R_parent = sum_e A_e^dagger R_child(e) A_e.
```

If such metrics exist, the transformed maps

```text
Atilde_e = R_child(e)^(1/2) A_e R_parent^(-1/2)
```

are complete, while the intermediate metric factors telescope along histories.
That is exactly what local scalar normalization failed to do. The next gate is
therefore existence, positivity, and horizon consistency of this harmonic
metric—not further tuning of CSG coefficients.

## Decision

```text
all-event CSG-style completeness       FAIL
positive geometry-only repair          IMPOSSIBLE on the chain
raw decorated sewing                   PASS
globally normalized fine sewing        FAIL
external no-event clock inserted       NO
harmonic-metric completion             OPEN
```

Machine-readable results are in `global_event_completeness_gate.json`; the
reproducible test is `global_event_completeness_gate.py`.
