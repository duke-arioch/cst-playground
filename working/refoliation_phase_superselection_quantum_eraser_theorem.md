# Refoliation-phase superselection and quantum-eraser theorem

## Setup

Let two disjoint-refoliation paths have the same C45 positive-Haar archive
map `W=Q^*`, but allow a scalar closed-square holonomy

```text
W_0=W,
W_1=exp(i phi) W.
```

Introduce a coherent path pointer and prepare

```text
|Psi_phi>
 = (|0> tensor W|psi> + exp(i phi)|1> tensor W|psi>)/sqrt(2).
```

Suppose the which-order pointer is copied into `N` durable orthogonal schedule
records.  The order sector is then

```text
|GHZ_phi^(N+1)>
 = (|0...0> + exp(i phi)|1...1>)/sqrt(2).
```

## Theorem

1. **Bare coherent observability.** On the uncopied path pointer,

   ```text
   <X>=cos(phi),
   <Y>=sin(phi).
   ```

   Hence complementary pointer measurements recover the complete oriented
   square phase.

2. **Durable-record superselection.** For `N>=1`, the reduced density matrix
   of every proper subset of the `N+1` order systems is independent of `phi`.
   Every observable diagonal in the durable computational schedule basis is
   also phase independent.

3. **Full-dilation recovery.** Joint complementary observables on all order
   systems satisfy

   ```text
   <X tensor ... tensor X>=cos(phi),
   <Y tensor X tensor ... tensor X>=sin(phi).
   ```

   Their binary effects `(I +/- O)/2` are positive and outcome complete.

4. **No local signal.** The unread C45 archive state, every proper schedule
   marginal, and every disjoint spectator probability are independent of
   `phi`.

Therefore the projective append phase is observable in the complete coherent
which-order dilation, but it is superselected by the existing classical
durable-schedule algebra.  Making it observable requires a completed-region
quantum-eraser instrument with coherent access to every schedule copy.

## Proof

Because `W_0` and `W_1` differ only by a scalar, the archive factors:

```text
|Psi_phi>
 = (|0>+exp(i phi)|1>)/sqrt(2) tensor W|psi>.
```

The Pauli expectation identities follow immediately.  After redundant copy,
the only phase-dependent density-matrix entries are

```text
exp(-i phi)|0...0><1...1|/2
```

and its adjoint.  Tracing out any one order subsystem kills both entries
because `<0|1>=0`.  Computational-basis dephasing kills them for the same
reason.  This proves proper-subsystem and classical-algebra blindness.

The full parity operators exchange `|0...0>` and `|1...1>` with relative real
or imaginary coefficients, yielding the cosine and sine expectations.  Each
parity squares to the identity, so `(I+/-O)/2` are complementary projectors.

The archive factorization makes its reduced state `W|psi><psi|W^*`, with no
phase dependence.  Tensoring a normalized spectator and extending an effect
by the identity leaves every probability unchanged.  Thus no local observer
can use the square phase for signalling.

## Relation to durable memory

This is a quantum-eraser theorem, not a deletion rule.  The full measurement
retains both complementary outcomes in a larger record.  Nevertheless, it
requires access to every which-order copy in a nonclassical basis.

The existing CST schedule architecture does not provide that access:

- schedule effects are block diagonal in the pointer;
- making the schedule a classical durable record removes operational phase;
- the existing cap does not recover phase while preserving the schedule;
- published geometry records contain a strict coarse-graining of the full
  which-schedule information.

Consequently the current phase-zero C45 branch loses no observable freedom.
An outside projective phase changes predictions only after adding both a
coherent superposition of birth orders and a global record-aware recovery
algebra.

## Finite certificate

The companion gate checks the phases `0,+2pi/3,-2pi/3`, distinguishes the two
orientations with `Y`, and audits zero through five redundant schedule copies.
It uses the nontrivial `F3^3 -> F3` C45 restriction, whose `Q` has shape
`3 x 27`, on basis, uniform and complex generic archive states.  All proper
marginals and classical records are phase blind; every full parity fringe is
exact; both measurement outcomes normalize; and a disjoint quantum spectator
does not change the result.  All fourteen registered tests pass.

See `support_refoliation_phase_observability_gate_result.md`.

## Programme consequence

Inside the frozen architecture, projective refoliation phases are an
operationally empty extension: the positive phase-zero model is complete for
the existing observer algebra.  There are now two legitimate directions.

1. Keep the classical durable schedule and quotient projective phases as
   superselected presentation data.
2. Add and derive a global completed-region quantum-eraser algebra, in which
   the phase becomes a measurable new law/state parameter.

The second is not forced by CST, C44 homotopy, C45 positivity, or the existing
cap.  It is a named new bridge whose value can now be tested rather than
silently assumed.
