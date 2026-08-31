# CST pointed-double boundary correspondence theorem

## Verdict

The conditional CST-to-pointed-double bridge now has an explicit, unique, and
composable boundary map.  For every surjective holonomy restriction

```text
f : H_child -> H_parent
```

over `F3`, assign the pointed-double boundary sector space

```text
D(H) = H x H*.
```

The canonical restriction coisometry is

```text
Q_f |x,a>
  = 3^(-dim ker(f)/2) |f(x),b>   if a=f*(b),
    0                            otherwise.
```

Thus flux pushes forward along `f`, while charge descends only if it
annihilates the newly forgotten kernel.  The adjoint `Q_f^dagger` is the
normalized growth isometry that pulls charge back and creates the uniform
flux fiber.

## Functoriality

For consecutive surjections `H_2 -> H_1 -> H_0`, kernel dimensions add and
charge descent is transitive.  Therefore

```text
Q_g Q_f = Q_(g f).
```

The finite gate exhausts all 61 surjective linear maps between dimensions
zero, one, and two and checks 223,705 basis-sector composition equations.
There are zero failures; the maximum coefficient residual is machine zero.

## Candidate modular and cylinder compatibility

On `D(H)`, use the pointed-center matrices

```text
S_((x,a),(y,b))
  = |H|^-1 conjugate[chi_a(y) chi_b(x)],

T_(x,a) = chi_a(x).
```

The correspondence compresses them exactly:

```text
Q_f S_child Q_f^dagger = S_parent,
Q_f T_child Q_f^dagger = T_parent.
```

Maximum residuals are `5.55e-17` and `1.57e-16`.  The `T` formula is the
already certified character-transport/Wilson cylinder.  Its algebraic
intertwining does not turn it into a physical Dehn twist; the existing causal
origin obstruction remains.

## Phase uniqueness

Two apparent freedoms are removed by distinct requirements:

- phases varying within a flux fiber violate covariance under translation by
  `ker(f)` (control obstruction `1`);
- phases varying between parent sectors preserve coisometry and diagonal `T`
  but violate compression of the everywhere-nonzero pointed `S` matrix
  (control obstruction `1/sqrt(3)`).

Only a global phase remains, and vacuum normalization fixes it.  Hence `Q_f`
is unique once the pointed modular bridge, kernel covariance, positivity, and
vacuum convention are imposed.

## The doubled seam theorem

For a cover with compatible-local holonomy space `F` and Mayer--Vietoris seam
kernel `K`,

```text
dim H_global = dim F + s,
dim K = s.
```

Passing to the pointed double doubles the deficit:

```text
log_3 |D(H_global)| - log_3 |D(F)| = 2s.
```

A lossless quantum boundary therefore must retain both

```text
seam flux       K,
seam provenance K*.
```

These are intrinsic spaces, not canonically named tensor coordinates.
Retaining only the previously identified flux seam leaves a further deficit
of `s` trits.

All 12,769 four-vertex covers satisfy this identity.  For `C4`, local doubled
data miss a factor `9`; adding only the flux seam repairs a factor `3` and
still misses its dual factor `3`.  The connected-overlap `K(2,4)` control has
no deficit.

This supplies the structural explanation of the entropy result:

```text
full doubled seam information = 2s ln(3) = Q_annulus,
one public seam side          =  s ln(3) = s gamma_KP.
```

## What has and has not been derived

Derived within the declared pointed bridge:

- the boundary correspondence `Q_f`;
- composition under every restriction;
- candidate `S` and transport-`T` compression;
- uniqueness under the stated covariance/modular requirements;
- compulsory dual seam provenance for lossless gluing.

Still not derived from bare CST:

- that `D(H)` is the physically selected boundary category;
- a physical modular-`S` causal cylinder;
- ribbon framing or a causal Dehn twist;
- the identification of Wilson transport with topological spin.

The bridge is now an actual functorial construction rather than a dimension
analogy.  Its **physical selection** remains conditional.

Reproduction:

```text
python working/support_cst_pointed_double_boundary_functor_gate.py
```

