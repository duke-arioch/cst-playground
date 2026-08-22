# Bell-causality gate on cycle-memory backreaction

> **Subsequent correction.** The probability-level verdict below is
> superseded by `combined_charge_cycle_bell_census_result.md`. This test fixed
> the second global holonomy coordinate when marginalizing the old label. Once
> the full incidence charges are restored, a register-matched newborn event is
> instead the affine fibre `h_new=Q+R-h_old`. The old pure-newborn embedding
> fails on that fibre. A purified retained-record birth repairs the failure.
> The strict tensor control and the separation between effects and Lueder
> updates remain valid.

## Result

The abstract fixed-coordinate marginal passes for growth effects. It is not,
by itself, the full decorated Bell comparison once incidence charges and their
affine relation to cycle outcomes are reinstated. It also does not pass for the
separately chosen global Lueder state update.

This is not a contradiction.  It separates the physical proposal into

```text
cycle-memory effect feeding a growth weight       passes
global square-root update used after that effect  not causally transparent
```

The first line is the backreaction claim.  The second is an additional choice
which must be replaced or restricted to the event's actual read algebra.

## Premortem and scope

The main failure risks were a tautological tensor-factor test and comparing
events whose decorated read registers had changed.  The audit therefore used
three controls:

1. a strictly disjoint tensor spectator, as a positive normalization control;
2. the legal second incomparable top over the same three middle events, with
   the shared boundary conditioned and the ancestral read explicitly
   marginalized;
3. a deliberate cycle-label shift, which must be visible and is not a legal
   spectator identification.

Effects and post-state CP maps were tested separately.  Because the effect
families are affine in `lambda`, vanishing of their constant and linear
coefficients proves the identities on the entire interval, rather than only at
sampled values.

## Strict disjoint spectator

The collective qutrit instrument was tensored with a nontrivial amplitude-
damping qubit channel.  For all nine outcomes and eleven values of `lambda`,

```text
worst Kraus commutator       = 0
worst channel-order residual = 0.
```

This is only the positive control; by itself it would be too easy.

## Legal shared-boundary Bell gate

The nontrivial geometry is the already certified legal move

```text
completed K_(2,3) theta  ->  K_(3,3)
```

obtained by adding a second maximal top, incomparable with the first, above
the same three middle events.  The growth-compatible carrier is the functorial
`M3 -> M9` map, not the rejected static `M6` compression.

Let `u` be the old-top holonomy label, `v` the newborn-top label, `V` the
rectangular embedding, and `E_(u,v)` the global effect.  The machine audit
verified both required operator identities:

```text
sum_v V* E_(u,v) V = E_u,

sum_u V* E_(u,v) V = p_v I_3,
where p_v = <+|E_v|+>.
```

The first is exact ancestry: adding the incomparable top does not alter the old
read.  The second is register-aware Bell locality: after the old spectator
label is marginalized, the newborn growth probability is independent of the
old qutrit state and equals the one-top local probability.

The worst affine-coefficient residual was

```text
1.91e-16.
```

Therefore the identities hold for every `0 <= lambda <= 1`.  The read-changing
negative control is zero only at `lambda=0` and is nonzero at every positive
grid point, reaching `0.384900` at the sharp endpoint.  The gate is sensitive
rather than vacuous.

## What fails: the global Lueder update

Coarse-graining the canonical global square-root instrument gives

```text
worst old-instrument inheritance residual = 0.0405021,
worst newborn spectator disturbance       = 0.720082.
```

Thus exact effect inheritance does not imply inheritance of a particular
post-measurement state update.  The discrepancy is zero in the uniform limit,
while the old-read discrepancy also returns to numerical zero at the rank-one
endpoint; newborn spectator disturbance remains large there.

There is a stronger, instrument-independent statement if one insists on
retaining the joint old/new outcome refinement.  A transparent coarse newborn
operation would be

```text
rho -> p_v rho.
```

Its Choi matrix has rank one.  Every CP summand in a refinement must therefore
be proportional to the same identity channel and have a scalar effect.  But
the pulled-back joint effects `V* E_(u,v) V` are non-scalar for every positive
`lambda`.  Consequently no joint-outcome instrument can both retain the
spectator's old label and leave that spectator exactly untouched.

The repair is forced and conceptually clean: **coarse-grain away labels outside
the event read before choosing the event instrument**.  The global phase frame
is a compatibility object for overlapping charts; it is not itself a local
birth measurement which should remeasure every ancestral cycle.

## Verdict

Cycle memory can drive decorated CST growth weights without violating the
tested register-aware Bell-causality law.  This supports the core escape from
the S&S fixed-support setting: conserved incidence data and functorial,
dimension-changing memories can feed causal growth through read-local effects.

What Bell causality does not provide is the state-update law or a value of
`lambda`.  The surviving dynamical architecture is narrower than before:

```text
global cycle algebra / phase frame
        -> marginalize to the newborn event's read closure
        -> use that effect in the growth weight
        -> transport all unread ancestral memory coherently
        -> never apply a global Lueder remeasurement at each birth.
```

This dovetails with the independently successful retained-record newborn
Stinespring construction and explains the earlier failures of repeated local
Lueder instruments.

## Reproduction

Run:

```text
python working/cycle_memory_bell_causality.py
```

Machine-readable output is in `cycle_memory_bell_causality.json`.
