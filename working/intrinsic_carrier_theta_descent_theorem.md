# Intrinsic-carrier theta descent theorem

## Verdict

The intrinsic 24-character `F3^2` carrier passes the operational continuity
test with the earlier theta-qutrit observers, but fails literal continuity
with their old four-path `M4` sewing carrier.

> **Subsequent D57/C60 extension.** At five branches, the absolute intrinsic
> minimum has 40 states but no support-local four-branch sector. The unique
> minimum compatible with this theorem on all five faces has 120 states and is
> their disjoint `S5`-covariant induced sum. All twenty three-level Haar
> squares commute with parent-face provenance retained. See
> `k25_intrinsic_carrier_tower_theorem.md`.

The distinction is exact:

```text
chosen linear section:
    sometimes gives 24 distinct local characters,
    never causal-S3 equivariant;

canonical Haar marginal:
    gives eight covariant copies of the old M3 observer,
    sews naturally on overlaps;

literal old M4 subcarrier:
    absent for every scalar decoration read.
```

Thus the 24-state carrier does not merely discard the old construction.  It
retains its local readable content while replacing the coordinate-dependent
global scaffold.

## 1. The independently intrinsic local problem

For a theta graph `K_(2,3)`, the full decoration holonomy has character module

```text
V_3 = F3^2 tensor F3^2,
dim_F3 V_3 = 4.
```

The joint internal/causal group is

```text
GL(2,3) x S3,
order = 48 x 6 = 288.
```

Its exact character-orbit sizes and linear-span dimensions are

```text
(1,0), (8,2), (24,4), (48,4),
```

with affine ranks `0,2,4,4`.  The finite-field cocycle calculation gives

```text
dim Z^1 = 4,
dim B^1 = 4,
dim H^1 = 0.                                  (1)
```

Unlike the full-core module, this local module is reducible in characteristic
three, so (1) alone is not a minimum proof.  The size-eight orbit spans the
unique proper nonzero invariant subspace `T`, of dimension two: any invariant
subspace containing a vector outside `T` contains an orbit spanning all four
dimensions.  The translation stabilizer of a projectively covariant character
set is invariant, so it is `0`, `T`, or the whole module.  In the `T` branch,
the set is a union of nine-point `T`-cosets; affine faithfulness in the
two-dimensional quotient needs at least three quotient points and therefore
at least 27 characters.  In the zero-stabilizer branch, (1) translates the set
to a literal orbit union, whose minimum faithful orbit has size 24.  The
whole-module branch is not a proper carrier.  Hence the intrinsic local
projective minimum is exactly 24.

## 2. Why restriction through a section is not natural

Deleting any one branch gives a surjection

```text
q : H^1(K_(2,4);F3) -> H^1(K_(2,3);F3).
```

It has nine linear right inverses `s`.  Exhaustively projecting the 24 global
characters through all nine gives the same census on each of the four theta
subgraphs:

| distinct projected characters | number of sections |
|---:|---:|
| 16 | 3 |
| 17 | 3 |
| 24 | 3 |

The last three projections are coordinate-equivalent to the local intrinsic
24-orbit.  This proves existence of a favorable extension convention, but not
naturality.  The stronger intertwining equations

```text
rho_4(g) s = s rho_3(g),       g in S3              (2)
```

have no solution among the nine sections.  The exact sequence is nonsplit as
an `F3[S3]` module.  This is also why choosing a seemingly harmless value for
the missing branch changes the character count.

The obstruction is especially intelligible in characteristic three.  A
permutation-symmetric extension would normally assign the missing branch the
average of the three retained branch phases; division by three is unavailable
over `F3`.  Equation (2), rather than that mnemonic, is the theorem.

No result below uses a section as physical structure.

## 3. Canonical Haar marginalization

Let `E_h` be C58's 729-outcome phase frame on the 24-state carrier.  For a
theta restriction `q`, define

```text
E_y^(3) = sum_(h:q(h)=y) E_h.                  (3)
```

Each fiber contains nine full-core holonomies.  Equation (3) is independent
of a right inverse and is the ordinary conditional expectation over the
missing `F3^2` holonomy.

For every theta subgraph, the resulting 81-outcome POVM is exactly normalized
and decomposes the carrier into

```text
C^24 = direct_sum_(u in F3^2\{0}) H_u,
dim H_u = 3.                                   (4)
```

Within each `H_u`:

- the three character differences have affine rank two;
- all eight nonzero differences are rank-one matrices with the same internal
  decoration direction `u`;
- the 81 labeled effects contain nine distinct operators, each repeated nine
  times;
- merging only these exactly identical effects gives the previously certified
  nine-outcome theta-qutrit phase frame.

Consequently the generated local observable algebra is

```text
A_theta = direct_sum_(u != 0) M3,
dim A_theta = 8 x 9 = 72.                      (5)
```

