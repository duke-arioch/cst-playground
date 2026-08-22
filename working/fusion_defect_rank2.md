# Persistent Fibonacci defects: a rank-two matter interface

## Construction

Place four persistent Fibonacci tau punctures on a boundary sphere and fix
their total charge to the vacuum.  The two allowed intermediate fusion
channels, `1` and `tau`, give

```text
dim Hom(1, tau^4) = 2.
```

The corresponding recoupling and adjacent-braid operators are

```text
F = [[phi^-1, phi^-1/2],
     [phi^-1/2, -phi^-1]],

B1 = R,
B2 = F R F,
R  = diag(exp(-4 pi i/5), exp(3 pi i/5)).
```

They are unitary, satisfy the Yang--Baxter relation, and do not commute.
Thus the defect sector carries a genuine nonabelian two-state quantum degree
of freedom.

For comparison, four identical charges in `Vec_Z2` or `Vec_Klein` have one
forced fusion path.  The rank-two channel space is genuinely non-pointed.

## General tensor-lift lemma

Suppose a geometric growth system obeys

```text
T_n^dagger K_(n+1) T_n = lambda_n K_n.
```

Let `D` be a finite defect Hilbert space, let `U_n` transport persistent
defects unitarily, and let

```text
rho_(n+1) = U_n rho_n U_n^dagger.
```

Define

```text
Ttilde_n = T_n tensor U_n,
Ktilde_n = K_n tensor rho_n.
```

Then

```text
Ttilde_n^dagger Ktilde_(n+1) Ttilde_n
    = lambda_n Ktilde_n.
```

Strong positivity is preserved, and ranks multiply:

```text
rank Ktilde_n = rank K_n * rank rho_n.
```

This supplies an exact general mechanism for adding persistent quantum defect
degrees of freedom without spoiling growth consistency.

## Machine result

The script tensors a positive full-rank coherent defect state with the
full-density TV sphere kernel and exercises identity, F, and braid transports
over the four elementary append-one-tetrahedron moves.

| move | lambda | kernel rank | relative residual |
|---|---:|---:|---:|
| `1 -> 3` | 13.090169943749 | 2 | `9.24e-16` |
| `2 -> 2` | 1 | 2 | `5.89e-16` |
| vertex-swap `3 -> 1` | 0.276393202250 | 2 | `3.99e-16` |
| pillow-return `3 -> 1` | 0.276393202250 | 2 | `4.00e-16` |

Additional checks:

- defect-density eigenvalues `0.266548, 0.733452`;
- fusion-channel interference magnitude `0.210950`;
- nonabelian braid commutator `1.272020`;
- F-transport converts a diagonal channel read into off-diagonal mixing
  `0.485868`;
- Yang--Baxter state-path residual `2.22e-16`;
- remote geometry and defect operators commute exactly.

## Interpretation

This is the first exact higher-rank sphere interface in the programme.  It
realizes the intended ontology cleanly:

```text
growth events construct the geometry;
puncture worldlines persist through the event stream;
fusion channels carry their quantum state;
F and R transport that state when the worldlines recouple or braid.
```

The result also explains why scalar-weight searches failed.  Matter requires
additional state-space structure; it is not a preference for one vacuum
tetrahedron label pattern over another.

## Honest limitation

The present model is a **topological, non-backreacting tensor lift**.  The
defect unitaries are assigned consistently to marked move types, rather than
derived from explicit strands embedded in each tetrahedral complex.  Geometry
does not yet respond to the defect state, and there is no dispersion, mass, or
classical propagation.

The next decisive construction is therefore a marked-triangulation engine in
which defect arcs are incidence data:

1. route puncture worldlines through tetrahedra;
2. derive F/R operators from legal strand isotopies and Pachner moves;
3. verify path independence and Markov-boundary locality geometrically;
4. permit controlled geometry-dependent defect transport; and
5. test whether a consistent backreaction or renormalized channel exists.

## Reproduction

```text
python working/fusion_defect_rank2.py
```
