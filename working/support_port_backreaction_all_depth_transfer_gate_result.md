# All-depth port-backreaction transfer gate

## Verdict

**PASS: THE QUANTUM-STATE DEPENDENCE OF CAUSAL GROWTH PERSISTS AT ALL DEPTHS;
IT IS NOT A ONE-STEP TRANSIENT.**

The full 81-dimensional carrier reduces exactly, for geometry purposes, to the
joint spectrum `(c0,c1) in {-1,0,+1}^2` of the two commuting schedule-edge
bridge observables. Full Lüders record paths and the spectral model agree to
`2.776e-16`. For every sector and tested coupling,
the exact rational transition rows normalize identically; stationary residuals
are at most `3.227e-16`.

## Boundary-state spectral content

For each schedule edge,

```text
coherent:  p(-)=1/2-sqrt(2)/3, p(0)=0,   p(+)=1/2+sqrt(2)/3
dark:      p(-)=1/9,             p(0)=7/9, p(+)=1/9.
```

The coherent carrier therefore consists almost entirely of positive,
repeatable bridge sectors. The dark carrier is mostly the zero sector, where
sharp publication is operationally fair and repeated outcomes remain random.
This is the elementary reason their long-run geometries differ.

There is also a correction to the previous word "dark." The maximally mixed
carrier is fixed by the **nonselective** channel, but it is not pathwise dark
when records are retained. Two consecutive sharp records repeat with
probability `11/18`, not `1/2`. Repeated causally available records identify
the QND spectral sector almost surely whenever `|gamma|<1/4`. Thus its
asymptotic predictive activity is nonzero even though its first sharp outcome
has zero bias and its one-step unread geometry response vanishes.

## Exact finite transfer

The augmented state is the 28-state current-tip preorder together with two
latest record heads. Starting from genesis, no sector exceeds
`190` reachable augmented states. All results
below are stationary occupation laws from genesis, including absorption
weights if a transfer has more than one closed class.

| gamma | tip-geometry TV | pair-frequency TV | coherent closure | dark closure | coherent predictive activity | dark predictive activity |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0.000000000 | 0.000000000 | 0.160000000 | 0.160000000 | 0.013333333 | 0.002962963 |
| 1/32 | 0.041207425 | 0.041126025 | 0.160314953 | 0.159763493 | 0.013351381 | 0.002948277 |
| 1/16 | 0.087366271 | 0.086177203 | 0.161027738 | 0.159118713 | 0.013109093 | 0.002904382 |
| 3/32 | 0.138844663 | 0.135936967 | 0.161790384 | 0.158282978 | 0.012633585 | 0.002831882 |
| 1/8 | 0.195848229 | 0.191943343 | 0.162252413 | 0.157709323 | 0.011952614 | 0.002732231 |
| 5/32 | 0.258759544 | 0.256941032 | 0.162057262 | 0.158283649 | 0.011094819 | 0.002608823 |
| 3/16 | 0.335759330 | 0.335759330 | 0.160838374 | 0.161780560 | 0.010089985 | 0.002469951 |
| 7/32 | 0.436834105 | 0.436834105 | 0.158214859 | 0.171942026 | 0.008969353 | 0.002338182 |
| 6/25 | 0.524963176 | 0.524963176 | 0.155425327 | 0.186498489 | 0.008157957 | 0.002285269 |
| 1/4 | 0.573528940 | 0.573528940 | 0.153786605 | 0.196835697 | 0.007765971 | 0.002288315 |

At `gamma=0`, both boundary states recover exactly the same classical geometry.
For every tested nonzero coupling the stationary tip-preorder and pair-frequency
laws separate. At `gamma=1/4`,

```text
stationary tip-geometry TV  = 0.573528940
stationary pair-frequency TV = 0.573528940
```

Thus the earlier one-step TV `sqrt(2)/9` neither vanishes nor by itself states
the asymptotic effect; the all-depth transfer supplies the correct long-run
observables.

