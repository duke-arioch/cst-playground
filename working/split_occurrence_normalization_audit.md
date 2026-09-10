# Occurrence normalization with splits

## Result: an obstruction and a bounded positive control

**16 diagnostics pass, including expected rejection controls.** This is not
16 checks certifying a new physical growth law.

1. Fixed positive operation-type weights, normalized over the current enabled
   menu, cannot satisfy the split/transport independent-order square. The
   obstruction is analytic and already occurs with two co-located carriers.
2. A supplied finite-horizon continuation weighting gives positive normalized
   probabilities and satisfies every tested independent-order square.
3. The flat-terminal constructions at different horizons are not projectively
   consistent: their probabilities for an earlier event disagree after
   marginalization. They are not one indefinite growth law.

Thus the compatible split has not been ruled out. A simple selector has been
ruled out, and a boundary-dependent alternative has been exhibited without
adopting it. This follows the [split composition audit](split_composition_audit.md).

## What is being normalized

The exploratory menu contains transport T, one-to-two split S, co-located pair
retention Kc, incomparable-parent pair retention Ki, and incomparable-parent
compact fusion F. Each operation consumes particular live input versions.
Comparable-parent joins and co-located full-input compact fusion remain
disabled. Splits add one regular live carrier; fusion removes one, while its
fresh edges preserve the complete input information.

Every supplied operation J_a is an isometry on its declared input. With
orthogonal occurrence labels, scalar weights define a normalized instrument
when sum_a p(a|s)=1, since sum_a p(a|s) J_a* J_a=I. This is a classical
occurrence-choice layer around the already supplied quantum maps. It does
not exhaust coherent alternatives without occurrence labels.

The independent-order condition tested here is

```text
p(a|s) p(b|s_a) = p(b|s) p(a|s_b)
```

when a,b consume disjoint live versions and the complete marked endpoints
agree after swapping their newborn enumeration labels. Equalities of this
kind are not, alone, a full Bell-causality, spectator-locality or unlabeled
causet-measure theorem. The audit assumes the previously certified local
maps and uses their typed enabling rules; it does not rerun quantum tensors.

## Analytic rejection of fixed locally normalized weights

Assign nonnegative fixed weights tau,sigma,kappa_c,kappa_i,phi to
T,S,Kc,Ki,F, with tau>0 and sigma>0. Set

```text
p(a|s) = w(a)/Z(s),     Z(s) = sum_enabled w(a).
```

Start with A,B at the same source. Consider S_A and T_B. They are independent
operations with matching complete endpoint maps, but their first-step
successors have different menus:

| Context | T choices | S choices | Kc choices | Ki choices | F choices |
|---|---:|---:|---:|---:|---:|
| Initial | 2 | 2 | 1 | 0 | 0 |
| After S_A | 3 | 3 | 1 | 0 | 0 |
| After T_B | 2 | 2 | 0 | 0 | 0 |

The two split children are co-located; the spectator B is at a comparable
older owner. After T_B, the two carriers have comparable owners and no pair
operation is enabled. Consequently

```text
Z(s_S) - Z(s_T) = tau + sigma + kappa_c > 0.
```

Both path numerators are tau*sigma, so the independent square fails. No
tuning of these nonnegative constants can fix it while keeping T and S
positive. Even removing both kinds of join does not remove this obstruction.
With all weights one, the path probabilities are 1/35 and 1/20.

The older comparable-owner T/T witness also survives: moving the old-owner
carrier first enables Ki and F, whereas moving the newer-owner carrier first
does not. Its successor normalizer difference is kappa_i+phi. A transport-only
control at fixed carrier count has no such normalization obstruction.

This is a theorem about this weight ansatz. It is not a theorem excluding all
configuration-dependent probabilities, all quantum occurrence mechanisms,
or all growth laws. Split amplitudes c_t do not cure this scalar problem:
their column normalization already gives J_S*J_S=I.

## Finite-horizon continuation construction

For a declared number r of remaining births define

```text
h_0(s) = 1,
h_r(s) = sum_a w(a) h_(r-1)(s_a),
p_r(a|s) = w(a) h_(r-1)(s_a) / h_r(s).
```

Here h counts weighted ordered continuations, with a supplied flat terminal
weight. It is not a neutral measure on unlabeled endpoint geometries: those
can have different numbers of ordered histories. It is also not an online
local mechanism merely because it can be written as a conditional probability.
Its continuation dependence is explicit.

For positive weights, all enabled choices have positive probabilities and
rows sum to one. For an independent square,

```text
p_r(a|s) p_(r-1)(b|s_a)
  = w(a) w(b) h_(r-2)(s_ab) / h_r(s).
```

