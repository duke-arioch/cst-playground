# Quantum causal-Markov / maximum-entropy selector

## Question

Can a quantum causal-Markov principle remove the invisible global freedom left
by overlap sewing and associativity?

## Premortem correction

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | The selector is a finite convex completion problem. |
| Observable well-defined | FLAG | Ordinary `I(A:C|B)` is not intrinsic because permutation-history space has no derived tensor-product separator. |
| Smuggled assumptions | FLAG | Maximum entropy is a new variational axiom unless derived from Bell causality. |
| Physical vs algorithmic | CLEAN | Dual exponential-family equations are solved to machine precision. |
| Effect size | CLEAN | Direct and hierarchical completions are compared in operator norm/Frobenius norm. |
| Simplest alternative | CLEAN | Von Neumann entropy is controlled against linear/Renyi-2 entropy. |
| Falsifiability | CLEAN | Failure of projective consistency rejects the selector. |

The flagged ordinary-CMI formulation was not used. For an order Gram matrix
`C` of dimension `d`, define the state

```text
rho = C/d
```

on its forced positive support. The intrinsic candidate selector is:

```text
maximize S(rho) = -Tr(rho log rho)
subject to unit diagonal and the certified window compressions.
```

This is basis invariant and strictly concave on the allowed support. Its
solution is unique and obeys the generalized exponential-family condition

```text
log rho is in the span of the local constraint observables.
```

That is an algebraic Markov surrogate, not ordinary conditional mutual
information.

## Finite-level selection works

Unique von Neumann maximum-entropy completions were found in every sector:

| Level | Sector | Entropy | Constraint residual |
|---|---|---:|---:|
| two diamonds | `z=1` | `1.35509124` | `2.66e-15` |
| two diamonds | `z=-1/2` | `1.73003710` | `2.66e-15` |
| two diamonds | `z=0` | `1.79175947` | `8.88e-16` |
| three diamonds | `z=1` | `3.01587678` | `1.07e-14` |
| three diamonds | `z=-1/2` | `3.15754575` | `7.11e-15` |
| three diamonds | `z=0` | `3.17805383` | `6.22e-15` |

The maximum total solver/locality residual is `1.78e-14`. When the
three-diamond problem is explicitly constrained to reproduce the selected
two-diamond matrices, it does so and remains reflection covariant.

## Entropy choice is physical input

The von Neumann maximizer does not equal the linear/Renyi-2 entropy maximizer
except in the zero sector. Their Frobenius distances reach

```text
two-diamond z=1       0.043640
two-diamond z=-1/2    0.029856
three-diamond z=1     0.033981
three-diamond z=-1/2  0.022001.
```

Thus “least biased completion” is not criterion free. Choosing von Neumann
entropy rather than another legitimate entropy already adds dynamics.

## Decisive projective-consistency failure

The hierarchical test above partly builds consistency into its constraints.
The non-tautological gate is:

1. maximize four-event entropy using only the three one-diamond constraints;
2. take its emergent `ABC` and `BCD` two-diamond compressions;
3. compare them with the independently selected two-diamond maximizers.

The result is

```text
sector z=1:
  two-window discrepancy              0.267683
  direct-vs-hierarchical Frobenius     1.007370

sector z=-1/2:
  two-window discrepancy              0.0618343
  direct-vs-hierarchical Frobenius     0.294642

sector z=0:
  two-window discrepancy              6.66e-16.
```

Static maximum entropy therefore commutes with coarse-graining only in the
classical zero-interference sector. In the two genuinely quantum sectors it
is strongly path dependent.

## Decision

```text
ordinary tensor-factor CMI intrinsic             NO
unique finite-level von Neumann completion        YES
exponential-family locality                       YES (by construction)
entropy criterion independent                     NO
direct projective consistency                     FAIL
derivation from register-aware Bell causality     NO
fundamental parameter-free selector               FAIL
```

Maximum entropy is not the missing global law. Imposing all intermediate
marginals makes it consistent only tautologically; omitting them changes the
previously selected physics.

## Consequence and next direction

The global freedom cannot be removed by a static state principle. The next
object should be dynamical: a stationary finite-memory quantum comb or
matrix-product decoherence functional whose single append map generates the
one-, two-, and three-diamond kernels simultaneously. Projective consistency
would then follow from using one completely positive transfer rule rather
than from re-optimizing a state at every size.

The correct next gate is a realization test: determine the minimal archive
bond dimension and whether one covariant, conservation-preserving CP transfer
map reproduces the certified kernels. Failure would close the finite-memory
Markov route; success would turn the invisible global correlations into
ordinary hidden archive state rather than free data.

Reproduction:

```text
python working/quantum_causal_markov_selector.py
```
