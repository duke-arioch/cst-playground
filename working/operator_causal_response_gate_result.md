# Quantum structure is timelike, while growth diamonds remain commutative

## Result

The operator-first gate passes and identifies where noncommutativity belongs.

For a legal birth `e`, the child causal commutator has one new column.  Its
restriction to the parent,

```text
r_e = Delta_child[parent,newborn],
```

is a canonical state-independent response vector.  In the parent CCR algebra
it defines a field operator `Phi(r_e)` with

```text
[Phi(r_e), Phi(r_f)] = i r_e^T Delta_parent r_f I.
```

No vacuum, density matrix, stress tensor, archive operator or growth
coefficient is chosen in this construction.

## Exact causal split

For the two sibling completion births over supports 7 and 11,

```text
sigma_sibling = r_7^T Delta_K2,2 r_11 = 0
```

identically in both retarded-kernel families.  Their Weyl writes commute, so
the corresponding incomparable growth diamond sews without an ordering phase.

Now take the support-7 birth and follow it by its minimal causal descendant,
whose support is `{0,1,2,newborn}` (mask 23).  The ordered pairing is

```text
interval kernel: sigma_time(k)  = -(4 k^2 - 2 k + 1),
path kernel:     sigma_time(mu) = -(4 mu^2 + 4 mu + 3).
```

Both are nonzero for every real parameter:

```text
sigma_time(k)  <= -3/4,
sigma_time(mu) <= -2.
```

The completion-reflected chain gives exactly the same polynomial.

This is an analytical result, not a grid inference.  The numerical census over
162 kernels was retained as a control and found

```text
maximum sibling pairing                         0
minimum absolute timelike pairing            0.75
maximum read-locality residual                   0
maximum completion-exchange residual             0
maximum common-spectator response residual        0
maximum common-spectator pairing residual         0.
```

## Why the sibling pairing vanishes

Covariance forces the two response vectors to have the form

```text
r_7  = (x,x,y,0),
r_11 = (x,x,0,y).
```

The `K2,2` commutator couples each minimum equally to both maxima.  Direct
substitution makes the two common-past contributions cancel exactly.  The
zero is therefore enforced by the causal symmetry, not by a special kernel
parameter.

Adding a descendant breaks that cancellation: the first newborn becomes part
of the second birth's causal past.  The resulting ordered commutator is
bounded away from zero.

## What this changes in our interpretation

We repeatedly tried to make alternative completion channels themselves carry
selected noncommuting archive effects.  The causal field algebra says that was
the wrong location:

```text
incomparable sibling writes  -> commute and sew,
causally ordered writes      -> noncommute robustly.
```

This explains why covariance and transport never selected the noncommuting
`M3` cylinder triangle over its diagonal control.  Noncommutativity of sibling
growth outcomes is not demanded by the causal structure.  The canonical
noncommutativity appears in chronological composition instead.

This is compatible with the database/log intuition in a precise, limited
sense: independent operations commute, while an operation that causally reads
an earlier write need not.  The quantum content is in the ordered process, not
in declaring every event to be an orthogonal durable record.

## Gates

| Gate | Result |
|---|---|
| State independence | PASS |
| Precursor/read locality | PASS exactly |
| Completion-exchange covariance | PASS exactly |
| Common-spectator invariance | PASS exactly |
| Incomparable-birth sewing | PASS: zero Weyl phase |
| Timelike noncommutativity | PASS: uniformly nonzero |
| Growth probabilities/backreaction | NOT YET CONSTRUCTED |

## Premortem

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Both pairings reduce to exact quadratic identities. |
| Observable well-defined | CLEAN | The symplectic pairing is invariant under causal relabelling and controls the CCR/Weyl commutator. |
| Smuggled assumptions | FLAG/CONTAINED | A propagator family remains input; the zero/nonzero causal split holds throughout both families. No stress tensor is claimed. |
| Physical vs algorithmic | CLEAN | There is no sampler or sequential-coordinate observable. |
| Effect size | CLEAN | The timelike pairing is bounded away from zero for all real parameters. |
| Simplest alternative | CLEAN | Causal ordering, rather than an archive choice, explains the result. |
| Falsifiability | CLEAN | A nonzero sibling pairing or a zero timelike polynomial would have rejected the claimed split. |

## Next gate

The next object should be a quantum **history process**, not another modified
scalar transition probability.  Assign a bounded Weyl write to each birth,

```text
U_e = W(alpha r_e),
```

and chronologically compose the writes along a causal-set history.  Then test
the minimal `4 -> 5 -> 6` web for:

1. equality under swapping incomparable births;
2. a nontrivial ordered phase on timelike chains;
3. cylinder consistency under summing over the last birth;
4. strong positivity of the resulting history decoherence functional;
5. register-aware Bell causality before any state-dependent probability is
   extracted.

This route lets quantum phases live where the causal algebra puts them while
leaving ordinary growth normalization untouched.  Only after that process
exists should a state be used to calculate observable geometry probabilities.

Machine-readable output: `operator_causal_response_gate.json`.
Implementation: `operator_causal_response_gate.py`.
