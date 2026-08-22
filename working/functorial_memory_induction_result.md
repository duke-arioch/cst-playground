# Parallel-top functorial-memory theorem

## Statement

Let `P_t` be the causal set with one bottom event, three incomparable middle
events, and `t` incomparable maximal tops, each above all three middle events.
Its undirected Hasse graph is `K_(t+1,3)` and

```text
H1(P_t; Z3) = Z3^(2t).
```

Consider diagonal-character phase-frame memories satisfying:

1. the carrier `C_t` is a subset of the character group `Z3^(2t)`;
2. the causal automorphisms `S3(middles) x S_t(tops)` act affinely and
   covariantly on the carrier;
3. every stem inclusion `P_(t-1) -> P_t` has an equivariant isometric growth
   map;
4. marginalizing the newborn holonomies reproduces the ancestral rank-one
   phase-frame POVM exactly;
5. by naturality and top transitivity, the middle-`S3` action on every
   two-coordinate top block is affine-conjugate to the original theta action.

Then the Hilbert-space dimension obeys

```text
dim H_t >= 3 dim H_(t-1).
```

With the theta base `dim H_1 = 3`,

```text
dim H_t >= 3^t.
```

The product carrier `T^t`, with `T` the three-character theta triangle,
attains equality. Hence

```text
minimal dim H_t = 3^t
```

within this functorial character-memory class.

## Lemma 1: ancestral translate

Write the after-growth character carrier as

```text
C_t subset A_hat x B_hat,
```

where `A_hat = Z3^(2t-2)` contains the ancestral characters and
`B_hat = Z3^2` is the newborn block. Let `C_b` be the fiber at newborn
character `b`.

For old holonomy `u`, the newborn-marginal endpoint is

```text
F_u = (1/|A|) sum_b |v_(b,u)><v_(b,u)|.
```

Exact inheritance through an isometry `J` says

```text
J* F_u J = (1/|A|) |w_u><w_u|,
```

where `w_u` is the ancestral phase vector. The right-hand side has rank one.
Because every summand on the left is positive, for every `b`

```text
J* v_(b,u) = z_b(u) w_u
```

for some scalar function `z_b`.

Index the components of `w_u` by ancestral characters `alpha` in `C_(t-1)`.
The `alpha` component of the preceding equation is

```text
sum_(x in C_b) conjugate(J_(x,alpha)) chi_x(u)
    = z_b(u) chi_alpha(u).
```

After division by `chi_alpha(u)`, Fourier uniqueness on the finite abelian
group says that the Fourier coefficients of `z_b` are independent of
`alpha`. If its coefficient at `delta` is nonzero, then

```text
alpha + delta in C_b
```

for every ancestral character `alpha`. Thus

```text
C_(t-1) + delta subset C_b.
```

At least one such coefficient is nonzero because the growth map is isometric
and the marginal POVM is normalized. Therefore the new carrier contains a
complete translated copy of the ancestral carrier inside one newborn fiber.

This lemma does not require the old POVM to be informationally complete.
Rank-one positivity and Fourier uniqueness suffice.

## Lemma 2: orbit amplification

The affine symmetry group of the theta triangle is `S3`. A direct finite check
shows that its action on all nine points of `Z3^2` has three orbits:

```text
3 + 3 + 3.
```

In particular, every newborn character has an orbit of exactly three points.

Take the ancestral translate supplied by Lemma 1 in the newborn fiber `b`.
Middle-event covariance carries it to a complete ancestral translate in every
fiber belonging to the orbit of `b`. These three fibers are disjoint, and each
contains `dim H_(t-1)` characters. Consequently

```text
dim H_t >= 3 dim H_(t-1).
```

Top-permutation naturality is essential here: it makes the newborn block
affine-conjugate to the already physical theta blocks. Without that condition,
an unrelated degenerate affine action could be assigned to a newborn block,
and the induction would not follow.

## Saturating construction

Take

```text
C_t = T^t,
H_t = (C^3) tensor t,
J_(t-1,t) = I_(3^(t-1)) tensor |+>,
```

where `|+>` is the uniform qutrit state. Each newborn-character fiber is
exactly `T^(t-1)` and has size `3^(t-1)`.

For the three theta characters `tau_i`, Fourier orthogonality gives

```text
sum_(k in Z3^2) |<+|tau(k)>|^2 = 9.
```

The after-growth endpoint has normalization `1/9^t`, so summing the newborn
holonomies produces

```text
9 / 9^t = 1 / 9^(t-1),
```

which is precisely the ancestral endpoint normalization. Thus the rectangular
growth map is isometric and its POVM marginal is exact for every `t`. Since the
unsharp family is affine in `lambda`, the result holds for every `lambda`.

## Machine certificate

The finite inputs and product construction were checked through six tops:

| Tops `t` | `dim H1` | Minimal carrier | Newborn fiber |
|---:|---:|---:|---:|
| 1 | 2 | 3 | 1 |
| 2 | 4 | 9 | 3 |
| 3 | 6 | 27 | 9 |
| 4 | 8 | 81 | 27 |
| 5 | 10 | 243 | 81 |
| 6 | 12 | 729 | 243 |

The affine ranks are exactly `2t`, the theta group has order six with orbit
spectrum `(3,3,3)`, and the Fourier normalization is `9` to machine precision.

## Meaning for CST and S&S

For this infinite family of legal CST stems, the physical memory assignment is
now explicit:

```text
P_t          -> (C^3)^tensor t
top birth    -> append |+>
top relabel  -> permute factors
stem read    -> marginalize newborn holonomies.
```

The state spaces and maps form a covariant directed system over causal growth.
The conserved holonomy is therefore carried by a functorial, dimension-changing
memory rather than by one fixed support. This is a precise toy mechanism behind
the proposed escape from the S&S fixed-support no-go.

The theorem does not select `lambda`, prove uniqueness of all equality
carriers, or cover non-character quantum memories.

## The next causet

Another parallel top would only instantiate the theorem. The smallest new
geometry is instead a **partial top**:

- start from the completed three-branch theta;
- append a maximal event above only two of the three middle events.

This legal move adds one independent cycle rather than two. More importantly,
the final causet has two incomparable tops with different pasts: one sees all
three middle events and one sees only two. They can be born in either order,
creating a genuine commuting diamond of natural labelings.

That mixed diamond is the next physical gate. Its growth maps cannot be pure
qutrit append operations; they must relate and potentially entangle existing
memory sectors. Requiring the two birth orders to give the same final
instrument is the first plausible constraint on an interaction and on the
still-free `lambda`.

Reproduce the finite certificate with:

```text
python working/functorial_memory_induction.py
```
