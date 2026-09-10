# Overlap-context conditional-refoliation theorem

## Verdict

The two rank-six `M2` multiplicities are not two classical parent bits. They
are coherent recoupling channels between different minimal four-support
cells. The intrinsic support record removes their noncommutativity, but this
does **not** reveal a hidden conditional-refoliation property of D59's old
instrument.

There is instead a clean conditional construction:

```text
publish minimal four-support T;
apply C58's seven-outcome-orbit phase instrument inside C_T.
```

It has 105 outcomes, is normalized, `GL(2,3) x S6` covariant, and generates
the commuting algebra

```text
direct-sum_(15 supports T) C^5,
dimension 75.                                                   (1)
```

This restores phase refoliation only after choosing support publication or
superselection. That choice remains state/law data, not derived kinematics.

## 1. What the intrinsic context is

D58 decomposes the 360-state carrier as

```text
C_6 = direct-sum_(|T|=4) C_T,
|C_T|=24.                                                       (2)
```

There are fifteen four-subsets. Equivalently, each `T` is specified by its
two complementary branches. Those two branches label the two five-branch
faces containing `C_T`, so `T` is also an **unordered pair of parents**.

The complete six-bit parent-incidence signature is in bijection with `T`.
But there is no `S6`-equivariant deterministic function selecting one member
of each parent pair. The stabilizer of a pair contains the transposition
exchanging its members; equivariance would require a selected member fixed by
that transposition. Exhausting all `2^15` choices against all 720
permutations gives zero equivariant selectors.

Therefore:

```text
intrinsic context = minimal support = unordered parent pair,
not a distinguished parent pointer.                             (3)
```

## 2. Locating the D59 obstruction

Let `P_T` project onto `C_T`. D59's 23 global phase-orbit effects have large
off-support blocks:

```text
off-block Frobenius fraction range = 0.407688 ... 0.966092.      (4)
```

For their worst noncommuting pair, the positive square roots have off-support
fractions

```text
0.357498 and 0.244988.                                          (5)
```

Thus the old phase branches change minimal-support context. Their
noncommutativity is not generated inside any one D55 cell; it comes from
coherent transport and recoupling between cells in the overlapping support
cover.

This identifies the operational meaning of

```text
C^13 direct-sum M2 direct-sum M2:
```

the `M2` factors are global multiplicity channels for coherent inter-support
recoupling. They are not a pair of pre-existing classical registers and are
not individually identifiable with the two parent faces.

## 3. Why post-hoc conditioning is not enough

The canonical support conditional expectation is

```text
Delta(E) = sum_T P_T E P_T.                                    (6)
```

Applied to the 23 global effects, it gives:

```text
normalization residual       4.441e-16,
linear span dimension        4,
generated algebra dimension  5,
maximum commutator            1.735e-18.                        (7)
```

All fifteen diagonal blocks agree, after their literal D55 identification,
to residual `1.561e-17`. Adding these blocks to C58's local phase effects
leaves operator span four. Hence (7) is exactly one symmetry-diagonal copy of
D55's five-sector Abelian algebra.

This is neither the 15-dimensional center of D59 nor a 17-dimensional maximal
Abelian algebra obtained by choosing axes in both `M2`s. Equation (6)
discards coherent inter-support recoupling and forgets which support occurred.

Could one simply compress D59's old Kraus roots instead? The compressed roots
do commute, but their complete no-support-change family obeys

```text
mean survival/completeness weight = 0.791643.                   (8)
```

The missing `0.208357` weight is carried by support-changing branches. The
compressed family is therefore a heralded branch, not a trace-preserving
conditional instrument. Reinterpreting it as complete would silently delete
physical channel weight.

## 4. The constructive context-first instrument

For each support `T`, D58 supplies a literal identification

```text
C_T ~= C_4(D55).
```

First use the orthogonal context PVM `{P_T}`. Conditional on `T`, apply
C58's seven phase-orbit effects and their positive-square-root completion.
The global outcome is `(T,o)`, giving

```text
15 x 7 = 105 outcomes.                                         (9)
```

Each cell contributes C58's `C^5` algebra. Different cells are orthogonal,
which proves (1). The exact gate verifies:

- normalization on all 360 carrier states;
- local phase span four and generated algebra dimension five;
- zero cell-projection failures;
- maximum effect commutator below `8e-8`;
- zero covariance failures under all 720 causal permutations;
- zero covariance failures under the internal `GL(2,3)` generators.

Because all effects commute, their positive roots commute. Conditional phase
refoliation is restored.

## 5. What passed and what did not

Passed:

1. Minimal support is a canonical covariant context.
2. It explains where D59's noncommutativity lives.
3. A support-first local phase instrument is normalized and refoliating.
4. No preferred parent or branch ordering is introduced.

Did not pass:

1. D59's old global branches do not preserve support.
2. Their no-support-change compression is not trace preserving.
3. The `M2` factors are not resolved as two classical qubits; they are
   removed when inter-support coherence is removed.
4. Kinematics does not say that support must be published.

The result therefore sharpens the interpretation:

```text
global coherent read  -> retains overlap recoupling -> noncommutative;
support-first read    -> publishes context          -> refoliating.
```

This is an actual law/state/access fork, not a mathematical inconsistency.

## 6. Programme status

`D60 derived_contract`:

> On the D58 rank-six carrier, minimal four-support is equivalent to the
> unordered pair of five-branch parents. No deterministic single-parent
> pointer is `S6` equivariant.

`D61 derived_contract`:

> D59's phase noncommutativity is inter-support: support expectation collapses
> the global effects to one symmetry-diagonal copy of D55's five-dimensional
> Abelian algebra. Compressing the old roots retains only `0.791643` of the
> completeness weight, so it is not a normalized conditional instrument.

`C61 conditional_extension`:

> Conditional on publishing or superselecting minimal support first, fifteen
> literal C58 instruments form a normalized 105-outcome
> `GL(2,3) x S6`-covariant commuting instrument with algebra `C^5` direct
> summed over the fifteen support contexts.

C61 is not adopted as the measurement law. No trigger for support
publication, geometry response, append amplitude, cosmological state, or
continuum interpretation is selected.

## Premortem and certificate

The context was fixed from D58 incidence before the phase calculation. The
gate separately tested effects, old roots, and rebuilt context-first roots,
preventing a subnormalized compression from masquerading as a channel. Full
`S6` covariance rules out a chart or preferred-parent artifact. The large
off-support fractions are reported as finite algebraic diagnostics, not a
scaling claim.

`support_k26_overlap_context_refoliation_gate.py` exhausts every parent-pointer
choice, all support cells, all global and local phase orbits, the conditioned
algebra closure, all old-root completeness terms, and every causal branch
permutation.
