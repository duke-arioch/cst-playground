# Projective Bell-family gate: a delayed backreaction branch survives

## What was tested

For one exchange-even diamond mode `H`, register-aware Bell locality assigns a
potential `f_r` to each intrinsic birth read class `r`:

```text
W_s = w_s (I + epsilon f_[r(s)] H),
E_s = W_s / sum_t W_t.
```

The read class contains the precursor, retained old archive, and every boundary
incidence that changes a charge register. Truly disjoint spectators are
erased. If `s` cannot jointly read `H`, exact locality of its normalized effect
requires

```text
f_[r(s)] = sum_t p_t f_[r(t)].
```

A constant `f` is normalization gauge and has no physical effect. Spacelike
two-birth sewing was imposed both linearly and, for extracted candidates, as
the complete polynomial identity in `epsilon`.

## Premortem correction

The first implementation erased all events outside the order precursor. Its
own invariant check failed: one purported class was sometimes readable and
sometimes unreadable. An outside event linked to a read vertex changes its
charge register and is not a register spectator. Retaining the boundary
incidence profile repaired the classification; the read pattern is then an
exact function of the class.

## Finite Bell and sewing spaces

There are `5, 30, 203, 1622` intrinsic classes through parent stages
`4,5,6,7`.

If one demands the **same** correction for every tested scalar CSG baseline,
the intersection of Bell locality and sewing contains only the constant gauge
at every horizon. That is a valid baseline-independent result, but it is not a
fundamental no-go: the scalar law and its quantum correction may be selected
together.

For each baseline separately, the physical dimensions after linear sewing are

| Horizon | 4 | 5 | 6 | 7 |
|---:|---:|---:|---:|---:|
| Physical dimension | 0 | 1 | 6 | 39 |

The dimensions are identical for uniform, the three transitive-percolation
rays, and both generic positive coupling samples; both modular primes agree.

## The shallow direction is exact but does not extend

At stage 5 every baseline has a unique gauge-fixed direction. It uses only two
both-readable classes: a full old archive with two boundary incidences and a
complete five-event precursor. The compensating coefficient depends on the
scalar baseline (`-1`, `-1/4`, `-2/9`, `-20/83`, or `-11/52` in the tested
families).

Every one passes the full polynomial sewing identity at stage 5. None extends
to stage 6: fixing its 30 class values raises the augmented rank by one for
every baseline and both primes. These are genuine finite-horizon laws, but
they are cutoff-boundary modes.

## A later branch does persist

The projective restriction maps give

```text
solutions at 6 -> classes through 5: physical image dimension 0
solutions at 7 -> classes through 6: physical image dimension 1.
```

Thus a new direction activates at stage 6 and survives the next horizon. For
the uniform baseline, both modular fields identify exactly the same two active
classes and residues:

```text
+1 : both-readable five-event core, one boundary incidence
-1 : both-readable complete six-event core, zero boundary incidences
 0 : every other class through stage 6.
```

This modular profile has an exact rational `+1,-1` lift. The lift passes every
unread-effect equation and all **297** spacelike two-birth polynomial sewing
comparisons through stage 6, with zero linear, quadratic, or cubic residual.
At `|epsilon|<1` it also has an immediate strictly positive factor interval.

## Present conclusion

```text
higher-order both-read support                         YES
register-aware Bell-local candidates                   YES
exactly sewable baseline-selected stage-6 candidate   YES
nontrivial projective image from stage 7               YES (two-prime linear gate)
exact rational nonlinear stage-7 extension             NOT YET CONSTRUCTED
all-depth backreaction law                              NOT YET PROVED
```

The attempted no-go therefore fails. Admissible backreaction is not a
universal decoration laid over arbitrary CSG dynamics. It is co-selected with
the scalar growth law and can activate only after enough register-adjacent
causal structure exists. This is precisely the kind of delayed local mechanism
the database/log interpretation suggested: an event's effect depends on which
durable records its causal transaction actually touches, not merely on its
order precursor.

## Stage-7 follow-up

That gate now passes.  Exact sparse elimination constructs a 38-dimensional
rational extension family.  One explicit representative uses 28 nonzero class
coefficients in `{-2,-1,+1,+2}` and has **zero violations in 4,464** complete
linear/quadratic/cubic sewing comparisons.  It is positive for
`|epsilon|<1/2`; at `epsilon=1/4` it changes some geometry probabilities by 25%
relative while leaving unread outcomes exactly unchanged.

The branch is therefore a genuine finite multi-horizon backreaction law, not a
linear projective mirage.  The next issue is selection: derive a compact
intrinsic formula inside the 38-dimensional extension family, then test that
formula at stage 8.
