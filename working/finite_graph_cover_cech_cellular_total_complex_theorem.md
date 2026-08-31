# Finite graph-cover Čech–cellular total-complex theorem

## Theorem

Let `G` be a finite graph covered by finite subgraphs `{U_i}_{i in A}`.  For
every ordered index set

```text
J={i_0<...<i_p},
```

write

```text
U_J=U_i0 intersection ... intersection U_ip.
```

Over any field `k`, form the double complex

```text
C_pq = direct_sum_(|J|=p+1) C_q(U_J;k),
```

where graph cellular degree `q` is zero or one.  Let the horizontal
differential be the alternating Čech boundary and the vertical differential
be the cellular boundary.  On total degree `n=p+q`, take

```text
d = partial_cellular + (-1)^q partial_Cech.
```

Then the augmentation

```text
Tot(C_pq) -> C_*(G;k)
```

is a quasi-isomorphism.  Consequently

```text
H_n(Tot(C_pq)) ~= H_n(G;k)
```

for every `n`.

For a graph union, this means

```text
H0(Tot)=H0(G),
H1(Tot)=H1(G),
Hn(Tot)=0 for n>=2.
```

Thus the full finite conserved-flow descent archive is the homology of the
Čech–cellular total complex.  All seam coordinates and all relations among
them are existing chains of cell intersections with canonical inclusion and
cellular-boundary maps; no independent seam primitive is required.

## Proof

The Čech construction decomposes simplex by simplex.  Fix one graph cell
simplex `sigma`, meaning either a vertex or an edge of `G`, and let

```text
A_sigma={i in A : sigma lies in U_i}.
```

Because `{U_i}` covers `G`, this membership set is nonempty.  In fixed
cellular degree, the summands containing `sigma` form the augmented simplicial
chain complex of the full simplex on vertex set `A_sigma`:

```text
... -> direct_sum_(|J|=3,J subset A_sigma) k
    -> direct_sum_(|J|=2,J subset A_sigma) k
    -> direct_sum_(|J|=1,J subset A_sigma) k
    -> k -> 0.
```

The augmented chain complex of a nonempty simplex is exact.  Taking the direct
sum over all graph vertices or all graph edges shows that every augmented
horizontal row

```text
... -> C_2q -> C_1q -> C_0q -> C_q(G) -> 0
```

is exact.

Filter the augmented total complex by cellular degree.  Its horizontal-row
homology vanishes, so the augmentation has acyclic cone and is a
quasi-isomorphism.  Equivalently, the horizontal spectral sequence collapses
to `C_*(G)` in Čech degree zero.  This proves the result.

The sign

```text
d = partial_cellular + (-1)^q partial_Cech
```

ensures the commuting cellular and inclusion maps anticommute in the total
differential, hence `d^2=0`.

## Three-cell form

For three cells `U_0,U_1,U_2`, write pairwise intersections `I_ij` and triple
intersection `I_012`.  The total groups are

```text
T3 = C1(I_012),

T2 = C1(I_01) direct_sum C1(I_02) direct_sum C1(I_12)
     direct_sum C0(I_012),

T1 = C1(U_0) direct_sum C1(U_1) direct_sum C1(U_2)
     direct_sum C0(I_01) direct_sum C0(I_02) direct_sum C0(I_12),

T0 = C0(U_0) direct_sum C0(U_1) direct_sum C0(U_2).
```

The triple terms are not optional.

### Triple `C0`

A triple-shared vertex occurs in all three pairwise allocation ledgers.  Its
Čech boundary

```text
[012] -> [12]-[02]+[01]
```

relates those pairwise coordinates.  Omitting `C0(I_012)` generally leaves
excess total `H1`.

### Triple `C1`

A triple-shared edge occurs in all three pairwise shared-edge relation
spaces.  Its total differential combines the same alternating Čech boundary
with its cellular endpoint boundary.  Omitting `C1(I_012)` generally leaves
spurious total `H2`.

Thus pairwise mapping-cone consistency does not imply three-way descent.
Triple-overlap chains supply the coherence among the pairwise relations.

## Recovery of earlier results

- With two cells, the total complex is the C42 mapping cone.
- With vertex-only intersections, all intersection `C1` groups vanish and the
  complex reduces to the C41 component-sensitive incidence multinerve.
- The empty-triangle C39 cover has no triple column and retains its nerve
  cycle.
- The filled-triangle C40 cover has triple `C0`, whose Čech boundary kills
  that cycle.
- Shared-edge cycles and disconnected components reproduce the C42
  `H1(I)` relation and `reduced_H0(I)` seam terms.

## Finite three-cell certificate

The machine gate generates all connected membership-labelled overlap cores
through three shared vertices.  Each shared vertex belongs to one of the
three pairs or to all three cells.  Each possible edge is absent or assigned
to any pair/triple membership compatible with its endpoints.  Each cell is
independently given zero or one private cycle.

The resulting census contains:

```text
515 overlap configurations,
4,120 private-cycle branches,
467 configurations where pairwise cones alone overcount H1,
98 configurations where omitting triple C1 leaves spurious H2.
```

For every branch:

- all cells and their union are connected;
- `d1 d2=0` and `d2 d3=0`;
- `H0(Tot)=k`;
- `H1(Tot)=H1(G)`;
- `H2(Tot)=H3(Tot)=0`.

All 17 registered tests pass with zero exact failures.  Named controls include
a triple vertex, triple-shared edge, triple-shared path and cycle, pairwise
edges on triple vertices, an empty-triple pairwise-edge triangle, and mixed
pair/triple edge membership.

See
[support_three_cell_shared_chain_cech_total_complex_gate_result.md](support_three_cell_shared_chain_cech_total_complex_gate_result.md).

## Physical interpretation and scope

The theorem closes **finite graph-chain kinematic descent**.  Given a cover,
it specifies exactly which local conserved-flow coordinates, overlap seams,
and higher-overlap relations constitute the global archive.  It neither adds
nor selects physical degrees of freedom.

The theorem applies to any finite number of graph cells and arbitrary shared
vertex/edge subgraphs.  It is a statement about chain kinematics.  It does not
derive the cover from CST growth, select an inner product or state, construct
quantum comparison phases, trigger publication, determine endpoint dynamics,
or imply a continuum metric or Einstein equations.
