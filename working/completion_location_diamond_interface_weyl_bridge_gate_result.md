# Decorated-diamond interface / cylinder-Weyl bridge gate

## Question

Can the parameter-free decorated-diamond overlap `z(g)` be converted directly
into a qutrit state and read by the intrinsic three-cylinder effects, without
choosing nine states `g -> rho_g` or adding a boundary density?

## Canonical attempt

The selected diamond overlap is an ordinary positive-definite function on
`G=Z3 x Z3`.  For a Hermitian Weyl section `D_g`, test whether it is also a
valid twisted qutrit characteristic function,

```text
z(g) = Tr(rho_z D_g),
rho_z = (1/3) sum_g z(g) D_g^dagger.
```

Every cube-root section satisfying `D_g^dagger=D_-g` was enumerated for both
oriented cocycle classes.  This audits the phase-space convention rather than
silently selecting one.

## Reconstruction result

For each orientation:

```text
Hermitian Weyl sections                         81
positive qutrit reconstructions                 81
distinct density matrices                        3
completion-exchange invariant sections          27
fully S3-invariant density matrices               0
```

Every reconstructed state has spectrum `(0,1/2,1/2)`.  Thus the ordinary
diamond overlap really can live on a qutrit carrier.  The carrier state is not
itself uniquely selected by the Weyl section or by full `S3` invariance.

## Exact cylinder selection rule

Despite the state ambiguity, all cylinder predictions are identical.  The
reason is Weyl Fourier orthogonality:

```text
diamond-state nonidentity support       (1,1), (2,2)

noncommuting M3 triangle support         (1,0), (2,0), (0,1), (0,2)
commuting control support                (0,1), (0,2).
```

Both support intersections are empty.  Therefore every centered cylinder
operator `K_s` obeys

```text
Tr(K_s rho_z)=0
```

for every allowed section and both cocycle orientations.

The full six-baseline audit gives

```text
maximum section-dependent prediction spread
  noncommuting triangle                  1.11e-16
  commuting control                      5.55e-17

maximum response from I/3
  noncommuting triangle                  8.33e-17
  commuting control                      5.55e-17.
```

So the interface redistribution has a qutrit representation, but the existing
cylinder read is exactly transverse to it.  The unique operational prediction
is the original scalar CSG baseline.  It is Bell-local because it is inert.

## Verdict

```text
positive qutrit realization of z(g)                    YES
unique qutrit density                                  NO
section-independent cylinder prediction                YES
nonzero cylinder backreaction                          NO
commuting control excluded                             NO
canonical nontrivial Bell-local bridge                  NO
```

This closes the proposed direct coupling for the existing triangle.  It also
identifies the only honest loophole.  The noncommuting triangle was previously
shown compatible but not selected; a different exchange-covariant triangle
could be rotated to include diagonal Weyl modes.  Such a rotation is physical
only if register-aware cylinder locality permits those joint modes and fixes
their alignment.

The next sharp gate is therefore a support-classification theorem.  Assign to
the `7`, `11`, and `15` cylinders only the Weyl modes visible in their
respective `first-only`, `second-only`, and `both` completion reads, impose
operator completeness and completion exchange, and ask whether the diagonal
diamond modes can occur.  If completeness removes them, the no-backreaction
result becomes general.  If they survive, their allowed coefficients provide
the first derived alternative to the transverse triangle.

Machine artifact:
`completion_location_diamond_interface_weyl_bridge_gate.json`.

