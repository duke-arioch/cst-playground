# Minimal charge-sensitive deformation gate

## Model

Under the optional iid-edge ansatz, full `GL(2,3)` covariance leaves one
decoration-amplitude modulus: multiply every nonzero newborn edge mark by a
shared `r>0`.

```text
A_(t,r) = sqrt(lambda_t(varpi,m))
          r^(number of nonzero new edge marks) A_raw.
```

This factor is Bell-local, incidence-preserving, and compatible with fine
sewing. It is a diagnostic minimal model, not a consequence of Bell causality;
the general star-kernel family is larger.

## Analytical verdict

Resolve horizon-three neutral/nonneutral stationarity by both CSG signature and
the number of nonzero later edge marks. All nonzero signed coefficients have
the same sign, and the complete condition is

```text
Delta = -0.12072774463571767 r^2
        [lambda(1,1)+lambda(2,1)] = 0.
```

For every positive `r` and every positive CSG sequence, `Delta<0`. The only
solutions lie on a degenerate boundary: `r=0` or zero link-producing geometry.
Thus the iid charge deformation cannot repair the full cylinder law anywhere
in the positive CSG cone, not merely on the transitive-percolation ray.

## Numerical control

Sixty multi-start `(t,r)` fits all run toward `t,r -> 0`; no interior
horizon-three root is found. The best finite-bound residual is `1.28e-7` and
shrinks only by approaching the degenerate boundary. The undeformed `r=1`
control also fails. Horizon four is not licensed as a physical holdout because
the training gate already fails analytically.

## Meaning

A charge fugacity that sees only whether each new edge mark is zero or nonzero
cannot oppose the neutral/nonneutral future bias. Any successful scalar repair
would have to read the old parent charge as well as the new mark. That
possibility is constrained next by the fine-sewing cocycle equation.