The raw effect span has dimension 25; products recover the full algebra (5).
Internal `GL(2,3)` acts transitively on the eight nonzero `u`, so (4) does not
select a decoration axis.  A preferred old qutrit appears only after a sector
is physically recorded or conditioned; before that, the intrinsic object is
the covariant bundle of all eight.

This is operational recovery, not a unitary identification with the
irreducible 24-character local orbit from Section 1.  The two have the same
Hilbert dimension but different holonomy spectra.  Conflating them would
erase the central sector record in (4).

## 4. Exact overlap sewing

Take the established overlapping theta charts on branches `012` and `123`.
Their two decompositions (4) define an `8 x 8` intersection matrix.  Its exact
entry census is

```text
48 zeros,
 8 ones,
 8 twos,
```

and every row and column sums to three.  A nonzero intersection occurs only
when the two decoration labels have the same projective line

```text
[u] in P1(F3).
```

The bipartite incidence graph therefore has four connected components, one
per projective decoration direction.  Each component contains six carrier
states.  Because each theta algebra supplies all matrix units inside each of
its three-state blocks, connected overlap generates all matrix units within
each six-state component:

```text
<A_012,A_123> = direct_sum_([u] in P1(F3)) M6,
dimension = 4 x 36 = 144.                      (6)
```

Marginalizing either theta POVM again to the shared `12` cycle agrees with
direct marginalization from the 729-outcome global frame.  The numerical
residual is `5.888e-17`; algebraically this is finite-sum Fubini associativity.

Equations (5)--(6) give a new, intrinsic sewing picture:

```text
oriented decoration covectors u label local M3 blocks;
projective axes [u]={u,-u} label two-chart M6 sectors.
```

The second chart does not merely duplicate the first.  It joins the `u` and
`-u` qutrit contexts inside their common projective-axis sector.

The calculation is not special to the displayed pair.  All six pairs among
the four theta subgraphs have the same intersection census and generate the
same `M6^4` algebra.  Adding all four charts still leaves four connected
six-state components and algebra dimension 144.  Hence the projective-axis
center is stable under the complete theta cover of `K_(2,4)`.

## 5. Exact failure of old M4 continuity

For every nonzero scalar internal read, the 24 weights restrict to seven
scalar characters with multiplicities

```text
6,3,3,3,3,3,3.
```

Exhausting every projective translation of the old four-character path
simplex finds no containment.  The maximum overlap is only

```text
3/4.                                             (7)
```

Thus the old global `M4` character carrier is not a subcarrier of the
intrinsic 24 construction.  Equation (7) is narrower than a no-go for every
abstract quantum channel or compression: it rules out the physically relevant
character-equivariant inclusion used by the old phase-frame construction.

## 6. What this decides about 24 versus 241

The former continuity fork can now be priced more precisely:

```text
24 states:
    preserves every old local M3 readable algebra through canonical
    Haar descent;
    replaces the old M4 global scaffold by the intrinsic M6^4 overlap algebra.

241 states:
    required only if the entire coordinate-dependent old C x C / M4-style
    global character frame must survive as a literal subcarrier.
```

Nothing derived requires the second criterion.  The first is the stronger
operational result: a local observer and its overlap consistency survive
without preserving the auxiliary carrier by which they were first found.

This does not yet prove arbitrary-cover descent.  It makes that question
well-posed: test whether Haar conditional expectations on a larger cover form
a compatible tower and whether their generated algebras are indexed by
projective decoration data in the same way.

## 7. Programme status

The exact representation statement is recorded as `D56 derived_contract`:

> The four full-to-theta restriction sequences are nonsplit under causal
> `S3`; only three of nine non-natural sections reproduce the intrinsic local
> 24-orbit, and no scalar restriction contains the old M4 character simplex.

The phase-frame consequence is recorded separately as
`C59 conditional_extension` because it inherits C58's chosen uniform
fiducial:

> Canonical Haar marginalization of C58 gives eight internally covariant M3
> observer sectors on every theta chart, exact shared-cycle Fubini descent,
> and a two-chart `M6^4` overlap algebra.

Neither statement selects a publication trigger, a geometry postprocessing,
an append amplitude, or a cosmological state.

## Premortem and certificate

The seven premortem checks are clean with one explicit scope limit: the result
is a finite `K_(2,4)` theorem, not an arbitrary-cover theorem.  The gate keeps
chosen-section existence separate from natural marginal descent, coarsens
outcomes only when their effect operators are identical, and reports the M4
failure without upgrading it to a no-go for arbitrary compressions.

`support_intrinsic_carrier_theta_descent_gate.py` exhausts all four theta
subgraphs, all nine sections of each restriction, the exact local joint group
and cocycle system, all Haar-marginal blocks and effect signatures, the two
chart incidence graph, shared-cycle Fubini descent, and all scalar M4 reads and
translations.
