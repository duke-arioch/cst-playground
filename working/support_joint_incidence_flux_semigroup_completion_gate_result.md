# Joint incidence/flux semigroup completion

## Verdict

**A small exact joint generator exists.  It resolves the apparent obstruction,
but it is not yet a CST growth law.**

The full 81-state `(charge,Phi)` space is just a bijective rewriting of the
four Z3 edge registers.  Give each edge the normalized symmetric generator

```text
edge mark x -> x+1 at rate 1/3
            -> x-1 at rate 1/3.
```

Pushing the four-fold independent walk through that bijection gives an 81 by
81 generator with one rate scale, eight outgoing transitions per state and
`648` positive off-diagonal entries.  Every transition
is exactly a legitimate incidence shift:

```text
q -> q + g B_e,      Phi -> Phi + g sigma_e,
```

and preserves `q0-q1-q2+q3=0 mod 3`.

## Exact endpoint reconstruction

The old one-edge fugacity calibrates the semigroup time to

```text
tau = -log(p0-p1) = 0.915042744229.
```

Starting at the undecorated origin and evolving for `tau` reproduces the full
old four-edge law with

```text
joint maximum residual = 2.054e-15
joint TV residual      = 7.284e-15.
```

It also reproduces the earlier fixed-charge certificate at residual
`2.082e-15`, including all five torsor shapes, the 13/27
symmetric-heat fibres, and the six nonembeddable conditional fibres.  Those
six negatives were therefore not obstructions to joint Markovianity;
conditioning a Markov process on its correlated charge endpoint need not
produce another Markov semigroup.

## The heat law is an exact Markov quotient

The flux partition is **strongly lumpable**, not merely correct for the chosen
initial state.  Its quotient generator is

```text
[[-2.666667  1.333333  1.333333]
 [ 1.333333 -2.666667  1.333333]
 [ 1.333333  1.333333 -2.666667]]
```

which is exactly four times the normalized one-edge Z3 heat generator.  Thus

```text
edge semigroup time tau -> flux heat area 4 tau
```

for every initial joint distribution.  The lumpability residual is
`4.441e-16` and the heat-semigroup residual is
`4.330e-15`.

Reflection, group conjugation and independent-spectator covariance all pass at
residuals `4.441e-16`, `4.441e-16` and
`0.000e+00`.  The spectrum is exactly

```text
0^1, (-1)^8, (-2)^24, (-3)^32, (-4)^16,
```

the fingerprint of four independent edge diffusions.

## What this does and does not mean

This gives the clean unification:

```text
joint incidence/flux diffusion
        | retain charge                 | lump/forget charge
        v                               v
contextual bridge profiles       universal face heat flow
```

The face-only quotient is not a sufficient microscopic theory: lifting it by
freezing charge at zero misses the true joint endpoint by TV
`0.866923`.

But the boring explanation wins: this generator is the pushforward of four
independent edge walks.  Its existence is mathematical, not new dynamics.
Moreover, all `648` positive transitions alter an
edge mark on an already completed diamond.  None is an append move.  Therefore
the semigroup parameter can consistently mean coupling scale, Euclidean heat
time, or a transfer interpolation, but **it has not been derived as physical
CST growth time** without violating durable append-only memory.

So we may now say:

1. Within this candidate completion, the universal face heat law is exactly a
   coarse Markov quotient of the edge semigroup.
2. Within the same completion, the decoration-faithful law is the joint
   incidence/flux process, not any fixed-charge conditional profile.
3. Turning this completion into causal dynamics still requires an append-only
   realization; that is the remaining physics question.

## Premortem decision

The generator is **not adopted into the programme**.  The interpolation in
`tau` is an explicit modelling completion.  The next gate should ask whether
the same joint transition law can be implemented at edge birth/closure using
only fresh records, with no mutation of stored decorations.  A pass would tie
the heat quotient to sequential growth.  A failure would confine it to a
scale/Euclidean description.

Reproduce with:

```text
python working/support_joint_incidence_flux_semigroup_completion_gate.py
```
