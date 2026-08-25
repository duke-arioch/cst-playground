# Exact state-potential reconstruction of the H2 response

## Decision

The normalized quadratic archive response is an exact coboundary on the full
canonical joint-archive growth graph through parent stage 8.

For

```text
q_e(t) = 1 + f_e t + g_e t^2,
Z_C(t) = sum_e p(e|C) q_e(t),
r_e(t) = q_e(t) / Z_C(t),
```

there is a state potential `Phi_C(t)` such that

```text
r_(C -> C')(t) = Phi_C'(t) / Phi_C(t)
```

for every tested edge. This holds as an exact rational identity, not only to a
fixed perturbative order.

## Global quotient audit

```text
canonical joint states                    30,458
transition edges                         118,927
independent incoming-path collisions      88,470
first-log conflicts                            0
second-log conflicts                           0
full rational conflicts                        0
joint-quotient normalization conflicts         0.
```

State counts are

```text
stage 4       1
stage 5       5
stage 6      32
stage 7     243
stage 8   2,315
stage 9  27,862.
```

Thus the local diamond identities integrate globally after quotienting natural
label order and exchange of the two archive completion records. The result is
not an artifact of a labeled growth graph.

## Logarithmic coefficients

Writing `log Phi_C(t)` through second order, the edge increments are

```text
Delta L1 = f_e - mean_C(f),

Delta L2 = [g_e - f_e^2/2]
           - [mean_C(g) - mean_C(f)^2/2].
```

Both integrate without conflict. For the selected exact solution the state
potentials are sparse and have small value alphabets:

```text
distinct L1 values                     13
distinct L2 values                     17
states with nonzero L1                561
states with nonzero L2                586
maximum stored numerator degree         4
maximum stored denominator degree       0.
```

The last line means the selected normalization gauge leaves no accumulated
nontrivial denominator on the reconstructed state potential.

## Compression gate

Integrability is not automatically explanation. The reconstructed `L1` and
`L2` values were fitted exactly against three symmetric state-feature models:

```text
archive population linear                 6 parameters
causal-state linear                      16 parameters
causal plus population quadratic         26 parameters.
```

All three fail for both `L1` and `L2`, beginning at state equation 156. The
residuals are `1` for `L1` and `-1/2` for `L2`. Therefore the coboundary exists,
but none of these static state summaries compresses it.

## Interpretation

The event-sourcing direction passes its integrability gate and fails its first
static-compression gate. Exact microscopic consistency can be retained by
carrying state; it need not be weakened. What remains unknown is the minimal
state interface.

The follow-up finite-state gate succeeds.  The pair `(L1,L2)` together with
only four scalar reads—`f`, intrinsic read-core size, the new-region Hasse-edge
count and the joint-reader count—determines both `g` and the next potential pair with zero
conflicts on 65,461 distinct marked transitions.  Exhaustive ablation finds no
successful input with fewer than four features.  The selected interface has 84
observed input symbols and only 142 realized state/input rows, replacing the
15,934-class microscopic lookup by compact consistency metadata.

There are 24 potential-pair levels in the parent/child union, but only nine
have observed outgoing transitions.  Partial minimization therefore gives ten
blocks by merging 15 stage-9 child-only levels.  That merge is a horizon effect,
not yet an all-depth memory bound.  The next gate is a frozen-table stage-9
persistence test.  The later stationary-alphabet gate finds that no
preregistered bounded reduction passes, but a post-hoc signed-Z6 current code
plus three bounded incidence sectors reproduces the whole ledger.  It now
requires independent next-horizon validation and first-order closure for `f`.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Exact graph integration was used. |
| Observable well-defined | CLEAN | The normalized physical transition ratio was integrated. |
| Smuggled assumptions | FLAGGED | The three state-feature vocabularies are explicit model choices. |
| Algorithm artifact | CLEAN | All canonical incoming paths were compared. |
| Effect size | CLEAN | Every path identity is exact. |
| Simplest alternative | CLEAN | Integrability and compression were reported separately. |
| Falsifiability | CLEAN | Any quotient or path conflict would reject the coboundary claim. |
