# Causal modular-(S) boundary-rotation gate

## Result: the topological rotation exists; the causal rotation does not

The ordinary torus quarter-turn

```text
J = [[0,-1],[1,0]] mod 3
```

becomes exactly the pointed-double \(D(\mathbb Z_3)\) modular \(S\) matrix
after a partial Fourier transform from longitude holonomy to dual charge.

```text
GL(2,3) maps exhausted                         48
projective lines over F3                        4
order of J                                      4
invariant F3 lines of J                         0
J -> pointed-double S residual           4.22e-16
exact GL(2,3) implementers in fixed basis       1
```

This is the positive control: the proposed physical operation has a precise
topological meaning and the representation convention is correct.

The causal gate fails exactly.  The canonical temporal class \(\tau\) of the
timelike core distinguishes the meridian \(\ker\tau\), so every causal
boundary endomorphism must preserve an \(\mathbb F_3\) line.  Modular exchange
cannot do so because its characteristic polynomial \(x^2+1\) is irreducible
over \(\mathbb F_3\).

```text
full meridian-line stabilizer                   12
tau- and orientation-preserving subgroup         3
certified oriented crown framing shifts     0,1,2
best line-stabilizer S residual            0.577350
best line-stabilizer S fidelity            0.333333
causal frame realizing S                       none
```

The three actual crown frames are exactly the three unipotent shears

```text
[[1,n],[0,1]], n in F3,
```

so the finite causal construction saturates the entire abstract group allowed
by exact temporal-class and orientation preservation.  A larger realization
with the same causal boundary contract cannot fix the problem.

## Classification

```text
abstract topological cycle exchange          PASS
pointed-double representation of exchange    PASS
causal timelike-boundary endomorphism         FAIL
physical modular S derived                   NO
```

The correct status is:

> **No-go within the timelike-core causal boundary category.**

Modular \(S\) is available only after forgetting or changing the causal
temporal polarization.  It may still be a change of polarization, an emergent
infrared symmetry after causal records are discarded, or part of a
noninvertible/coherently summed cobordism.  It is not an invertible causal
evolution of the boundary presently constructed.

## Why this helps the programme

The result converts the long-running failure to find a physical modular
cylinder into an explanation.  The doubled seam theorem says a lossless
boundary retains flux \(K\) and dual provenance \(K^*\).  Modular \(S\)
exchanges them.  Causal order, however, makes their roles asymmetric by
retaining which cycle is temporal.  Full modular covariance and durable causal
polarization therefore cannot both be fundamental at this boundary scale.

The next minimal gate is polarization forgetting: average or quotient over
the four temporal lines and test whether the resulting unpolarized boundary
object still composes under \(Q_f\) and now admits \(J\).  That will decide
whether modular symmetry can emerge under coarse-graining or must remain an
external Euclidean/TQFT bridge.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Exhaustive finite linear algebra precedes any larger causet search. |
| Observable well-defined | CLEAN | The observable is the induced action on intrinsic homology and its conditional mixed representation. |
| Smuggled assumptions | CLEAN | The pointed-double dictionary is marked conditional; the causal existence test is independent. |
| Algorithm artifact | CLEAN | All 48 maps and all four projective lines are exhausted. |
| Effect size | CLEAN | Exact existence test; residuals only certify complex matrix identities. |
| Simplest alternative | CLEAN | The unpolarized torus rotation is retained as a successful control. |
| Falsifiability | CLEAN | Any temporal-line-preserving member of the (J) conjugacy class would falsify the no-go. |

## Reproduction

```powershell
python working/support_causal_modular_s_boundary_rotation_gate.py
```

Machine-readable output:
`working/support_causal_modular_s_boundary_rotation_gate.json`.