The reversed expression is equal because the endpoints and fixed type-weight
products agree. Complete path probabilities telescope to the product of
operation weights divided by the initial h. These are analytic finite-horizon
identities, not effects discovered by simulation.

The exact rational check uses weights (1,1,1,1,1) and (2,3,5,7,11), in the
order T,S,Kc,Ki,F. Ordered history counts through four births are
1,5,27,215,2345. In each family:

- All 550 independent squares with enough remaining births pass exactly.
- The corresponding locally normalized control fails 470 of those squares.
- All 2345 complete paths telescope correctly and have total mass one.
- The transition census preserves old Hasse edges, exact parent sets and
  the declared live-count changes.

For the two-birth uniform witness, both corrected paths have probability
1/27. This proves that finite positivity, normalization and these independent
squares are mutually compatible on the enlarged menu. It does not prove the
stronger physical locality requirements.

## The horizon cannot be hidden

The uniform construction changes the first-event distribution as the terminal
cut changes:

| Remaining births | Initial partition h | Probability of S_A | Probability of T_B |
|---|---:|---:|---:|
| 1 | 5 | 1/5 | 1/5 |
| 2 | 27 | 7/27 | 4/27 |
| 3 | 215 | 66/215 | 28/215 |
| 4 | 2345 | 818/2345 | 247/2345 |

Marginalizing the two-birth law gives probability 7/27 for the first S_A,
not the one-birth law's 1/5: an exact gap of 8/135. Therefore this family with
h_0=1 at each terminal cut is not projectively consistent. Each fixed-horizon
law has consistent ordinary marginals of its own; it is their identification
with separately reinitialized shorter-horizon laws that fails.

No inference about convergence or an infinite-horizon limit follows from
these four entries. The preference for splits here comes from counting more
ordered future continuations, not a derived physical preference for branching
or a prediction about geometry.

## What remains, and the next useful question

Compatible quantum event maps and compatible probabilities for choosing them
are distinct achievements. This audit establishes a restricted obstruction
and a finite existence control, not a completed dynamics.

Within the continuation-weight construction, a single cut-consistent law
would require a compatible positive family H_n on allowed configurations,
with

```text
H_n(s) = sum_a w(a) H_(n+1)(s_a),
p_n(a|s) = w(a) H_(n+1)(s_a) / H_n(s).
```

Here n is the birth grade used to state consistency, not derived physical
time. A common family, rather than resetting terminal data to one at each
cut, would supply the required compatibility within this ansatz. Existence,
selection, uniqueness, locality and boundary interpretation remain open.
This does not prove that every possible law must have this form or that a
cosmological boundary-state postulate is necessary.

The next bounded task should test that compatibility problem analytically
with ownership-sensitive configurations, including spectator controls. It
should not be a long horizon scan, a coefficient fit or a geometry simulation.
In particular, permitting configuration dependence to repair normalization
must not quietly be advertised as proving local causality.

## Premortem and evidence limits

| Check, in order | Status | Note |
|---|---|---|
| 1. Analytic first | CLEAN | Successor menu counts prove the restricted obstruction; telescoping proves the finite control. |
| 2. Observable | CLEAN | Exact path probabilities compare certified matching marked endpoints. |
| 3. Assumptions | CLEAN for the audit | Fixed type weights and a flat future terminal choice are explicitly supplied, not selected laws. |
| 4. Algorithm artifact | CLEAN for the audit | Future-history counting is identified as the source of the bias, not interpreted as emergent physics. |
| 5. Scale | CLEAN | The marginal discrepancy is exactly 8/135; no scaling extrapolation is made. |
| 6. Alternative explanation | CLEAN | Changing future menu multiplicity accounts for both the failure and the correction. |
| 7. Falsifier | FLAG for indefinite-law promotion | The two-horizon marginal test fails; promotion stops here. |

The premortem flag blocks calling the finite family one indefinite law; it
does not invalidate its finite identities. All computations use integers
and rational probabilities. Upstream menu/composition certificates are checked
and hashed. The new typed menu reimplements S/T/K/F bookkeeping with lineage
identities stable under independent reordering; it is not an adopted replacement
for the earlier menu. No split coefficient, occurrence selector, boundary
state, new source or prediction ID is installed.

Run `python working/support_split_occurrence_normalization_gate.py`.
[Script](support_split_occurrence_normalization_gate.py),
[certificate](support_split_occurrence_normalization_gate.json).

Follow-up: [cut consistency and spectators](cut_spectator_continuation_audit.md)
constructs an exact indefinitely extendible law on an explicitly capped
control and verifies isolated-sector odds. Its stationary active-state
construction has an analytic obstruction on the unrestricted positive menu;
no cap or occurrence law is adopted.
