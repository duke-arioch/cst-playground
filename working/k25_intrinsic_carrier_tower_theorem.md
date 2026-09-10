# K_(2,5) intrinsic-carrier tower theorem

## Verdict

Absolute minimum dimension is not compatible with causal restriction.  The
minimum intrinsic carrier at five branches has 40 states, but none of its
characters is supported on a four-branch face.  The unique minimum carrier
that contains the certified 24-state `K_(2,4)` carrier naturally on every face
has **120 states**:

```text
H_120 = direct_sum_(five four-branch faces F) H_24(F).          (1)
```

The five summands are not added bookkeeping.  Each character intrinsically
has one minimal four-branch support, which at `n=5` is equivalently the face
obtained by omitting one branch.  `S5` permutes the five sectors.  The later
rank-six calculation shows that unique parent-face provenance is special to
this rank; minimal four-branch support is the general invariant.

The 120-state carrier retains the good coherent structure: its invariant
commutant is Abelian with eleven sectors, its uniform phase read is normalized
and informative, and all twenty

```text
K_(2,5) -> K_(2,4) -> K_(2,3)
```

Haar squares commute exactly when the parent-face provenance is retained.

## 1. Exact five-branch character classification

The full five-branch holonomy-dual module is

```text
V_5 = F3^2 tensor F3^4,
dim_F3 V_5 = 8.
```

Internal decoration charts and causal branch permutations act through

```text
GL(2,3) x S5,
order = 48 x 120 = 5,760.
```

The action has twelve exact character orbits:

```text
1, 40, 80, 80, 120, 480, 480, 720, 720, 960, 1440, 1440.       (2)
```

Every nonzero orbit linearly and affinely spans all eight dimensions.  The
module is therefore irreducible.  The exact generator-and-relation cocycle
calculation gives

```text
dim Z^1 = 8,
dim B^1 = 8,
dim H^1(GL(2,3)xS5,V_5) = 0.                                  (3)
```

As in D55, every proper projectively covariant character set has trivial
translation stabilizer and (3) translates it to a literal union of the
orbits (2).  The absolute proper faithful projective minimum is consequently
the unique 40-state orbit.

## 2. Why the 40-state minimum fails locality

For a four-branch face `F`, restriction gives

```text
q_F : H^1(K_(2,5);F3^2) -> H^1(F;F3^2).
```

Haar marginalization groups carrier characters by their value on the
two-trit kernel of `q_F`.  For the 40-state orbit, every one of the five faces
has the block census

```text
8 blocks x 5 states,
zero-complement block: absent.                                 (4)
```

Thus every 40-carrier character reads the omitted branch.  No nonzero sector
is supported entirely on `F`, and no compression of the canonical support
type can reproduce D55's four-branch carrier.  This is an exact failure of
the named locality criterion, not a claim that the 40-state representation
is mathematically invalid.

The failure proves that the rule

```text
choose the smallest intrinsic carrier independently at each rank
```

is not functorial.

## 3. Classification of the support-natural minimum

A `K_(2,5)` carrier is called support-natural at this step when, for every
four-branch face, one constant-complement Haar block contains a projective
copy of D55's 24-character carrier.  Common translation of the global carrier
only translates the block key and its local characters, so this condition is
projectively well-defined.

Exhausting every orbit in (2), every local character translation, and every
invariant orbit union of total size at most 120 gives one answer:

```text
minimum support-natural dimension = 120,
unique minimum = the transitive rank-one orbit of size 120.     (5)
```

On each face its Haar blocks have sizes

```text
24 once, at zero complement character;
12 eight times, at the eight nonzero complement characters.    (6)
```

The 24-state zero block projects literally—without translation or coordinate
repair—to D55's intrinsic carrier.  Across the five faces, these blocks are
pairwise disjoint and every one of the 120 characters belongs to exactly one.
All 120 branch permutations carry the sector of face `F` to the sector of the
permuted face with zero failures.  Equations (1), (5), and (6) are therefore
an induced-representation statement, not a choice of preferred face.

This changes the candidate principle:

```text
not: minimum capacity independently at each rank;

but: minimum capacity compatible with support-local induction and descent.
```

## 4. The 120-state invariant algebra

The transitive permutation representation on the 120 weights has eleven
ordered-pair orbitals.  All orbital matrices are Hermitian and commute, so

```text
End_(GL(2,3)xS5)(C^120) = center,
dimension = 11.                                                (7)
```

Its multiplicity-free sector ranks are

```text
1, 3, 4, 5, 5, 12, 15, 15, 16, 20, 24.                         (8)
```

They sum to 120.  The noncommutative multiplicity obstruction that rejected
the frame-relative tensor carrier therefore remains absent after imposing
tower naturality.

