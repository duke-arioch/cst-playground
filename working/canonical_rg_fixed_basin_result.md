# Fixed points and basins of the canonical three-coupling RG

> **Effect-marginal scope note.** The fixed points and basins below remain
> correct for the canonical POVM effects. The later full-instrument calculation
> shows that uniformization does not destroy quantum information: the coherent
> retained archive asymptotically acquires the full qutrit while the local
> effect becomes uniform. See `retained_information_rg_result.md`.

## Coordinates and validation

Use the tetrahedral eigenvalue masses

```text
z = (p,q,r,s) = (2x0, y0, 4x1, 2y1),
p+q+r+s = 1,    p,q,r,s >= 0.
```

Here `p,q` are the transverse and collective masses in the zero-curvature
fibre; `r,s` are their combined masses in the two curved fibres. The explicit
quartic amplitude map was independently compared with the nine-effect qutrit
matrix construction. Their residual is `6.66e-16`, and simplex preservation
holds to `4.44e-16`.

## Complete fixed-point list

Exactly three fixed points occur:

| Point | Tetrahedral coordinates `(p,q,r,s)` | Character |
|---|---|---|
| `S` | `(0,1,0,0)` | flat sharp qutrit basis |
| `U` | `(2/9,1/9,4/9,2/9)` | uniform POVM |
| `D` | `(2/3,1/3,0,0)` | flat scalar/dephased |

An active-set search independently examined every vertex, edge, face and the
interior. It found no additional roots.

The enumeration is also analytic. Let

```text
P = p+q
```

be the total zero-curvature mass. The marginal closes exactly:

```text
P' = P^2 + (1-P)^2/2.
```

Hence the fixed equation factors as

```text
(P-1)(3P-1)=0.
```

On the flat edge `P=1`, writing its collective coordinate as `q` gives

```text
q' = q^2 + (1-q)^2/2,
(q'-q) = (q-1)(3q-1)/2,
```

which yields only `S` and `D`.

On the uniform-curvature slice `P=1/3`, parameterize the two positive seed
ellipses by ratios `t=B/A` and `u=D/C`. Eliminating `u` from the two fixed
equations produces a resultant containing

```text
(t-1)^2
```

times factors strictly positive for `t>=0`; the remaining fixed equation is
`(u-1)` times a strictly positive polynomial. Thus `t=u=1`, giving only `U`.

## Stability

The uniform point has an exactly zero three-dimensional linearization. All
perturbations enter at quadratic order, so `U` is superattractive.

The flat edge has Fourier coordinate

```text
sigma = (3q-1)/2,    sigma' = sigma^2.
```

Therefore `D` has multiplier zero along the flat edge, while `S` has multiplier
two and is unstable to read-softening.

Likewise the curvature Fourier mode

```text
rho = (3P-1)/2
```

obeys

```text
rho' = rho^2.
```

Near either flat point, curvature width consequently has multiplier two. `D`
is a saddle: stable to qutrit softening within the flat edge but unstable to
curvature. `S` is repelling in every physical inward direction tested.

## Basin census

After 250 iterations:

```text
denominator-48 full simplex grid: 20,825 points
  S:              1
  U:         20,776
  D:             48
  unclassified:   0

uniform Dirichlet interior: 50,000 points
  U:         50,000
  unclassified:   0
```

Random boundary controls used 3,000 points on each of the six edges and four
faces. All 3,000 interior points of the flat edge flowed to `D`; all 27,000
points on the other supports flowed to `U`. Maximum final distance from the
assigned fixed point was `1.78e-14`, and no residual two-cycle was found.

The resulting basin partition is

```text
S basin:  the single sharp vertex S
D basin:  the flat edge r=s=0, excluding S
U basin:  every other tested point of the tetrahedron
```

The first two assignments follow analytically from the squared Fourier maps.
The global `U` assignment is supported by the closed curvature marginal and
the exhaustive grid/random controls; a formal global contraction proof for
the remaining frame ratios has not yet been supplied.

## Physical interpretation

This minimal RG does not contain a nontrivial interior critical point. Generic
curved or noisy positive data lose both curvature bias and phase-frame
sharpness under repeated blocking and flow to the uniform POVM. Exact flatness
defines a measure-zero invariant edge. Along it, every non-sharp read flows to
the flat scalar point, while the perfectly sharp endpoint is itself unstable.

In RG language:

```text
flat sharp S   : UV-like multicritical repeller
flat scalar D  : saddle / flat-edge attractor
uniform U      : generic IR attractor
```

This is a useful conclusion rather than the hoped-for interacting fixed point.
If the CST-to-QG toy model needs persistent macroscopic curvature or quantum
readout, another physically derived ingredient must counter this mixing—for
example inter-block propagation, a scale-dependent source, or a different
canonical instrument. Such an ingredient cannot be inserted merely to obtain
a preferred fixed point; it must pass the existing Bell, covariance and
coherence gates.

## Reproduction

```text
python working/canonical_rg_fixed_symbolic.py
python working/canonical_rg_fixed_basin.py
```

Machine-readable outputs are `canonical_rg_fixed_symbolic.json` and
`canonical_rg_fixed_basin.json`.
