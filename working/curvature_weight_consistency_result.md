# Curvature-weight consistency gate

## Fixed local laws

A positive normalized reflection-invariant weight on one `Z3` diamond flux is
`p=(a,b,b)`, with `a+2b=1`. If the same law must survive face subdivision,
then `p*p=p`. The nontrivial equation is

```text
b(1-3b)=0,
```

so only the flat delta law `(1,0,0)` and the uniform law `(1/3,1/3,1/3)`
survive. There is no scale-independent interacting curved fixed law.

## Running law selected by subdivision

Allowing an additive face area or scale `t` yields the unique continuous,
reflection-invariant convolution semigroup on `Z3`, up to rate `kappa`:

```text
p_t(0)  = (1+2 exp(-kappa t))/3,
p_t(+1) = p_t(-1) = (1-exp(-kappa t))/3.
```

This is the `Z3` heat kernel. The audit gives `p_s*p_t=p_(s+t)` with residual
`3.33e-16`. Subdivision selects the functional form but not the coupling scale.

## Filled-cube controls

On all 243 Bianchi-coherent sectors:

```text
six-face completion-order residual    2.17e-19
disjoint-spectator Bell residual       1.11e-16
```

For unit rate, total curved probability increases from `0.034833` at area
`0.1` to `0.982678` at area `2`. Neighboring cubes share faces, so these
single-cube probabilities must not be multiplied independently.

The curvature rate `kappa` and quantum sharpness `lambda` remain distinct. A
future coupled consistency square would be needed to relate them. This test is
not yet a normalized all-causet growth measure or a propagation theorem.

## Reproduction

```text
python working/curvature_weight_consistency.py
```

Machine-readable output is in `curvature_weight_consistency.json`.