## The endpoint is dynamically singular

For `|gamma|<1/4`, every tested sector has a single recurrent class and every
schedule edge retains a positive asymptotic sharp-closure rate. At the
positivity endpoint, an adverse head makes its own matching-edge probability
zero. In a zero bridge sector, a negative random record can therefore become
permanent. The endpoint remains a valid normalized append law with one
recurrent class from genesis, but it loses strict positivity and repeated
access to every record head.

Consequently, if strict positive remeasurement of every port is promoted to
an axiom, the allowed interval becomes the open range `|gamma|<1/4`. It still
does not select a unique nonzero coupling.

## Interpretation

The persistent difference is not a simulation artifact, a birth-index clock,
or an observer's posterior. It is an exact stationary property of the physical
record-conditioned append kernel. But its simplest correct interpretation
remains modest: the model is a finite semiclassical quantum causal process.
It has not derived a coherent quantum measure on causets, scalable spatial
width, an infrared metric, or Einstein dynamics.

Most importantly, all-depth consistency does **not** pin `gamma`. It rules out
the closed endpoint only if mixing is demanded, while every interior value
tested remains normalized, positive, stationary, and state-sensitive. The next
constraint, if one exists, must come from cross-context composition, scalable
port refinement, or an infrared requirement—not from recurrence alone.

## Gates

| test | status |
|---|---|
| bridge_projectors_resolve_the_exact_minus_zero_plus_spectrum | PASS |
| coherent_and_dark_joint_sector_weights_match_closed_form_products | PASS |
| full_81D_Lueders_record_paths_equal_the_spectral_reduction | PASS |
| maximally_mixed_carrier_is_nonselectively_invariant_but_not_pathwise_dark | PASS |
| all_reachable_transition_rows_are_exactly_normalized | PASS |
| all_transition_probabilities_are_nonnegative_on_the_scan | PASS |
| all_stationary_occupation_laws_are_normalized | PASS |
| all_stationary_occupation_laws_close | PASS |
| zero_coupling_recovers_boundary_state_independent_geometry | PASS |
| every_tested_nonzero_interior_coupling_has_persistent_state_dependent_tip_geometry | PASS |
| every_tested_nonzero_interior_coupling_has_persistent_state_dependent_pair_frequencies | PASS |
| maximal_coupling_retains_nonzero_asymptotic_geometry_separation | PASS |
| every_interior_sector_is_ergodic_on_its_reachable_recurrent_support | PASS |
| every_interior_spectral_sector_is_remeasured_at_positive_asymptotic_rate | PASS |
| retained_records_generate_nonzero_asymptotic_predictive_activity_from_the_initially_dark_state | PASS |
| endpoint_absorbing_structure_is_detected_not_silently_averaged_away | PASS |
| all_depth_consistency_does_not_select_a_unique_gamma | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | Commuting bridge spectra reduce the problem to finite exact transfer; no Monte Carlo is used. |
| Observable well-defined | CLEAN | Stationary tip-preorder, pair-choice, closure, and record-activity laws are intrinsic to the augmented process. |
| Smuggled assumption | CLEAN WITH PRICE | No new law beyond the declared `gamma` feedback is added; spectral sectors are an exact reduction, not hidden extra physics. |
| Physical vs algorithmic | CLEAN | Results use the Markov occupation law and causal heads, never natural birth number as an observable. |
| Effect size | CLEAN | Both transient and stationary TVs are reported separately over the full allowed coupling scan. |
| Simplest alternative | CLEAN | QND sorting of the boundary spectral mixture explains the effect; no claim of emergent gravity is made. |
| Falsifiability | CLEAN | Vanishing stationary TV for all nonzero gamma or failure of spectral/full-path agreement would reject persistence. |

Reproduction:

```text
python working/support_port_backreaction_all_depth_transfer_gate.py
```
