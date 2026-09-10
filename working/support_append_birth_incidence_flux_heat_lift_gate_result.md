# Append-at-birth incidence/flux heat lift

## Verdict

**The joint endpoint and its face-heat quotient have an exact append-only
realization.  The fixed-diamond diffusion should not be interpreted as old
edges changing in physical time.**

Conditional on a causal birth, each fresh Hasse edge receives one immutable
mark with the already-used distribution

```text
p_edge = [0.600333004455, 0.199833497773, 0.199833497773].
```

The birth writes the edge payload plus one incidence contribution at each of
its two endpoints.  Existing vertex charges are not overwritten: `q` is the
fold of those immutable contributions.  When the top closes the diamond,
`Phi=e01-e02-e13+e23` is appended as a derived closure record.

Across all 81 decorated diamonds:

```text
old edge-record rewrites                     0
charge-fold defects                          0
flux-fold defects                            0
joint endpoint residual                      2.776e-17.
```

Thus the previous 81-state semigroup has a durable birth preparation with the
same endpoint, even though its fixed-state trajectories were not append moves.

## Causal composition and heat area

The six tested serializations cover both middle-event birth orders, batched
top-edge birth, and both internal top-edge serializations.  Their final
decorated measures agree with residual `1.735e-18`.

Each fresh edge contributes

```text
tau = -log(p0-p1) = 0.915042744229
```

to the convolution parameter.  The signed sum after `n` fresh edges is exactly
`q_(n tau)` for `n=1,2,3,4`; the maximum residual is
`1.665e-16`.  Only the final `n=4` sum is promoted to the
physical closed-cycle flux, giving area `4 tau=3.660170976917` with residual
`1.110e-16`.

The correct interpretation is therefore

```text
CST time             = causal append order / dependency
per-edge tau          = preparation coupling, not a clock
accumulated heat area = tau times fresh incidence count.
```

No background continuous time has been introduced.

## Locality and covariance

There are `1440` register-matched spectator comparisons.  The
maximum direct Bell-ratio residual is `1.776e-15` and
the cross-multiplied residual is `5.551e-17`.  A
disjoint spectator never changes the closure flux.

An intentionally outcome-dependent spectator produces Bell-ratio defect
`1.504169`, so the locality gate is sensitive
to the coupling it is meant to reject.

This is the decoration-channel statement: the structural CSG weight is left
arbitrary and cancels as a common factor.  Since the fresh decoration channel
is normalized, summing over its outputs returns the original structural CSG
transition with residual `0.000e+00`.

That last fact is both a pass and a limitation:

```text
vanilla CSG geometry marginal -> unchanged
fresh decorated ledger        -> joint charge/flux correlations
geometry backreaction         -> absent.
```

So this gate establishes a lawful passive decorated extension of CSG, not a
dynamically coupled quantum geometry.

## What changed conceptually

The apparent conflict between durability and heat flow was representational.
The primary objects need not diffuse after birth.  Instead:

1. each birth appends a fresh relative edge record;
2. incidence charge is its materialized consistency fold;
3. cycle flux becomes available only when the ledger closes; and
4. ordinary convolution of fresh records produces the heat quotient.

This is precisely where the append-log/CRDT analogy becomes mathematically
useful rather than decorative: commutative accumulation explains refoliation,
while provenance remains immutable.  It does **not** derive the edge coupling
or the structural CSG law.

## Premortem decision and next gate

Nothing is adopted into the programme yet.  The construction is exact on one
fixed geometry and its Bell test concerns only the conditional decoration
channel.  The next nontrivial question is whether it globalizes to arbitrary
causet births where one new event can create a variable number of Hasse edges
and close several overlapping cycles.  The required gate is:

```text
variable-valence append + overlapping-cycle closure
    -> one immutable edge log
    -> consistent multi-cycle heat quotient
    -> refoliation and register-aware Bell locality.
```

A pass would promote the mechanism from a diamond realization to a genuine
decorated sequential-growth kinematics.  It still would not supply
backreaction; that must remain a separately priced dynamical bridge.

Reproduce with:

```text
python working/support_append_birth_incidence_flux_heat_lift_gate.py
```
