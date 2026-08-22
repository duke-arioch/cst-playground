# Classified decorated-diamond decoherence kernel

## Question

Can the minimal CST diamond carry a normalized, strongly positive quantum
measure on decorated histories without choosing a final archive projector or
adding a continuous interference parameter?

The histories are

```text
(o,g),  o in {AB,BA},  g in G = Z3 x Z3,
```

where the two orders have the same conserved final interface `g`. The legal
conditional diagonal is `p_g/2` per order, and conservation permits an
off-diagonal only between histories with the same `g`:

```text
D[(0,g),(1,g)] = p_g z(g)/2.
```

## Classification

Treating `z` as a covariant archive Gram overlap makes it a normalized
positive-definite function on `G`. Finite-group Bochner theory therefore
writes it as a convex mixture of characters. `S3` covariance and antiunitary
conjugation reduce the dual characters to three orbits:

```text
O0 = {(0,0)}
O2 = {(1,2),(2,1)}
O6 = {(0,1),(0,2),(1,0),(1,1),(2,0),(2,2)}.
```

For the retained-information probability family at every finite scale `s`,
the expectations of the three orbit averages are exactly

```text
(1, exp(-s), 0).
```

Normalization of the decoherence functional requires `E_p[z]=0`. Because
the orbit weights are nonnegative, this forces all Fourier weight onto `O6`:

```text
z(0,0) = 1
z(1,1) = z(2,2) = -1/2
z(g) = 0 otherwise.
```

Thus the finite-scale kernel has no adjustable modulus. This is stronger
than finding one numerical solution: it classifies the full symmetric
positive-definite ansatz and selects a unique member.

## Gate results

The full `18 x 18` kernel was tested at scales `0.10, 0.57, 2.00` and
`lambda=0.20,0.80`:

```text
maximum constraint residual       5.72e-17
minimum eigenvalue               -6.94e-18  (roundoff zero)
normalization residual            0
off-interface coherence           0
spectator marginal residual       0
finite-scale selected orbit       O6 in all six cells
```

Hermiticity, the legal diagonal, order exchange, `S3` covariance, grade-2
additivity, parent pullback and an unread diagonal-spectator test all pass.

The result is genuinely nonclassical on the decorated event algebra. When
the two orders are coarse-grained at fixed `g`, the quantum/classical measure
ratio is

```text
2    for g=(0,0)
1/2  for g=(1,1),(2,2)
1    for the other six sectors.
```

The enhancement and suppression cancel in the sum over `g`, so the
undecorated geometry marginal is unchanged.

## What passed, and what did not

This is the first parameter-free interference kernel in this line that does
not come from coherently erasing an orthogonal record. It lives directly on
decorated cylinder histories, respects the conserved interface, and survives
the local positivity, symmetry, normalization and spectator gates.

It is not yet a quantum growth law for geometry. At this stage it proves
nonclassical redistribution among decoration sectors only. It therefore
opens the decorated-cylinder route around the assumptions behind the
classical S&S obstruction, but it does not yet demonstrate geometric
backreaction or a full escape from that obstruction.

There is also a precise infrared caveat. At the exactly uniform archive
fixed point the orbit expectations become `(1,0,0)`, so both `O2` and `O6`
obey normalization. The selected `O6` branch has a continuous limit from
every finite scale, but algebraic uniqueness is lost at the endpoint;
continuity is then an additional selection criterion.

## Next gate

Sew two diamonds sharing an interface and require one global decoherence
functional to reproduce both one-diamond kernels under every legal pullback.
That test must include strong positivity, path-independent coarse-graining,
register-aware quantum Bell causality and a disjoint-spectator control. Only
if that passes should the kernel be coupled to alternative geometric children
to ask whether decoration interference can change their relative growth
weights.

Reproduction:

```text
python working/decorated_diamond_decoherence_kernel.py
```