## 5. Conditional coherent phase frame

Let `w_1,...,w_120` be the tower weights and

```text
|s> = 120^(-1/2) sum_i |w_i>.
```

For each of the 6,561 full five-branch holonomies, use the same character
orbit construction as C58.  The twelve holonomy orbits have the sizes in (2).
Their summed effects:

- normalize to the identity with residual `5.773e-15`;
- linearly span dimension eight;
- generate the complete eleven-dimensional algebra (7);
- commute with maximum residual `1.640e-15`;
- distinguish the sectors (8) by maximum exact total variation
  `502/729`.

Positive-square-root branches therefore refoliate strictly for invariant
reads, exactly as at four branches.  This is recorded conditionally because
the uniform fiducial and the use of the read to influence geometry remain
unselected.

Haar marginalization to a face and compression to its canonical
zero-complement projector gives coefficient

```text
9 / 3^8 = 1/729,
```

which is exactly C58's four-branch phase-frame coefficient.  After the
literal character identification from (6), all 729 effects agree with zero
residual.

## 6. The complete three-level descent test

There are ten three-branch theta subgraphs.  Each lies in exactly two
four-branch faces, giving twenty chains.  For every chain, the cohomology maps
obey

```text
q_(5->3) = q_(4->3) q_(5->4)                                  (9)
```

exactly over `F3`.  On the selected parent-face sector, finite Haar sums obey

```text
E_(5->3) = E_(4->3) E_(5->4)                                  (10)
```

with maximum phase-effect residual zero across all twenty chains.  The final
theta read is precisely the `M3^8` observer of C59.

For a fixed theta, its two parent-face sectors are orthogonal.  The causal
transposition exchanging the two complementary branches maps the first
sector and its read to the second with zero failures.  They are canonically
equivalent but not literally the same subspace.

This is the point of the durable context record:

```text
same local theta geometry,
two causally valid parent histories,
two orthogonal but symmetry-related observer copies.
```

Identifying or incoherently merging those copies would be an additional
quotient.  Neither is implied by Haar descent.  The uncompressed direct
five-to-three marginal honestly retains more context: for every theta it has
24 blocks of size three and eight blocks of size six, all with affine
difference rank two.

Thus the tower is strict at the level of conditional expectations and
pseudofunctorial at the level of local carrier copies, with parent provenance
as the coherence datum.

## 7. Interpretation for the programme

This is a stronger conclusion than either a simple pass or failure:

1. Full covariance by itself selects the 40-state carrier.
2. Causal support/naturality rejects it as a local tower.
3. The smallest carrier satisfying both is the 120-state induced carrier.
4. Its extra factor is exactly the five possible parent faces, not unexplained
   internal degeneracy.
5. Retaining parent context makes every descent square commute and preserves
   the Abelian refoliation algebra.

The additional capacity is therefore durable causal provenance.  This agrees
with the broader architecture in which seam registers, scheduler records,
and filling histories are retained whenever erasure would destroy naturality.

The subsequent D58 calculation answers the capacity part of this question.
The correct arbitrary-rank construction is not an independent sum over
`(n-1)`-branch parents, because those parents overlap.  It is

```text
H_n = direct sum over four-branch supports T of H_24(T),
dim H_n = 24 binom(n,4).
```

This closes under `S_n` and is minimum under literal support naturality.  But
the multiplicity-free conjecture fails at `n=6`: the commutant becomes
`C^13 direct-sum M2 direct-sum M2`, and the uniform phase read becomes
noncommutative.  See `four_support_carrier_gluing_theorem.md`.

## 8. Programme status

`D57 derived_contract`:

> The five-branch rankwise minimum is 40 but fails four-face support locality;
> the unique minimum projectively covariant support-natural carrier has 120
> states and is the `S5`-covariant direct sum of five literal D55 carriers.

`C60 conditional_extension`:

> The uniform 6,561-outcome phase frame on the 120-carrier is normalized,
> informative and strictly refoliating; face compression reproduces C58, and
> all twenty parent-provenance-retaining Haar squares reproduce C59 exactly.

Neither result selects publication, geometry postprocessing, append
amplitudes, a holding rate, or the cosmological state.

## Premortem and certificate

All seven premortem checks are clean with the explicit finite-rank scope.  The
gate classified rather than assumed rankwise minimality, used support-local
blocks and Haar conditional expectations rather than arbitrary sections, and
did not erase the parent record to manufacture strict equality.

`support_k25_intrinsic_carrier_tower_gate.py` exhausts all 6,561 characters,
all twelve joint orbits, the exact 5,760-element cocycle closure, every
invariant orbit union of size at most 120, all five face decompositions, the
120-carrier orbital algebra and phase sectors, all ten theta restrictions,
and all twenty three-level Haar squares.
