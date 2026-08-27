# Raw-Q K_t durability theorem

## Verdict

**The complete `K_t` segment is exactly durable on the raw support-carrier
tower.  The cylinder does not select an endpoint.**

This is the carrier-correct test.  It uses the passing resolved-newborn
`Q_raw : C^360 -> C^72` and its five sectors `(A,F,P,Q,R)`.  It does not reuse
the rejected chain/V D4 history harness.

For uniform sector weights, the state effect is unitarily equivalent to

```text
E_t^(n) = ((1-t)/n) I_n tensor I72
          + t |Omega_n><Omega_n| tensor I72.
```

Its eigenvalues are

```text
parallel:      (1+(n-1)t)/n     multiplicity 72
perpendicular: (1-t)/n           multiplicity 72(n-1).
```

Restricting to any `m` sectors and dividing by their retained probability
`m/n` gives exactly `E_t^(m)`.  Therefore `t` is preserved, not merely bounded.

## Exhaustive finite checks

- visibilities tested: `0, 1/4, 1/2, 3/4, 1`
- one-step faces per visibility: 5
- three-sector targets per visibility: 10
- restriction orders per target: 2
- maximum uniform one-step residual: `2.776e-17`
- maximum uniform two-route residual: `0.000e+00`
- maximum unequal-weight one-step residual: `1.110e-16`
- maximum unequal-weight two-route residual: `1.110e-16`

The unequal control uses weights `(1,2,3,5,7)` and also preserves `t` exactly.
For uniform weights, `t` is the spectral gap between the parallel and
perpendicular eigenvalues, so it is invariant under every branch basis gauge.

## All-stage positivity

At a fixed finite stage, negative anticorrelation down to `-1/(n-1)` is
possible.  Requiring extension through arbitrarily many sectors intersects
these intervals to

```text
0 <= t <= 1.
```

The control `t=-0.1` first fails at `n=12`; `t=1.1` fails already at `n=2`.
Thus the same positive segment found at the raw gate is precisely the
all-stage exchangeable cone—not a numerical choice of test points.

## Meaning

`Q_raw` and cylinder consistency select the compositional law.  They preserve
the state coordinate `t` exactly and therefore cannot choose between the
fully recorded state (`t=0`), the pure coherent state (`t=1`), or their mixed
interior.

This is the clean discrete Hartle--Hawking outcome: `t` is a durable global
state datum, not an unfixed local coupling.  The remaining dynamical question
is narrower: does decorated CST determine the positive history weights
`p_h`, or are those the rest of the cosmological state?
