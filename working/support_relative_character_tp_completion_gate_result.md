# Relative-character trace-preserving completion gate

## Verdict

**The natural trace-preserving completion exists exactly, but it does not turn
the heralded coherent-Haar attraction into deterministic coherent RG.**  None
of the eight nonzero outcomes is exactly correctable to the zero outcome by
the full affine/character symmetry family.  Ignoring the outcome restores DGC
only by driving the effective label to the maximally mixed state and erasing
Hesse interference.

Nothing is adopted into the programme.

## Exact completion

Using `s=x+y` and `q=x-y`, the nine Kraus maps are

```text
K_r |x,y> = 9^(-1/2) chi_r(q) |s>.
```

Their completeness residual is `4.443e-16`; summing outcome
probabilities misses one by `2.220e-16`.  The zero outcome
is exactly the earlier coherent fold and occurs with probability
`0.747255`.  The other outcomes carry
the remaining `0.252745`.
The Kraus sum and an independent coordinate partial trace agree to
`1.110e-16`.

## Byproduct-correction census

For each outcome we exhausted all `3888` maps

```text
|s> -> chi_c(s) |A s+b>,   A in GL(2,3), b,c in F3^2.
```

| relative outcome | probability | best affine/character fidelity | arbitrary monomial upper bound | exact? |
|---|---:|---:|---:|:---:|
| (0, 0) | 0.747255 | 1.000000000 | 1.000000000 | True |
| (0, 1) | 0.058592 | 0.535270937 | 0.831240434 | False |
| (0, 2) | 0.058592 | 0.535270937 | 0.831240434 | False |
| (1, 0) | 0.058592 | 0.535270937 | 0.831240434 | False |
| (1, 1) | 0.004594 | 0.286514976 | 0.690960659 | False |
| (1, 2) | 0.004594 | 0.286514976 | 0.690960659 | False |
| (2, 0) | 0.058592 | 0.535270937 | 0.831240434 | False |
| (2, 1) | 0.004594 | 0.286514976 | 0.690960659 | False |
| (2, 2) | 0.004594 | 0.286514976 | 0.690960659 | False |

Exactly correctable nonzero outcomes: `0/8`.  Even
choosing the best correction for each branch gives mixture fidelity
`0.877970870` and purity `0.792357741`, not a single
pure target.  Arbitrary heat-dependent unitaries would make this trivial but
would themselves encode the missing state-selection law.

The monomial upper bound uses all `9!` basis permutations and arbitrary
per-label phases through the rearrangement inequality.  Its strict failure for
every nonzero outcome shows that enlarging the affine search to any
basis-preserving correction cannot help: the branches have different amplitude
multisets, not merely different labels or phases.

## Unconditioned RG

| layer | microscopic labels | purity | distance to coherent Haar | distance to I/9 | closer DGC distance | Hesse interference |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1.000000 | 0.371653 | 8.889e-01 | 4.013e-01 | -0.037032 |
| 1 | 2 | 0.599402 | 0.269165 | 6.498e-01 | 2.429e-01 | -0.036974 |
| 2 | 4 | 0.362775 | 0.428101 | 4.614e-01 | 2.810e-01 | -0.028155 |
| 3 | 8 | 0.194921 | 0.637756 | 2.859e-01 | 2.697e-01 | -0.019542 |
| 4 | 16 | 0.123119 | 0.805079 | 1.325e-01 | 1.448e-01 | -0.009675 |
| 5 | 32 | 0.111419 | 0.876881 | 2.309e-02 | 2.668e-02 | -0.001876 |
| 6 | 64 | 0.111111 | 0.888581 | 6.158e-04 | 7.182e-04 | -0.000051 |
| 8 | 256 | 0.111111 | 0.888889 | 2.083e-13 | 2.391e-13 | -0.000000 |
| 10 | 1024 | 0.111111 | 0.888889 | 1.192e-13 | 2.933e-51 | 0.000000 |

Coherent Haar and `I/9` are exact boundary fixed points, with residuals
`0.000e+00` and `0.000e+00`.  The finite-heat
state lies in the generic full-support basin: both complementary populations
mix, and the flow approaches `I/9`.  The closer becomes order covariant, but
its Hesse interference tends to zero.  This is decoherence, not emergence of
the coherent Haar state.

## Meaning

The previous heralded result survives, but the most natural deterministic
completion fails structurally.  Relative-character outcomes contain more than
removable gauge byproducts; they have inequivalent amplitude profiles.
Forgetting them converts that inequivalence into entropy:

```text
select r=0       coherent Haar attraction, non-unit success probability
retain all r     trace preserving, generic flow to maximally mixed
```

There is no symmetry-derived third route in this completion.  The coherent
Haar junction remains state/conditioning data unless a new physical record-
selection principle is supplied.  The useful next move is a short theorem:
classify covariant TP sum channels by their environment record and prove the
purity obstruction, rather than scanning more ad hoc corrections.

Reproduce with:

```text
python working/support_relative_character_tp_completion_gate.py
```
