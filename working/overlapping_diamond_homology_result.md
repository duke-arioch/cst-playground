# Shared-edge diamond premortem: the naive flux pair is singular

## Proposed sewing test

The next intended model was two four-element Hasse diamonds sharing one edge,
with a covariant trine backreaction instrument assigned to each cycle. Before
sewing the instruments, the premortem required checking whether the two local
alternating fluxes are actually independent coordinates on the fixed-charge
state space.

They are not over `Z3`, so the independent-instrument test was stopped before
construction.

## Shared-edge incidence

Use seven edges

```text
diamond A: (01,02,13,23)
diamond B: (01,04,15,45),
```

with `01` shared. The graph has six vertices and seven edges. Its `Z3`
incidence matrix has rank five, so

```text
dim H1 = 7 - 5 = 2.
```

A natural cycle basis is

```text
c_A = (1,-1,-1, 1, 0, 0,0),
c_B = (1, 0, 0, 0,-1,-1,1).
```

Both vectors lie in the incidence kernel and are independent.

## The analytic obstruction

The obvious local alternating reads use the same vectors as covectors. Their
pairing with the homology basis is

```text
G = [[c_A.c_A, c_A.c_B],
     [c_B.c_A, c_B.c_B]]
  = [[4,1],
     [1,4]].
```

Over `Z3`,

```text
G = [[1,1],
     [1,1]],          rank(G)=1.
```

Consequently the two reads both see the same combination of the two homology
coordinates. The nonzero direction

```text
c_A - c_B
```

is invisible both to vertex incidence charge and to the two naive local flux
reads.

Adding both reads to the incidence matrix raises its rank only from five to
six, not seven.

## Complete fibre enumeration

The exact enumeration agrees with the rank calculation:

| Measurement | Result |
|---|---:|
| edge configurations | `3^7 = 2187` |
| vertex-charge fibres | `3^5 = 243` |
| histories per fixed-charge fibre | `9` |
| distinct naive flux pairs per fibre | `3` |
| histories per naive flux pair | `3` |
| joint `(charge,naive flux pair)` reads | `729`, not `2187` |

Within each charge fibre, `flux_A-flux_B` is fixed by the vertex charges. The
remaining homology trit cannot be assigned an independent local trine outcome.

## Characteristic-15 resonance

The integer determinant is

```text
det G = 16 - 1 = 15.
```

The self-pairing ranks are therefore:

| Characteristic | Rank |
|---:|---:|
| `2` | `2` |
| `3` | `1` |
| `5` | `1` |
| `7` | `2` |
| `11` | `2` |

Both the selected incidence characteristic `3` and the Fibonacci clock period
`5` divide this determinant. This is an exact arithmetic fact of the
shared-edge geometry. Its physical significance is not yet established.

## Interpretation

This does **not** reduce `H1`: the homology still has dimension two. It shows
that the Euclidean-looking identification of a cycle with its own dual
covector becomes degenerate over `Z3` once cycles overlap.

Thus two independent local trine instruments would have been defined on the
wrong outcome space. In particular, their apparent sewing constraint on the
backreaction strength `eta` would not be trustworthy.

The result also exposes a memory issue. A single protected `M2` carries one
observable `Z3` clock direction. It cannot faithfully resolve both independent
`Z3` homology directions through conjugation. A rank-two cycle space therefore
requires either:

1. a geometrically selected dual cohomology basis plus one protected tube
   qubit per independent cycle;
2. a larger joint protected algebra carrying a basis-free representation of
   `Z3^2`; or
3. a gluing constraint showing that only the visible diagonal combination is
   physical and the hidden trit is gauge.

The third option cannot be assumed: the hidden vector is presently a genuine
incidence-kernel history, not a proved gauge redundancy.

## Correct next gate

Before any quantum instrument sewing, classify the dual reads and their
automorphism covariance:

```text
find L with L(c_A,c_B)=I_2,
then test whether L is selected canonically (or at least equivariantly)
by the shared-edge causet and tube framing.
```

If an equivariant dual basis exists, the next model should attach two protected
tube memories and test basis-independent sewing. If it does not, the physical
memory must be enlarged and described without choosing a cycle basis.

Only after that choice is justified can overlapping-cycle consistency be used
to constrain `eta`.

Reproduce with:

```text
python working/overlapping_diamond_homology.py
```

Machine-readable output is in `overlapping_diamond_homology.json`.
