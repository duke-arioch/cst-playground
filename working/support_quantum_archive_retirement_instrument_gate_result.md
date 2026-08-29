# Quantum archive / active-pointer retirement instrument gate

## Verdict

**QUANTUM RETIREMENT SINK LIFT PASSES AS AN EXTERNAL POINTER-ARCHIVE
INSTRUMENT.**

The construction does not trace away a losing carrier.  Every microscopic
carrier remains in one immutable, possibly highly correlated quantum archive.
An active block contains an additive mass and a classical pointer law selecting
which archived carrier is exposed to subsequent growth reads.

For masses `n,m`, the local cap instrument has three flags:

```text
survive-left  : (1-rho)n/(n+m),
survive-right : (1-rho)m/(n+m),
retire        : rho.
```

Its Kraus operators are `K_f=sqrt(p_f)|f> tensor I_archive`.  They satisfy
`sum_f K_f^dagger K_f=I` to residual
`0.000e+00`; the Choi minimum eigenvalue
is `-9.357e-16`.  Every normalized branch
leaves an arbitrary correlated archive unchanged.  Survival then appends one
fresh carrier; retirement appends two.  Tracing those births returns the old
archive with maximum residual
`5.551e-17`.

## Active read and no-cloning

Conditioned on survival, the pointer exposes

```text
R_nm(rho_AB) = [n rho_A + m rho_B]/(n+m),
```

exactly reproducing the previously derived weighted-reservoir channel on an
arbitrary correlated input; residual
`5.551e-17`.  The full
archive is still present only once.  The tempting map
`rho_AB -> rho_AB tensor R_nm(rho_AB)` is not a quantum channel: its explicit
convex-linearity residual is
`0.003131`.
The pointer channel's corresponding residual is
`1.388e-17`.

Thus the lift avoids the broadcasting obstruction by changing the ontology of
the coarse carrier: it is an index/read into durable quantum history, not a
new copy of an old quantum state.

## Disjoint branch-resolved refoliation

Two disjoint caps were applied to an arbitrary correlated four-carrier state.
Each cap has survive-left, survive-right, and retire outcomes, giving nine joint
branches.  The complete classical outcome law has exact order TV
`0`.  The maximum record-resolved
quantum residual is
`0.000e+00`, and the old
four-carrier archive is preserved to
`5.551e-17`.  Because the classical
growth selector is the constant rate selected by the previous gate, its
normalized DGC cylinder remains exact as well.

This is covariance before averaging over either retirement or pointer choice.

## Overlapping caps and the read boundary

For block masses `(2, 3, 5)`, the two survival bracketings give
the same final pointer law

```text
{a: 1/5, b: 3/10, c: 1/2},
```

and the external pointer-plus-archive CQ channel agrees to residual
`0.000e+00` on an arbitrary
correlated archive.  The exposed active quantum read is also identical to
`0.000e+00`.

The full binary selector transcript does **not** agree.  Its TV distance on
this witness is `7/10` and remains
nonzero throughout the audited positive mass grid (range
`2/7` to
`10/11`).  This reproduces rather than
evades the earlier weighted-reservoir limitation.

Therefore the precise covariance statement is:

> A regional cap is associative on its current active pointer and immutable
> quantum archive.  Internal binary selector records are either outside that
> cap read or label genuinely distinct bracketed causal histories.

It is not consistent to make every internal selector coin a public observable
and simultaneously claim full cap associativity.

## Consequence

The classical non-gelling retirement model now has a no-deletion CPTP quantum
lift on arbitrary correlated carriers.  Together, the two gates establish a
coherent toy architecture: immutable quantum history, a bounded active pointer
frontier, constant DGC-compatible competition, and local retirement.

What remains free has not disappeared: the active-handle/pointer ontology,
fixed-width replacement, retirement probability `rho`, and the external read
restriction are model inputs.  The next useful gate is no longer another sink
construction.  It is compatibility with the original decorated-CST core:
Bell causality and the `Z3` incidence/homology conservation law must survive
pointer retirement and reactivation.

## Gates

| test | status |
|---|---|
| instrument_branch_weights_sum_to_one | PASS |
| direct_sum_flag_instrument_is_trace_preserving | PASS |
| direct_sum_flag_instrument_has_positive_Choi_matrix | PASS |
| instrument_output_is_positive_and_normalized | PASS |
| every_branch_preserves_the_arbitrary_correlated_archive | PASS |
| unread_instrument_preserves_the_archive_exactly | PASS |
| survival_appends_one_carrier_without_changing_old_archive | PASS |
| retirement_appends_two_carriers_without_changing_old_archive | PASS |
| active_pointer_read_reproduces_weighted_reservoir_channel | PASS |
| active_pointer_read_is_a_valid_density_matrix | PASS |
| pointer_archive_channel_is_convex_linear | PASS |
| naive_archive_tensor_active_copy_is_rejected_as_nonlinear | PASS |
| all_nine_disjoint_quantum_outcome_branches_have_order_independent_records | PASS |
| all_nine_disjoint_quantum_outcome_branches_refoliate_exactly | PASS |
| disjoint_transactions_preserve_arbitrary_four_carrier_correlations | PASS |
| external_overlapping_current_pointer_channel_is_associative | PASS |
| external_active_quantum_read_is_associative_on_correlated_input | PASS |
| durable_internal_selector_transcript_is_not_associative | PASS |
| cap_covariance_scope_is_explicitly_external_not_full_transcript | PASS |
| constant_growth_selector_DGC_result_is_preserved | PASS |
| rho_and_pointer_archive_are_model_inputs_not_bare_CST_theorems | PASS |
| continuum_quantum_gravity_is_not_established | PASS |


## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | Kraus completeness, pointer laws, and branch products determine the result before simulation. |
| 2. Observable well-defined | CLEAN | Immutable archive state, current active pointer, external cap read, and internal selector transcript are kept distinct. |
| 3. Smuggled assumptions | FLAG PRICED | Pointer ontology and the external read restriction are new model choices, not deductions from bare CST. |
| 4. Physical vs artifact | CLEAN | Disjoint equality is record-resolved and tested on arbitrary correlations; no step counter or proposal order enters. |
| 5. Effect size | CLEAN | CPTP and refoliation residuals are algebraic zero-level tests rather than small dynamical effects. |
| 6. Simplest alternative | CLEAN | The nonlinear archive-plus-copy control fails explicitly, showing why an active pointer is needed. |
| 7. Falsifiability | CLEAN | Negative Choi spectrum, altered old-archive state, nonzero disjoint branch residual, or failure of the reservoir marginal would reject the lift. |

Reproduction:

```text
python working/support_quantum_archive_retirement_instrument_gate.py
```
