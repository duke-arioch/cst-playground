# Incidence-derived Fibonacci defect transport

## From an assigned unitary to a marked tetrahedron

The abstract rank-two model transported four persistent tau punctures by an
assigned Fibonacci F or braid operator.  The marked model derives that
transport from the local growth incidence.

Consider a boundary 2-to-2 move.  Its new tetrahedron has:

- old fusion channel `x` on one edge;
- new fusion channel `y` on the opposite edge; and
- four persistent tau strands on the remaining edges.

In K4 edge order `(01,02,03,12,13,23)`, the marked closure is

```text
(x, tau, tau, tau, tau, y).
```

The normalized tetrahedron component is

```text
F_yx = sqrt(d_x d_y) {6j}(x,tau,tau,tau,tau,y).
```

For `x,y in {1,tau}` this gives

```text
[[ phi^-1,   phi^-1/2],
 [ phi^-1/2, -phi^-1 ]],
```

the Fibonacci F matrix, to residual `1.11e-16`.  Thus recoupling transport is
not attached arbitrarily to the move: it is the marked local state-sum
amplitude of the legal append-one-tetrahedron event.

## Framed crossings and braid words

A marked positive crossing of two adjacent tau ribbons carries

```text
R = diag(exp(-4 pi i/5), exp(3 pi i/5)).
```

The middle braid generator is the explicit marked event word

```text
tetrahedron flip -> ribbon crossing -> tetrahedron flip,
```

so

```text
B2 = F R F,
B1 = R.
```

The two three-event words in the Yang--Baxter relation agree to
`3.55e-16`; their transported density matrices agree to `3.61e-16`.
Disjoint marked flips commute exactly, while adjacent braids have
noncommutator `1.272020`.

## Embedded rank-two consistency

The marked 2-to-2 move uses the incidence-derived F matrix.  Moves whose
tetrahedra are remote from the strands act trivially on the defect channel.
Tensoring these marked transports with the full-density geometric transfer
gives:

| move | marked strand action | rank | relative residual |
|---|---|---:|---:|
| `1 -> 3` | remote identity | 2 | `9.24e-16` |
| `2 -> 2` | tetrahedral F | 2 | `5.15e-16` |
| vertex-swap `3 -> 1` | remote identity | 2 | `3.33e-16` |
| pillow-return `3 -> 1` | remote identity | 2 | `5.32e-16` |

The marked tetrahedron mixes the two fusion histories by `0.786151`, so the
defect channel is operationally nontrivial.

## What has been achieved

The programme now has an explicit local incidence interpretation:

```text
punctures = endpoints of persistent framed strands;
fusion channel = marked diagonal edge;
F move = legal tetrahedron growth flipping that diagonal;
R move = framed crossing record;
braid coherence = equality of marked growth/isotopy words.
```

This is a geometrically marked realization of the rank-two matter interface,
not merely a free Hilbert-space factor with arbitrary unitary labels.

## Remaining limitation: backreaction

The total marked transfer still factorizes as

```text
geometric transfer tensor categorical defect transport.
```

The geometry selects which topological transport occurs, but its amplitude is
not altered by the defect state.  No geometry/defect entanglement, mass,
dispersion, or curvature response is present.

The next controlled question is therefore narrow and falsifiable: can the
marked tetrahedron amplitude be deformed to a non-factorizing function of the
geometric closure and defect channels while preserving positivity, locality,
and either exact or fixed-channel-renormalized consistency?  Scalar vacuum
rigidity says any successful coupling must use the higher-rank defect algebra,
not a geometry-only weight.

## Reproduction

```text
python working/fusion_defect_embedded.py
```
