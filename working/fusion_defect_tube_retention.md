# Noncommutative retention from the Fibonacci tube algebra

## Why the qubit repair stopped at a classical bit

The first exact CPTP repair retained only

```text
span{I, Z_defect}.
```

That algebra is commutative.  It remembers two charge populations but no
quantum coherence.  Adding more central sector labels would only produce a
larger commutative algebra; it would not solve the problem.

The minimal categorical enlargement must therefore retain an internal matrix
block.  The Fibonacci tube algebra supplies exactly one.  Its seven-dimensional
Artin--Wedderburn form is

```text
Tube(Fib) ~= C + C + C + M_2(C).
```

Equivalently, its four central sectors have internal multiplicities
`(1,1,1,2)`.  The two-dimensional block is assembled from the two simple
idempotents and off-diagonal tubes belonging to the doubled
`tau x anti-tau` sector.  This structure is displayed explicitly in the
[Turaev--Viro-code supplementary material](https://journals.aps.org/prx/supplemental/10.1103/PhysRevX.12.021012/QEC_TV_prx_suppl.pdf)
and independently in the tube-algebra discussion of
[Galois-conjugated fusion categories](https://arxiv.org/abs/1902.11241).

## Regular-representation construction

Work on the seven-dimensional regular Hilbert space of
`C^3 + M_2`.  In the matrix block use basis

```text
|left index> tensor |right index>.
```

Closure-controlled framed transport acts from the left:

```text
U_r^(matrix block) = R^{q(r)} F tensor I_right,
q(r) = tau-count(r) - 4.
```

The `F` and `R` matrices are the incidence-derived Fibonacci operators already
verified in `fusion_defect_embedded.py`.  The three scalar blocks carry the
vacuum and conjugate doubled-Fibonacci spin phases.  Every lifted associator
edge is unitary to `2.56e-16`, while the competing path maps remain genuinely
different (worst raw discrepancy `1.902113`).

The Wedderburn coordinates are no longer supplied as an unchecked input.
`fusion_tube_geometric_reconstruction.py` enumerates the seven tubes from
`Hom(A tensor X,Y tensor A)`, derives all 49 products from three normalized
tetrahedral F moves, extracts the `1,1,1,4` primitive ideals, and constructs
the matrix units.  The regular actions below use that certified basis.

## The noiseless right action

Left and right multiplication commute.  Consequently all operators

```text
C + C + C + M_2^(right)
```

are fixed by every left-acting pentagon holonomy.  Direct calculation over all
27 labeled pentagons gives fixed residual below `7.8e-16`.  The right Pauli
operators satisfy

```text
||[X_right, Z_right]||_max = 2,
```

so the retained algebra is genuinely noncommutative.

Measured common fixed-space dimensions are:

```text
joint dimension 7:   7  across 21 cells
joint dimension 14: 10  across 5 cells
joint dimension 21: 53  for the single available cell
```

The universal algebra used below has dimension seven.  The additional
dimension-14 invariants have not yet been classified and are not used to
inflate the claim.

## Universal CPTP conditional expectation

For each scalar block, depolarize the geometry while preserving the block
population.  In the matrix block, trace out the geometry and left tube index,
replace them by maximally mixed states, and retain the full right-index
operator:

```text
E(X)_M2 = (I_geometry/g) tensor (I_left/2)
          tensor Tr_{geometry,left}(P_M2 X P_M2).
```

Cross-block coherences are removed.  Explicit Kraus representations verify
that this map is completely positive, trace preserving, and idempotent for
geometry dimensions `g=1,2,3`.  Its range dimension is exactly

```text
1 + 1 + 1 + 2^2 = 7.
```

The full matrix-unit basis—not a sample—was tested:

```text
25 training pentagons:          residual 6.663e-16
2 held-out four-tau pentagons: residual 1.669e-16
```

On two independent tube patches, the local expectations commute to
`6.431e-13` on an unnormalized dense test matrix.

## Meaning

This is the first renormalized model in the programme that retains a quantum
operator algebra rather than a classical register.  The mechanism is a
noiseless subsystem familiar from quantum error correction:

```text
causal/framed holonomy acts on the left tube index;
quantum information is stored in the commuting right tube index.
```

It gives a concrete role to richer event decorations.  Charge and flux do not
merely label which sector the event stream occupies; together they create an
internal matrix algebra capable of storing and transforming coherent
information while geometric path dependence is coarse-grained away.

The tube algebra and its regular actions are now derived from categorical
state-sum gluing.  A stricter independent replication remains useful: build
explicit annular triangulations in the E2/E3 flag engine and recover the same
49 products by mesh stacking.  That is now a cross-implementation check, not
a missing algebraic premise of the retained quantum subsystem.

## Reproduction

```powershell
python working/fusion_defect_tube_retention.py
```
