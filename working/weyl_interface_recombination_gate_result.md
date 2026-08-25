# The existing causet interface is valid, but the causal Weyl response is blind to it

## Verdict

The smallest certified causet interface pair passes the interface tests but
does **not** produce a nontrivial relative Weyl phase.

The two decorated diamond configurations `A` and `B` have

```text
the same causal order,
the same public interface sigma,
the same vertex charges,
different hidden edge decorations,
the same closed growth weight,
and identical weights for all 33 future continuations.
```

Thus this is a genuine certified operational interface, not an invented
coarse-graining.

## Chronological Weyl comparison

For either hidden decoration history, the untwisted causal-response functor
sees only the common order.  Along the three-birth diamond history its exact
descriptor is

```text
interval family:
  total displacement = (-k-2, -1, -1, 0)
  central phase       = -2

path family:
  total displacement = (-2mu-3, -1, -1, 0)
  central phase       = -2.
```

Therefore between `A` and `B`,

```text
relative displacement = 0,
relative phase        = 0.
```

The state-independent overlap is one.  The two-history overlap Gram matrix is

```text
[[1,1],
 [1,1]],
```

with eigenvalues `(0,2)`, so it is strongly positive and rank one.

This off-diagonal is not evidence of a new quantum-geometric phase.  The two
operator histories are literally identical.  Counting their overlap as a new
effect would confuse duplicate operational descriptions with interference.

## Existing-candidate audit

| Candidate | Shared physical interface | Bulk distinction | Causet CCR response | Required intertwiner |
|---|---:|---:|---:|---:|
| Decorated causet diamond | yes | hidden decorations only; same order | yes | response is decoration-blind |
| Rank-4/rank-6 causal predictive fibers | yes | yes | yes on causets | CCR-to-fiber map missing |
| Fibonacci/Turaev--Viro same-boundary logs | yes | yes | not the causet CCR | TV boundary map exists, CCR-to-TV map missing |

No existing construction currently supplies all three ingredients at once:

```text
different causal bulk
+ common certified physical interface
+ canonical transport of the causal Weyl algebra to that interface.
```

The Fibonacci arm is the positive control.  Its distinct bulk logs have a
nonzero boundary cross term because Turaev--Viro theory itself supplies the
boundary state functor.  The causet arm has not yet constructed the analogous
field/interface functor.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Equal order makes equality of untwisted response histories exact. |
| Observable well-defined | CLEAN | `sigma` and all 33 continuations certify the decorated interface. |
| Smuggled assumptions | CLEAN | No new quotient or branch-identification map was introduced. |
| Physical vs algorithmic | CLEAN | The descriptor is invariant under the sibling natural-label swap. |
| Effect size | CLEAN | Relative phase and displacement vanish exactly. |
| Simplest alternative | DECISIVE | Rank one results from identical operator histories. |
| Falsifiability | CLEAN | Any nonzero relative descriptor would have passed the gate. |

## What this tells us to build

The simplest principled next model is a **decoration-sensitive causal
propagator**.  The conserved edge decorations should act as a discrete
connection on the field response, so that a charged field acquires character
transport along causal links:

```text
R_chi(x,y) = sum over causal paths x -> y
             [kinematic path weight] [product of chi(phi_e)].
```

This is not available from causal order alone.  It introduces a declared
matter charge/character `chi`, but it uses exactly the hidden incidence-cycle
data that distinguish interface-equivalent decorated bulks.  It is also the
standard structural way gauge or connection data enter a propagator.

The next minimal gate should use the current `Z3 x Z3` conserved decoration,
not merely the legacy `Z4` display pair:

1. construct two diamond edge assignments differing by one incidence-cycle
   flow but having identical vertex charges;
2. enumerate all nontrivial characters of `Z3 x Z3`;
3. build the character-twisted retarded kernels and chronological response
   descriptors;
4. test whether the interface-equivalent histories acquire a nonzero relative
   phase;
5. verify conjugation covariance, positivity of the interface Gram, spectator
   locality and character-independence of the qualitative result.

If every character remains blind, the causet CCR route lacks the required
bulk/interface sensitivity.  If a conjugate pair produces a covariant relative
phase, we will have the first genuine interface-recombined quantum history in
the causet arm—though cylinder consistency would still remain to be proved.

Machine-readable output: `weyl_interface_recombination_gate.json`.
Implementation: `weyl_interface_recombination_gate.py`.
