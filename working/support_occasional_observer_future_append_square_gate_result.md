# Occasional observer future-append-square gate

## Verdict

**PASS: ON THE FIRST CAUSALLY LEGAL FUTURE-APPEND SQUARE, OCCASIONAL OBSERVATION CAN CHANGE ACTUAL CAUSET GEOMETRY, BUT ONLY THROUGH A SEPARATELY CHOSEN COHERENT GEOMETRY EFFECT OR A DESCENDANT RECORD-FEEDBACK KERNEL. SERIAL RECORD CAUSALITY FORCES LATER FEEDBACK INTO THE OBSERVER'S FUTURE, WHILE A SAME-UPDATE JOINT BIRTH/READ INSTRUMENT REMAINS A DISTINCT ALLOWED POSSIBILITY. OBSERVATION RATE SELECTS NEITHER THE SIZE NOR EVEN THE SIGN OF THE GEOMETRIC CHANGE.**

## The first causally honest geometry cell

Start with the intrinsic fifteen-support carrier on `K_(2,6)`.  A support read
uses the whole carrier, so its event `o` is appended above the whole parent.
An anchor `x`, with precursor `{a,b,t_j}`, is spacelike to `o`.  Both orders

```text
o then x     and     x then o
```

are legal and reach the same named endpoint.  A later event `g`, in the future
of `o`, makes the first record-sensitive geometric choice: either `x<g` or
`x` remains incomparable with `g`.  The final causets differ by exactly
`1` causal relation, so this is an actual
topology/order observable rather than a history-label witness.

This delay is structural **for serial record feedback**.  The spacelike anchor
is not in `o`'s future and cannot consult a record produced by `o`.  Making it
do so gives a conditional square defect `0.400`.
The record is available to descendant `g`.  This does not exclude a single
joint, completed-region birth/read instrument correlating a read and an
attachment in one update; C52 already licenses that different locality tier.

## Three sharply different mechanisms

Let `T` be one of the fifteen four-subsets and let `j` be the anchor selected
by `x`.

1. A support-diagonal geometry effect is unchanged by observation, to residual
   `1.110e-16`.
2. The covariant coherent effect

   ```text
   E_j = I/2 + epsilon (|u_in><u_out| + |u_out><u_in|)
   ```

   compares the superpositions `j in T` and `j not in T`.  Observation removes
   its interference by exactly `1-p`.
3. A durable published record may drive a classical descendant kernel with
   `q_in=0.8`, `q_out=0.2`, and `q_no=0.4`.  Its response is
   exactly affine in `p`; conditioned on publication, the support/geometry
   mutual information is `0.249022500` bits.

| observer hazard p | coherent Pr(x<g) | passive diagonal Pr(x<g) | record-feedback Pr(x<g) |
|---:|---:|---:|---:|
| 0.00 | 0.877123617 | 0.600000000 | 0.400000000 |
| 0.05 | 0.858267436 | 0.600000000 | 0.410000000 |
| 0.20 | 0.801698893 | 0.600000000 | 0.440000000 |
| 0.50 | 0.688561808 | 0.600000000 | 0.500000000 |
| 1.00 | 0.500000000 | 0.600000000 | 0.600000000 |

The coherent example shifts by `-0.377123617` from `p=0` to `p=1`,
whereas the record-feedback example shifts by `+0.200000000`.  The
opposite signs are decisive: **more observation has no model-independent
geometric direction.**  It only modulates whichever causal law couples state
or record to the later append.

## Purity, covariance, and refoliation

Both mechanisms have explicit isometric dilations.  Keeping the observer and
geometry records leaves the total state pure; the worst norm/purity residual
is `1.110e-15`.  Mixedness is relative to discarded records.

The effects and the relational predicate `j in T` are covariant under all
`720` permutations of the six tops, with residual
`0.000e+00`.  The `o/x` square commutes branch by branch with
residual `0.000e+00`. Thus the anchor is relational context,
not a privileged label. This does not locate the anchor pointer in every
outcome precursor: unlinked `g` has access to `o` but not to `x`. A strictly
newborn-local realization needs a supplied causal pointer; a regional one
must name a read region containing `x`. No next-parent context update is
defined here. See [the successor audit](c64_successor_interface_audit.md).

## What this settles—and what it does not

This settles the minimal logical architecture:

```text
past carrier -> occasional observer o -> durable/coherent state
              spacelike anchor x      -> common endpoint
                                      -> descendant geometry choice g
```

Events may be nonobservers, private observers, or public observers.  Their
frequency controls decoherence.  But geometry changes only when a later law
reads the surviving coherence or an available durable record.  Neither CST,
support naturality, nor conservation chooses that law, its parameters, or its
sign.

The positive result is therefore conditional, but not cosmetic: both routes
survive an actual append square, serial record causality, positivity, global
purity, spectator locality, and full `S6` covariance.  The hard constraint is
that **later use of a durable fact** is future-directed and relational.  A
same-update joint geometry/read instrument is a separate mechanism, not a
counterexample to this serial statement.

## Tests

| test | status |
|---|---:|
| observer_event_contains_the_full_support_it_reads | PASS |
| serial_record_is_unavailable_to_the_spacelike_anchor | PASS |
| serial_record_is_available_to_the_causal_descendant | PASS |
| same_update_joint_birth_read_instruments_are_not_excluded | PASS |
| both_observer_anchor_birth_orders_are_legal_and_reconverge | PASS |
| anchor_and_observer_are_spacelike_in_both_geometry_branches | PASS |
| link_and_no_link_are_distinct_unlabeled_geometry_types | PASS |
| occasional_observation_instrument_is_trace_preserving | PASS |
| coherent_geometry_effect_is_positive_and_complete | PASS |
| coherent_geometry_response_has_exact_one_minus_p_scaling | PASS |
| passive_diagonal_geometry_is_observation_blind | PASS |
| record_feedback_response_is_exactly_affine_in_p | PASS |
| coherent_and_feedback_dilations_preserve_global_purity | PASS |
| observer_anchor_square_refoliates_branch_by_branch | PASS |
| coherent_law_and_relational_record_rule_are_S6_covariant | PASS |
| published_support_content_correlates_with_future_geometry | PASS |
| illegal_spacelike_record_read_is_detected | PASS |
| observation_frequency_has_no_model_independent_geometry_direction | PASS |

## Reproduction

```text
python working/support_occasional_observer_future_append_square_gate.py
```
