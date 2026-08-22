# Spatial RG of the recoupling coupling

## Blocking prescription

The microscopic two-memory channel is

```text
C(r) = (1-r) C_fixed + r C_F.
```

To block `A--B--C` to `A--C`:

1. initialize the eliminated memory `B` in `I/2`;
2. apply the same channel on `AB` and `BC`;
3. average the two causal orders; and
4. trace out `B`.

This is a CPTP, reflection-symmetric spatial blocking map.  The middle state is
not fitted: both microscopic endpoint channels, hence every mixture, are
unital, so `I/2` is their common stationary state.  This is one explicit RG
scheme, not a proof that all admissible coarse grainings agree.

The implementation reconstructs every superoperator from its Choi/Kraus form
at residual `1.554e-15`; the identity channel is fixed at `8.882e-16`.  A
random-unitary control still changes by `2.259e-2` between blocks two and three,
so the fixed-family result below is not generic idempotence of the blocking
map.

## The microscopic family is not closed

Allowing both a fitted coarse event strength `g` and a projected scalar
`r_eff` does not rescue one-parameter closure.  Across microscopic
`r in [0,1]`, one block has relative projection residual

```text
0.4960 ... 0.7232.
```

The Choi rank jumps from four to eight for every interior mixture.  The blocked
family has affine rank two and depends exactly quadratically on `r`; its
quadratic reconstruction residual is `1.554e-15`.  Thus the first spatial
block generates at least one genuinely new channel coupling.  A scalar beta
function for `r` alone is mathematically ill-defined.

## Exact full-channel flow

Iterating the complete channel rather than projecting it back gives:

```text
inter-law spread
level 0   0.472707
level 1   0.290445
level 2   0.238073
level 3+  0.238073.
```

For all slow/equal/fast incidence controls, the block-two to block-three
change is below `1.4e-15`.  Direct reblocking of the final channels gives
fixed-point residuals `1.05e-14`, `5.57e-15`, and `1.10e-14`.  The flow
therefore reaches a family of nontrivial RG-fixed channels after two blocks.
It does not reach a universal point: half of the original inter-law spread
survives.

The fixed channels are not temporal projectors.  Their temporal-idempotence
residuals are `0.1481/0.1393/0.1866`, and their subleading spectral magnitudes
are `0.705333/0.594616/0.532082`.  The microscopic rate continues to control
relaxation even after the spatial channel has become RG fixed.

## Infrared retained algebra

Every RG-fixed channel has exactly two fixed operators.  Solving both the
Schrodinger and Heisenberg fixed spaces gives, to residual below `2.4e-14`,

```text
span{I, Z tensor I}.
```

The nontrivial generator squares to identity at `1.8e-15`; its overlap between
all three incidence laws is exactly one to reported precision.  The infrared
therefore retains one common classical upstream charge bit even though the
remaining decay rates depend on the microscopic closure coupling.

This does not mean the complete infrared channel is classical.  The normalized
Choi negativities are

```text
flip-slow   0.185103
equal       0.160686
flip-fast   0.160686.
```

They are strictly NPT and hence not entanglement-breaking.  Quantum
correlations survive in transient modes while only the classical `Z` charge is
strictly conserved.  This is a concrete quantum-to-classical hierarchy rather
than complete infrared decoherence.

## Closed coupling recursion

The follow-up `fusion_tube_rg_coordinates.py` closes the polarized blocking
product in six dimensions (`2 -> 5 -> 6 -> 6`) and supplies an exact quadratic
recursion in explicit Pauli-transfer coordinates.  On physical normalized
channels, four directions are killed or slaved after at most two blocks.  The
remaining fixed-line coordinate is

```text
kappa = PTM(IZ <- IZ),
kappa' = kappa,
kappa(r_F) = 1 - (sqrt(5)-1) r_F.
```

The golden-ratio identity is verified at `2.665e-15`.  Thus the microscopic
rate becomes an exactly marginal infrared response coefficient in this RG
scheme; it is not attracted to a preferred point.

## Interpretation and next target

Spatial coarse graining does not select `r` and does not erase it.  It changes
the correct effective description:

```text
one microscopic recoupling coupling
    -> higher-rank multi-coupling channel
    -> nontrivial RG-fixed family with one conserved classical bit.
```

The minimal parameterization and multi-coupling recursion are now explicit.
The next rigorous task is a symbolic derivation of its `Q(sqrt(5))`
coefficients from the Fibonacci identities and a scheme audit using ordered
causal blocking and charge-conditioned middle states.

## Reproduce

```text
python working/fusion_tube_rate_rg.py
```
