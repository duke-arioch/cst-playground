# Minimal toy-model robustness certificate

## Result

The parameterized support model

```text
M(s,mu,tau)
```

passes its complete finite robustness sweep:

```text
maximum Q_raw coisometry residual       1.11e-16
minimum K_tau eigenvalue               -1.42e-16  (roundoff)
maximum cylinder restriction residual   3.33e-16
DGC path-numerator spread               0 exactly
geometry spread across payload states   0 exactly
```

The sweep covers six transitive-percolation rates, three distinct invariant
payload states, five values of `tau`, uniform branch counts three through five,
an unequal five-branch distribution, and every nonempty proper branch
restriction.

## Robust statements

- Natural-order weights conditional on the five-top completed support causet
  are `1/120`, independently of `s`.
- The resolved weighted fold is a coisometry for every positive branch
  distribution.
- `K_tau` is positive and preserves the same `tau` under every restriction.
- With zero backreaction, changing the payload state cannot change geometry.
- Every fixed positive transitive-percolation rate has ordering fraction
  tending to one.

## Sensitive statements

- The full/partial transition ratio is exactly `s`.
- The next full-support probability is `2s/(2s+3)`.
- Resolved payload probabilities depend on `mu`.
- History coherence depends on `tau` and vanishes at `tau=0`.

## Interpretation

The family is internally closed on its certified support and cylinders.  Its
robust continuum prediction is nevertheless unsuitable for a manifoldlike
universe, and its quantum sector cannot repair that because it does not
backreact on precursor selection.

This is why the next gate must cross final geometries rather than further tune
the existing same-geometry comparison.

