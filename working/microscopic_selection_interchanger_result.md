# Microscopic selection and the archive-forced interchanger

## Result

The first continuous selection attempt fails cleanly, but its failure exposes
a discrete selection theorem:

1. equilibrium and literal causal-order equality cannot select the desired
   qutrit growth instrument;
2. complete qutrit-to-archive transfer requires microscopic order sensitivity;
3. the finite `M9` archive supplies exactly the nontrivial causal interchanger
   needed to compare those orders;
4. it fixes the earlier connection class to `k=1` in a chosen orientation, or
   its conjugate `k=2` in the opposite orientation.

The continuous tetrahedral probabilities remain unselected.

## Premortem

| Check | Status | Resolution |
|---|---|---|
| Analytical test first | CLEAN | The one- and two-event instrument determines every candidate constraint. |
| Observable well-defined | CLEAN | The defect compares outcome Kraus products under causal-order reversal. |
| Smuggled assumptions | CLEAN | Equilibrium and bare reversal are candidate principles, not assumed postulates. |
| Physical vs algorithmic | CLEAN | No proposal order or sampling coordinate enters the CP maps. |
| Effect size | CLEAN | Exact zero loci are derived and archive exchange weight is followed under blocking. |
| Simplest alternative | CLEAN | Automatic unitality and detailed balance are removed as vacuous selectors. |
| Falsifiability | CLEAN | A unique zero, empty zero set, or primitive reversible fixed point would change the conclusion. |

## Why equilibrium has no selection power

For every point of the physical tetrahedron, the Lueder Kraus operators are
Hermitian and satisfy completeness. Therefore the unread channel is both
unital and Hilbert--Schmidt self-adjoint. Across 128 interior controls,

```text
unital residual                   1.33e-15
trace-preserving residual         1.33e-15
Hilbert--Schmidt balance residual 9.44e-17.
```

These are identities, so their selector rank is zero.

## Exact bare-order reversal locus

Write the square-root eigenvalue gaps as

```text
delta0 = sqrt(q)-sqrt(p/2),
delta1 = sqrt(s/2)-sqrt(r/4).
```

For the full nine-outcome instrument, the summed order-reversal defect is

```text
D = sum_(a,b) ||K_a K_b-K_b K_a||_F^2
  = 16 delta0^2 delta1^2 + 8 delta1^4.
```

The matrix implementation agrees with this projector identity to `4.89e-15`.
Consequently

```text
D=0  iff  delta1=0  iff  r=2s.
```

Bare order equality cuts the tetrahedron to a two-dimensional plane, not a
point. All three canonical RG fixed points lie on it:

| point | reversal defect | Kraus-commutant dimension |
|---|---:|---:|
| flat sharp `S` | `4.36e-16` | 3 |
| uniform `U` | 0 | 9 |
| flat scalar `D` | 0 | 9 |

None has the scalar-only commutant of dimension one required for loss of every
local qutrit observable into the coherent archive. A representative generic
transfer point instead has reversal defect `0.1169583` and commutant dimension
one. Thus exact microscopic order independence and complete quantum archive
transfer are incompatible. The causal orders must be related coherently, not
identified.

## The archive selects the comparison map

Use archive labels `(f,p) in Z3^2` and the fixed convention

```text
W_(f,p) = X^f Z^p.
```

Their multiplication law is

```text
W_(f,p) W_(f',p')
  = omega^(p f') W_(f+f',p+p').
```

The multiplier `sigma((f,p),(f',p'))=omega^(p f')` is exactly the `k=1`
cocycle from the earlier coherent causal-interchanger classification:

```text
k=0 residual   sqrt(3)
k=1 residual   6.50e-16
k=2 residual   sqrt(3).
```

Complex conjugation or reversal of orientation sends `k=1` to `k=2`. Its
gauge-invariant commutator bicharacter is

```text
B(g,h) = sigma(g,h)/sigma(h,g)
       = omega^(p f'-p' f),
```

the nonzero alternating support pairing independently found in the CST
incidence representation. Its distance from the trivial commutator is
`sqrt(3)`, so it cannot be gauged into the `k=0` product connection.

## Naturality with finite compression

Let `C_pq` be the canonical `M9` compressor, `S` exchange its input legs and
`R` apply the bicharacter phase. The archive satisfies

```text
C_pq = C_qp S R
```

with residuals

```text
probability convolution exchange       3.47e-18
compressor/interchanger naturality      2.22e-16
interchanger unitarity                  4.44e-16.
```

This is the direct bridge between the finite archive and the earlier causal
growth connection; they are not separate mechanisms.

## Dynamical size

The representative microscopic archive occupies seven Weyl labels and 24
noncommuting ordered pairs. Their total probability becomes order one under
the already-certified convolution RG:

```text
events       1          256        uniform M9 limit
mass      0.012995    0.592593         16/27.
```

The interchanger therefore governs a majority-weight sector of the IR archive
rather than disappearing as a UV correction.

## What is and is not selected

Selected:

- nontrivial rather than product causal connection;
- `k=1` for one orientation and `k=2` for its conjugate;
- the alternating pairing that independently arose from overlapping CST
  supports;
- a comparison map natural with the finite `M9` archive functor.

Not selected:

- a preferred orientation without chiral data or doubling;
- the three continuous tetrahedral effect weights;
- a nontrivial interior RG fixed point.

The next viable selector must therefore be nonequilibrium and archive-aware.
The minimal next gate is an outcome-local `k=+/-1` archive backreaction on
growth weights, constrained by register-aware Bell causality. It should pass
only if it produces an interior fixed point or critical trajectory without a
free function or violation of the spectator, covariance, pentagon and
normalization gates.

## Reproduction

```text
python working/microscopic_selection_gate.py
python working/archive_interchanger_bridge.py
```

Machine-readable outputs are `microscopic_selection_gate.json` and
`archive_interchanger_bridge.json`.
