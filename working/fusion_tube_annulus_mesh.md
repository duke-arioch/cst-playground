# Explicit annular-mesh replication of the tube algebra

The categorical reconstruction can be represented by a literal minimal
annulus.  Take a rectangle, identify its side edges, and split it by one
diagonal.  The resulting oriented cell mesh has

```text
V/E/F = 2/4/2,  chi = 0,
boundary loops X,Y,
internal seam A and diagonal c.
```

Its face words are

```text
X c A^-1,
Y^-1 c^-1 A.
```

Fibonacci face admissibility says exactly that `c` is a common output of
`A*X` and `Y*A`.  Exhaustive labeling therefore gives exactly the seven tube
basis elements.

The implementation uses explicit face/edge flags and three involutions.
Half-edge slots, rather than vertex equality, match the two ends of loop
edges; this is the same discipline that removed pseudo-automorphisms from the
torus calculations.

Stacking two annuli glues the intermediate boundary loop and produces

```text
V/E/F = 3/7/4,  chi = 0,
boundary loops X,Z.
```

Three normalized tetrahedral flips reduce this four-triangle annulus to the
minimal two-triangle interface.  Across all ordered tube pairs there are 34
nonzero output channels.  The resulting complete multiplication tensor agrees
with `fusion_tube_geometric_reconstruction.py` to `3.331e-16`.

Thus the seven tubes are simultaneously:

- fusion-Hom basis morphisms;
- elements of the reconstructed star algebra; and
- admissibly labeled explicit annular interface meshes.

## Reproduction

```powershell
python working/fusion_tube_annulus_mesh.py
```

