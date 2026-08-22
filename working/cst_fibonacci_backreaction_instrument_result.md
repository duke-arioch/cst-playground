# Covariant quantum backreaction on fixed-charge cycle growth

## Objective

The Hasse-cycle model established

```text
cycle flux -> protected Fibonacci tube-right qubit.
```

This experiment tests the missing reverse arrow. The three `Z3` cycle-flux
configurations in one fixed vertex-charge fibre are treated as outcomes of a
quantum instrument acting on tube-right. Their relative complete-history
weights must depend on the qubit state while remaining positive, normalized,
`S3`/orientation covariant, and independent of the order of the incomparable
middle births.

This is a local completed-diamond test. It is not yet a full arbitrary-causet
sequential-growth theorem.

## The covariant trine instrument

Let `r=diag(omega,omega-bar)` and let `n_k` be the three equatorial Bloch
vectors in its orbit. The complete covariant family is

```text
E_k(eta) = [I + eta n_k.sigma]/3,       0 <= eta <= 1,
K_k(eta) = sqrt(E_k(eta)).
```

It obeys

```text
sum_k E_k = I,
r E_k r^dag = E_(k+1),
X E_k X = E_(-k).
```

At `eta=1` the effects are rank one, with spectrum `{0,2/3}`. This is the
unique extremal member of the covariant family and was used for the strongest
outcome-resolved path audit. No response curve was fitted.

On the seven-dimensional Fibonacci tube interface, each outcome acts
uniformly with amplitude `1/sqrt(3)` on the three scalar sectors and as
`I_left tensor K_k` on the matrix block. Thus the instrument lies entirely in
the retained physical algebra.

## Premortem

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Positivity, normalization and both complete histories are finite matrix identities. |
| Observable well-defined | CLEAN | Outcomes are the intrinsic cycle-flux labels and transform covariantly under diamond reflection. |
| Smuggled assumptions | CLEAN WITH SCOPE | Born/CP instrumentation is an explicit dynamical postulate; symmetry fixes its form but not `eta`. |
| Physical vs algorithmic | CLEAN | Each flux outcome is tested separately across both linear extensions. |
| Effect size | CLEAN | The state-to-growth signal is exact and order one at the extremal point. |
| Simplest alternative | CLEAN AFTER MEMORY AUDIT | The extremal instrument is entanglement breaking; the viable quantum family is the open interval. |
| Falsifiability | CLEAN | Positivity, outcome covariance, path covariance, signal and quantum-memory gates can each fail independently. |

The memory audit materially narrows the verdict: the extremal instrument proves
existence of backreaction but is not itself a persistent quantum dynamics.

## CP and symmetry certification

At `eta=1`:

| Measurement | Result |
|---|---:|
| POVM spectrum | `{0, 2/3}` to `1.1e-16` |
| completeness residual | `3.14e-16` |
| effect span rank | `3` |
| effect rotation/reflection covariance | `4.48e-16 / 4.48e-16` |
| Kraus rotation/reflection covariance | `5.66e-16 / 5.72e-16` |
| full-tube TP / unital residual | `4.44e-16 / 4.44e-16` |
| minimum Choi eigenvalue | `-7.4e-16` numerical zero |
| tube-expectation intertwining residual | `1.43e-17` |

The conditional expectation is a bimodule map for the instrument: applying an
outcome operation before or after erasing tube-left agrees exactly.

## Outcome-resolved discrete general covariance

The microscopic marked Fibonacci histories remain noncommuting. For each
outcome `k`, the script forms the complete-diamond Kraus operators for both
middle-birth orders and compares their Heisenberg pullbacks after the fixed
tube expectation on every matrix unit.

| Measurement | Result |
|---|---:|
| raw path defect | `1.000000` |
| outcome `0` residual | `2.78e-17` |
| outcome `1` residual | `3.92e-17` |
| outcome `2` residual | `4.61e-17` |
| outcome-effect residual | `1.70e-16` |
| effective-map formula residual | `5.59e-17` |
| summed-channel residual | `1.10e-16` |
| complete-diamond TP residuals | `6.66e-16 / 7.77e-16` |

The individual outcomes pass. The result is therefore not a cancellation that
appears only after summing over fluxes.

## Quantum state changes growth weights

For the three qubit states aligned with the trine directions, the fixed-charge
flux response is

```text
          flux 0   flux 1   flux 2
state 0    2/3      1/6      1/6
state 1    1/6      2/3      1/6
state 2    1/6      1/6      2/3.
```

The maximally mixed state gives `(1/3,1/3,1/3)`. All three flux configurations
have exactly the same vertex charges.

| Measurement | Result |
|---|---:|
| total-variation response from uniform | `1/3` |
| state-to-flux mutual information | `1/3` bit |
| post-outcome flux-state fidelity | `1` |

Thus the protected quantum state changes relative complete-history weights,
and the selected flux is written back into the post-outcome qubit state.

## Backreaction versus quantum memory

The extremal result exposed a necessary correction. Because all three
`eta=1` Kraus operators are rank one, its nonselective channel is
entanglement-breaking. Sending half of a Bell pair through the full covariant
family gives the exact tradeoff

```text
growth total variation = eta/3,
Bell negativity        = sqrt(1-eta^2)/2.
```

This was verified over 101 points with residual `7.22e-16`.

| Regime | Backreaction | Quantum memory |
|---|---:|---:|
| `eta=0` | `0` | Bell negativity `0.5` |
| `0<eta<1` | nonzero | nonzero |
| `eta=1` | maximal `1/3` | Bell negativity `0` |
| illustrative `eta=1/sqrt(2)` | `0.235702` | `0.353553` |

The physically interesting region is therefore the open interval
`0<eta<1`. Symmetry and CP select the one-parameter family but do not yet
select a point in it. The `1/sqrt(2)` value is only a balanced benchmark, not a
derived constant.

## Falsifying controls

| Wrong construction | Failure signal |
|---|---:|
| `eta=0` uniform instrument | zero growth signal |
| `eta=1.1` over-sharp instrument | minimum effect eigenvalue `-0.033333` |
| place the trine read on erased tube-left | path-effect defect `0.579496` |
| use a coordinate-fixed `Z` seed | POVM normalization defect `1.000000` |

These controls separate state sensitivity, positivity, the left/right
noiseless-subsystem distinction, and `S3` covariance.

## Verdict and remaining gates

There is now an exact bidirectional local mechanism:

```text
Hasse-cycle flux <-> protected tube-right quantum state,
```

with CP probabilities, orientation covariance, and outcome-resolved discrete
general covariance. Persistent quantum backreaction requires `0<eta<1`.

Three questions remain before this can be called a full decorated CST growth
law:

1. **Coupling selection:** what fixes `eta`? Candidate selectors are
   multi-diamond sewing, a fixed point under coarse-graining, or a category
   normalization—not an arbitrary fit.
2. **Overlapping-cycle sewing:** instruments on diamonds sharing edges or
   vertices must give the same joint map in every admissible assembly order.
3. **Global growth axioms:** the extension must satisfy the relevant
   Rideout--Sorkin/S&S general-covariance, causality and normalization
   conditions on arbitrary causets, not just one completed diamond.

The next minimal calculation should sew two cycle-closing diamonds sharing one
Hasse edge. It can test whether outcome-order covariance restricts `eta`; if
it does, the currently free backreaction strength may become derived.

Reproduce with:

```text
python working/cst_fibonacci_backreaction_instrument.py
```

Machine-readable output is in
`cst_fibonacci_backreaction_instrument.json`.
