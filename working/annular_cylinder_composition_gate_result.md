# Composition of the minimal causal annulus

## Verdict

Two minimal causal annuli do not compose to another two-dimensional annular
order complex. Their Poset pushout produces a pure three-dimensional complex
with

```text
bulk Betti numbers       (1,1,0,0)
boundary Betti numbers   (1,2,1).
```

Thus composition has solid-torus homology and torus-boundary homology. This is
a new structural bridge to the independently constructed layered solid tori,
but homology alone is not a homeomorphism or Turaev-Viro certificate.

## Exact composition

The future `K2,2` boundary of the first eight-event cylinder can be identified
with the past `K2,2` boundary of the second in four order-preserving ways. Every
gluing gives

```text
events                         12
order-complex simplices        12,36,36,12
maximal tetrahedra             12
causal height                  4
codimension-one incidences     1 or 2
bulk Euler characteristic      0
boundary Euler characteristic  0.
```

The dimension increase is caused by new transitive four-chains. It is genuine
causal composition, not a numerical artifact.

## Marked versus unmarked seams

If the output boundary is retained only as an unlabelled interface, every
gluing is isomorphic to every other while the complete past boundary is fixed.
The apparent shift is then gauge.

If both outer boundaries are fixed pointwise, the four composites are mutually
distinct. Their seam actions form

```text
V4 = C2 x C2
```

with element orders

```text
1,2,2,2.
```

This marked/unmarked distinction is exact, not interpretive.

## Cube-root obstruction

All cube-root-valued multiplicative characters of the marked seam group were
exhausted. The only solution is the trivial character.

Equivalently, every nonidentity seam has order two, while a nontrivial cube
root has order three. A functorial phase must respect both orders and is
therefore one.

So the minimal four-cycle cylinder cannot generate the `Z3` topological-spin
phase even if every boundary point is made durable.

## Consequence

This gate provides two useful results:

1. causal composition naturally raises the order-complex dimension and lands
   on solid-torus homology;
2. an order-three twist requires a larger boundary interface whose oriented
   seam group contains `C3`.

That observation uniquely motivates the six-cycle crown tested next.

Reproduction:

```text
python working/annular_cylinder_composition_gate.py
```

Machine-readable output is in `annular_cylinder_composition_gate.json`.
