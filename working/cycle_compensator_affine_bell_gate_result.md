# Full affine Bell gate for the sharp cycle compensator

## Verdict

**Pass, at the first cycle-forming horizon.**  The sharp compensated read

```text
A = |+><-| tensor X_R + |-><+| tensor X_R^dagger,
E_+- = (I +- A)/2
```

is exactly insensitive to the unread old-holonomy spectator on every affine
fibre and is implementable from the newborn event's register-aware causal
read on every decorated stage-3 to stage-4 birth that creates `H1`.

This licenses the first stage-4 blocking/cylinder test.  It does **not** derive
the sharpness postulate, supply an acyclic precursor mechanism, or complete the
fundamental dynamics.

## Affine operator test

The certified charge-cycle relation is

```text
v = Q + R - u  (mod 3),
```

where `u` is the unread old cycle coordinate, `R` is the newborn read, and `v`
is the new global coordinate.  Pulling the shift compensator back through this
affine change of variables gives

```text
U_Q^dagger E_+-(X_v) U_Q = I_u tensor E_+-(X_R)
```

for all three `Q` sectors and both outcomes.  The maximum residual is exactly
zero and the old/local operator-Schmidt rank is one.  The complete sharp
Lueders instrument also factors with zero residual; the retained-outcome
Stinespring map is isometric with zero residual.

The nonselective local channel has Choi partial-transpose negativity `1`, so
the instrument is not merely an entanglement-breaking classical record.

The clock-based wrong compensator is a useful negative control: its Bell-factor
residual is `0.5` and its operator-Schmidt rank is three.  Thus the pass is
specific to the incidence shift `X`, not automatic for an arbitrary cycle
operator.

## Exact growth-support census

All `7,290` decorated stage-3 to stage-4 births that create the first cycle
were audited.  They reduce to 90 state/precursor moves and two exact register
classes:

```text
class A: 3,645 events
edges       = (02,03,12,13)
cycle       = (1,2,2,1)
local read  = (q0,q1,phi03,phi13)
coefficients= (1,2,2,1)

class B: 3,645 events
edges       = (01,02,13,23)
cycle       = (1,2,1,2)
local read  = (q0,q1,q2,phi13,phi23)
coefficients= (0,1,2,1,2)
```

All arithmetic is over `F3`.  In class B the raw Hasse cycle is entirely inside
the newborn past.  In class A it is not: one vertex of the cycle is outside
the precursor ideal.  Nevertheless its character is locally reconstructible:

```text
h_cycle = q0 - q1 - phi03 + phi13  (mod 3).
```

The two precursor charges have already compressed the relevant incidence
history.  Hence raw graph support and register-aware causal support are not the
same notion.  This is the precise mathematical version of the event-log idea:
an event need not reread every earlier row participating in a derived cycle if
the causal registers already carry the sufficient statistic.

The negative control omitting all precursor charges fails in every case:
newborn link decorations alone never determine the old half of the cycle.

## What is and is not established

Established at this horizon:

- the affine spectator fibre is exact;
- the sharp shift effect and its local Lueders/Stinespring instrument obey the
  register-aware Bell factorization;
- every actual first-cycle birth can compute the required character from
  allowed registers;
- the raw graph-support objection is resolved by incidence-memory compression.

Still conditional or open:

- `|eta|=1` still comes from an explicit sharp-read postulate;
- stages one through three remain acyclic and are not repaired by this
  mechanism;
- higher horizons may contain several cycles and contaminated endpoint
  registers, so the same row-span reconstruction must be retested rather than
  assumed;
- no normalized all-stage growth dynamics has yet been obtained.

The next justified gate is therefore a stage-4-and-beyond blocking test with
this local instrument frozen, while carrying the exact register read rather
than a named global cycle coordinate.

