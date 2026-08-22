# Equivariant dual cohomology and the minimal shared-edge memory

## Question

Two shared-edge Hasse diamonds have `H1 = Z3^2`, but their two obvious
alternating self-pairing fluxes have rank one. This audit asks:

1. does a cycle-exchange-equivariant dual cohomology read exist;
2. is it canonical modulo known vertex charges;
3. can one protected tube-right `M2` faithfully carry both homology trits; and
4. what is the smallest Fibonacci-native memory that sews the two
   backreaction instruments outcome by outcome?

## Premortem

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | All duals and all two-character qubit representations are finite `F3` classifications. |
| Observable well-defined | CLEAN | Duals differing by vertex-charge reads are explicitly quotiented. |
| Smuggled assumptions | CLEAN WITH SCOPE | One tube qubit per minimal cycle is tested as the Fibonacci-native enlargement, not claimed unique among all algebras. |
| Physical vs algorithmic | CLEAN | The only nontrivial causet automorphism exchanges the diamonds and is imposed exactly. |
| Effect size | CLEAN | Sewing is an exact CP-map equality, not a statistical comparison. |
| Simplest alternative | CLEAN | A single-`M2`, zero-backreaction and unequal-coupling controls are all included. |
| Falsifiability | CLEAN | Failure of dual rank, cohomology equivalence, faithful action, or outcome sewing rejects the construction. |

## Unique equivariant dual class

Let `C=(c_A,c_B)` be the two cycle generators and let the graph automorphism
exchange A and B. A strict equivariant dual satisfies

```text
L C = I2,
L(edge-swap) = (row-swap)L.
```

The exhaustive classification gives:

| Measurement | Result |
|---|---:|
| strict equivariant representatives | `243 = 3^5` |
| minimum support of one row | `1` |
| minimum-support representatives | `3` |
| representatives cohomologous modulo charge reads | all |

A convenient sparse representative is

```text
L_A(e)=e23,             L_B(e)=e45.
```

The other sparse representatives are

```text
L_A=-e02 or -e13,
L_B=-e04 or -e15.
```

They are physically equivalent on fixed-charge fibres. For example,
`e23-(-e02)=e02+e23` is precisely the charge at vertex 2. Thus choosing a
sparse edge formula changes only the charge-dependent origin of the homology
coordinate.

The result is stronger than mere existence: there is one equivariant
cohomology class, although it has many coordinate representatives.

## Complete coordinate recovery

With any representative of this class,

```text
rank(B stacked with L) = 7,
```

and the enumeration gives:

| Measurement | Result |
|---|---:|
| joint `(charge,dual)` reads | `2187 / 2187` |
| dual pairs in every fixed-charge fibre | `9` |

The invisible trit from the naive self-pairing is therefore recovered. The
earlier determinant-15 singularity was a failure of self-duality, not a loss
of `H1`.

## One-`M2` capacity theorem

Every ordinary two-dimensional unitary representation of the abelian group
`Z3^2` diagonalizes into two characters,

```text
U(h)=diag(chi_a(h),chi_b(h)).
```

Its action on observables depends only on the character difference
`chi_b chi_a^-1`, which is one linear functional on `Z3^2`. A nonzero linear
functional has a kernel of size three. Hence one `M2` cannot have a faithful
adjoint action of both homology trits.

The exhaustive scan confirms:

| Measurement | Result |
|---|---:|
| ordered character-pair representations | `81` |
| smallest adjoint kernel | `3` |
| faithful one-`M2` representations | `0` |

The smallest full matrix algebra that can carry a faithful ordinary adjoint
action is `M3`, using characters `{0,e_A,e_B}`. Its kernel is trivial.

The Fibonacci-native alternative is two tube-right qubits,

```text
M2_A tensor M2_B,
```

with `Z3^2` acting separately on the factors. Its adjoint kernel is also
trivial, and the causet automorphism is implemented by swapping the qubits.

## Outcome-resolved sewing

At the illustrative interior value `eta=1/sqrt(2)`, put one covariant trine
instrument on each qubit. The nine joint Kraus operators are

```text
K_(a,b) = K_a tensor K_b.
```

| Measurement | Result |
|---|---:|
| Kraus order residual | `0` |
| CP-map order residual | `0` |
| joint TP residual | `4.44e-16` |
| cycle-swap covariance | `2.19e-18` |
| fixed-charge outcomes represented | `9` |
| product state-to-homology information | `0.335587` bits |

Because the factors are distinct protected memories, the two closure
instruments commute even though their causal pasts share an edge.

Cycle exchange requires the two instrument strengths to agree. Using
`eta_A=0.4` and `eta_B=0.7` gives swap defect `0.060313`. The automorphism thus
reduces two apparent couplings to one common `eta`, but does not fix its value.

## Single-memory control

Putting both instruments on one tube-right qubit fails:

| Measurement | Result |
|---|---:|
| Kraus-order defect at `eta=1/sqrt(2)` | `0.084551` |
| outcome CP-map defect | `0.043985` |
| values sewing on a 101-point `eta` grid | only `eta=0` |

Analytically, the three unsharp trine square roots commute only when their
non-scalar coefficient vanishes, which is `eta=0`. Thus one `M2` can sew only
by turning off backreaction. This independently matches the representation
kernel theorem.

## Verdict

The corrected structure is

```text
H1 rank r
    -> dual cohomology coordinates modulo incidence charge
    -> sufficient protected memory to represent all r directions.
```

For the present rank-two graph, a single tube qubit is provably insufficient.
One tube-right qubit per minimal cycle supplies an exact Fibonacci-native
solution and outcome-resolved sewing. The shared-edge automorphism enforces a
common coupling strength but does not determine it.

This suggests—but does not yet prove—the scaling rule

```text
protected memory ~ tensor product over independent cycle generators.
```

## Next gate: basis-changing geometry

The two minimal cycles select a basis up to exchange, so product sewing is not
yet a test of arbitrary changes of homology basis. A stronger network should
realize a shear such as

```text
(c_A,c_B) -> (c_A,c_A+c_B).
```

Two qubits are faithful but their character set is not automatically invariant
under the full `GL(2,Z3)` basis-change group. A basis-free minimal alternative
is an `M3` qutrit carrying the projective Weyl action of `Z3^2`, whose Clifford
normalizer implements `SL(2,Z3)` transformations. However, `M3` is not present
in a single Fibonacci tube algebra.

The next useful test is therefore a theta-like Hasse network with competing
cycle bases. It can decide whether:

1. multiple Fibonacci tube qubits recouple covariantly under basis change; or
2. the physical algebra must enlarge to a basis-free qutrit/regular homology
   memory.

That test is more likely than simple shared-edge commutation to constrain the
remaining `eta`.

Reproduce with:

```text
python working/overlapping_diamond_dual_memory.py
```

Machine-readable output is in `overlapping_diamond_dual_memory.json`.
