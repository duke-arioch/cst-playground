# Pointed hexagon obstruction and the forced twisted-qutrit sector

## Scalar pointed hexagon test

Take the certified associator on `G=Z3^3`,

```text
alpha_j(g,h,k) = omega^(-g_F Omega_j(h_support,k_support)).
```

A pointed braiding assigns one scalar `c(x,y)=omega^r(x,y)` to every ordered
pair of group elements.  In exponent form, the two hexagons require

```text
r(x,y+z)-r(x,y)-r(x,z)
  = a(y,x,z)-a(x,y,z)-a(y,z,x),

r(x+y,z)-r(x,z)-r(y,z)
  = a(x,y,z)+a(z,x,y)-a(x,z,y).
```

There are 729 scalar `R` entries and 39,366 hexagon equations.

## Two-equation no-go certificate

The left side of the first equation is symmetric under `y <-> z`.  Set

```text
x=F,    {y,z}={P,Q}.
```

For orientation `j`, the two right sides are

```text
(F,P,Q):  +j,
(F,Q,P):  -j.
```

They can agree only for `j=0`.  This is an exact contradiction for arbitrary
`U(1)` scalar phases, not merely for cube-root-valued guesses.

The complete finite audit agrees:

```text
j=0: first/second exchange violations       0 / 0
j=1: first/second exchange violations   11232 / 11232
j=2: first/second exchange violations   11232 / 11232.
```

The trivial sector has the explicit solution `r=0`, which satisfies all 39,366
equations.  Neither nonzero orientation sector admits a scalar pointed
braiding.

## What the no-go means

The pentagon result remains valid.  The failure says that its nontrivial
3-cocycle cannot be completed to a **braided pointed** category with only
one-dimensional simple sectors.  This is the categorical expression of the
nonzero alternating tricharacter found in the previous test.

It does not exclude operator-valued crossings.  The qutrit Weyl realization
was already non-pointed, so its correct completion must include projective
multi-dimensional sectors and specify their fusion spaces.

## Slant cocycle and the qutrit

Fix the full-top generator `F`.  Slanting the associator produces a multiplier
on the support subgroup `Z3^2`:

```text
beta_j(x,y) = alpha_j(F,x,y) = omega^(-Omega_j(x,y)).
```

All `9^3=729` projective 2-cocycle equations pass exactly.  Its commutator is

```text
beta_j(x,y)/beta_j(y,x) = omega^(Omega_j(x,y)),
```

whose radical contains only `(0,0)`.  Thus the multiplier is nondegenerate.

An explicit projective representation is

```text
U_j(a,b) = omega^(j a b) X^a Z^(-j b).
```

Across both orientation sectors:

```text
projective multiplication residual       1.89e-15
projective commutator residual            1.40e-15
span rank of the nine U_j(a,b) operators  9.
```

The nine operators therefore span the complete matrix algebra `M3(C)`.  Its
irreducible module is uniquely three-dimensional up to equivalence.

There is also a short lower-bound proof.  If

```text
U_P U_Q = omega^j U_Q U_P
```

in dimension `d`, determinants imply `omega^(j d)=1`.  For nonzero `j`, three
divides `d`.  The displayed qutrit attains the minimum `d=3`.

## Interpretation

This is a strong internal convergence:

1. functorial CST inheritance forced qutrit memory for each full theta top;
2. mixed-support coherence produced a nontrivial `Z3^3` associator;
3. that associator forbids one-dimensional pointed braiding;
4. its slant cocycle independently forces a minimal qutrit projective sector.

The qutrit is therefore not merely a convenient implementation of the Weyl
connection.  It is the minimal irreducible carrier required by the certified
cohomology class.

The two sectors remain complex conjugates.  Reflection must exchange them or
the theory must supply an orientation selector.

This still does not derive gravity or `lambda`.  It identifies a coherent
topological quantum sector naturally compatible with the CST memory law.

## Next gate

This gate is complete.  The center contains 105 simple sectors: 27 electric
charges and 78 qutrit dyons.  Explicit projective operators pass all 76,545
center half-braiding hexagons per orientation, and the fusion, spin, modular-S,
and Verlinde audits all close.  The neutral full-flux qutrit generates an
eleven-object Heisenberg Tannakian Lagrangian sector.  The remaining local
question is whether CST growth selects that neutral topological-spin extension
or leaves the three central labels as extra superselection data.

Machine sources and certificates:

- `support_pointed_hexagon.py`
- `support_pointed_hexagon.json`
- `support_twisted_qutrit_sector.py`
- `support_twisted_qutrit_sector.json`
- `support_twisted_center.py`
- `support_twisted_center.json`
