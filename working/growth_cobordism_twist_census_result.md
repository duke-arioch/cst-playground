# Minimal height-three growth-cobordism census

## Verdict

The first append-only `K2,2 -> K2,2` height-three candidate is **not** a
cylinder and does not induce a holonomy transfer or Dehn twist.

The obstruction is exact:

```text
the completed order complex is the octahedral S2, not an annulus.
```

This rules out the minimal construction. It does not rule out every larger
growth cobordism.

## Preregistered gate

The test deliberately precedes every phase fit. A candidate must provide:

1. two isomorphic and disjoint cyclic interfaces;
2. a cylindrical order complex;
3. an allowed `(h_in,h_out)` relation that is the graph of an invertible map;
4. covariance under newborn relabelling and irrelevant spectators;
5. only then, an operator that can be compared with the rank-four modular
   vacuum orbit.

The interface markings are explicit modelling inputs. No boundary
identification or framing is silently supplied.

## Unique minimal history

Begin with

```text
{0,1} < {2,3}
```

and require two newborn maximal events to make the next isomorphic cycle

```text
{2,3} < {4,5}.
```

Exhausting all precursor down-sets leaves one history:

```text
precursor(4) = {0,1,2,3}
precursor(5) = {0,1,2,3}, with 4 and 5 incomparable.
```

There are two natural orders of the newborn pair and one unlabelled final
causet. Thus the census does not choose one convenient sequence from a larger
family.

## The order complex closes into a sphere

The complete order complex has

```text
C0, C1, C2                 = 6, 12, 8
rank boundary_1            = 5
rank boundary_2            = 7
Betti numbers (b0,b1,b2)   = (1,0,1)
Euler characteristic       = 2
boundary edges             = 0
```

Every edge belongs to two triangles, and every vertex link is a four-cycle.
This certifies a closed two-manifold; the Betti numbers and Euler
characteristic identify it as the octahedral sphere.

The two marked `K2,2` cycles are graph-isomorphic, but they share vertices
`2,3` and neither is a topological boundary component. Calling them the ends
of a cylinder would therefore add structure that the causet does not contain.

## Exact holonomy relation over Z3

Both marked loops are 1-cycles and both are boundaries of 2-chains. For a
general edge connection with curvature, restriction to their two holonomies
has rank two:

```text
allowed (h_in,h_out) pairs       = all 3^2 = 9
connection gauge classes         = 3^7
gauge classes per pair           = 3^5
```

Hence the output holonomy is not determined by the input holonomy.

In the flat sector, `H1=0` makes every flat connection pure gauge:

```text
flat gauge classes               = 1
allowed flat pair                = (0,0)
```

Thus curvature gives two independent reads, while flatness erases both. In
neither case does one holonomy trit propagate through the construction.

This uses flatness only as a controlled subcase. Earlier work proved that CST
overlap coherence supplies a Bianchi identity but does **not** force flatness.

## Covariance and negative controls

Exchanging the two newborns fixes the complete old causet and its marked cycle
pointwise, but reverses the chosen orientation of the output cycle. Therefore
the unlabelled history does not determine an oriented output marking.

Adding an isolated spectator changes only `b0`; it leaves both the cycle test
and the rank-two holonomy restriction exactly unchanged.

There is also no append-only inverse history. Reversing the interpretation of
the two marked loops still gives the same full nine-pair relation, not an
inverse transfer operator.

## Modular target control

The independently generated vacuum-orbit ranks remain

```text
D(Z3)       : 2 -> 3 -> 4 -> 4
D(Z3 x Z3)  : 2 -> 3 -> 4 -> 4
```

The rank-four ceiling is therefore sound. This minimal causet produces no
operator to compare with it; inserting the existing character phase by hand
would merely restore the Wilson cylinder already certified earlier.

## Consequence

The tempting statement

```text
height three supplies triangles, therefore it supplies a framed cylinder
```

is false in the first exact case. Here the triangles close the prospective
tube into a sphere.

The next honest construction must start from a causet whose order complex is
certifiably annular with two disjoint boundary components. The key gate then
remains whether an unlabelled append-only history determines a nontrivial
relative boundary marking. If the twist exists only after choosing that
marking externally, it is not CST-derived.

Reproduction:

```text
python working/growth_cobordism_twist_census.py
```

Machine-readable output is in `growth_cobordism_twist_census.json`.
