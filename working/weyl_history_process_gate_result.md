# Timelike Weyl writes do not yet make geometry histories quantum

## Verdict

The naive history-level Weyl process fails in its coherent form.  Its honest
orthogonal-instrument form is consistent and strongly positive, but gives a
classical geometry history measure.

This is an exact structural result, not a failed parameter scan.

## Proposed write rule

The operator-first gate supplied a canonical response vector `r_e` for every
birth.  The minimal history proposal assigns the unitary Weyl write

```text
U_e = W(alpha r_e)
```

and composes these writes in causal order.

Two realizations were kept separate.

## 1. Coherent branches fail cylinder consistency

With positive scalar baseline weights `p_e`, coherent amplitude refinement
would require

```text
A_e = p_e U_e,
sum_e A_e = I.
```

But the identity is an extreme point of the unit ball.  If `p_e>0`,
`sum p_e=1`, and every `U_e` is unitary, then

```text
sum_e p_e U_e = I
```

forces every contributing `U_e` to equal `I`.  Therefore positive-weight
unitary writes cannot give a nontrivial coherent partition of the parent
amplitude.

The actual causal-response vectors are emphatically nontrivial.  For the seven
`K2,2` births their span has rank four.  Under the uniform baseline their means
are

```text
interval: (-(3k+2)/7, -(3k+2)/7, -2/7, -2/7),
path:     (-(4mu+5)/7, -(4mu+5)/7, -2/7, -2/7).
```

Thus the uncentered construction already fails at first order in `alpha`.
Centering removes that derivative but does not evade the unitary extreme-point
theorem.  The exact centered response variances are

```text
interval: 8(3k^2 - 3k + 5)/49,
path:     4(13mu^2 + 8mu + 10)/49,
```

both strictly positive for every real parameter.

## 2. Orthogonal geometry outcomes classicalize the history

The standard instrument construction

```text
K_e = sqrt(p_e) |e> U_e
```

does satisfy

```text
sum_e K_e^* K_e = I
```

and is strongly positive.  But the outcome records `|e>` are orthogonal, so

```text
D(e,f) = 0  for e != f.
```

The geometry history is therefore classical.  The internal field state can
remain quantum, but with state-independent baseline growth effects the
timelike Weyl phase does not change geometry probabilities.

This is precisely the durable-record classicalization mechanism found earlier,
now derived for the causal-response writes rather than postulated archives.

## Why the timelike phase is not yet observable

Every two natural labelings of the same final causet are related by swaps of
adjacent incomparable births.  The operator-first gate proved that those
writes commute exactly.  Consequently all labelings of a fixed full causet
produce the same ordered Weyl operator.

Timelike-related births do not have a reversed legal history: their ordering
is fixed by the partial order.  Their noncommutative phase is real algebraic
structure, but at full-geometry resolution there is no alternative same-endpoint
path against which it can interfere.

So the previous positive result survives, but its interpretation narrows:

```text
timelike noncommutativity exists,
timelike relative geometry-history phase does not yet exist.
```

## Gate ledger

| Requirement | Coherent branches | Orthogonal instrument |
|---|---:|---:|
| Nontrivial Weyl writes | PASS | PASS |
| Cylinder consistency | **FAIL** | PASS |
| Strong positivity | representable, but moot | PASS |
| Geometry off-diagonal interference | possible only after inconsistent sum | **ZERO** |
| Timelike phase changes geometry | NO | NO |

## Premortem outcome

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Convexity decides the coherent proposal without simulation. |
| Observable well-defined | FLAG | Different bulk geometries lack a shared physical comparison space. |
| Smuggled assumptions | FLAG | Identifying branch Hilbert spaces would be new interface structure. |
| Physical vs algorithmic | CLEAN | Natural-label swaps were quotiented covariantly. |
| Effect size | CLEAN | The obstruction is exact; response variance never vanishes. |
| Simplest alternative | DECISIVE | Orthogonal records produce classical stochastic geometry with quantum internal matter. |
| Falsifiability | CLEAN | A nontrivial positive convex unitary partition of identity would reverse the no-go. |

## The missing ingredient is now precise

Distinct **full** causets should not necessarily be the final observable
outcomes.  Quantum interference can occur if different bulk growth histories
map to the same physical boundary/interface state.  That interface supplies a
common algebra in which their chronological Weyl products can be compared.

This brings the argument back to the original decorated-growth escape in a
more disciplined form:

```text
growing bulk causets
    -> rectangular maps to a shared boundary/interface fiber
    -> chronological Weyl writes within that fiber
    -> interference between bulk-distinct, interface-equivalent histories.
```

The next minimal gate should therefore:

1. identify the smallest pair of bulk-distinct histories already present in
   the project that share a certified physical interface;
2. transport their operator-first Weyl products to that common interface;
3. test whether the relative timelike phase is nonzero and invariant under
   natural relabelling;
4. form the two-history Gram/decoherence matrix and verify positivity;
5. test interface cylinder consistency and Bell causality.

If no such canonical interface comparison exists, the honest endpoint of this
route is classical CST geometry carrying quantum fields.  If it exists and the
off-diagonal survives, it is the first genuine quantum-geometry history in
this programme.

Machine-readable output: `weyl_history_process_gate.json`.
Implementation: `weyl_history_process_gate.py`.
