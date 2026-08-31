# Law/state cone-boundary criticality gate

## Verdict

**THE GENERIC LAW/STATE CONE FACE IS NOT A CRITICAL LOCUS IN THE MINIMAL CHARGE-RESOLVED ACTIVE-FRONT MODEL. At equality the unique zero-retirement pair 1+2 deterministically fuses to charge 0, so it is self-destroying rather than absorbing. Exact finite-K chains remain irreducible, aperiodic, and have positive stationary retirement for three maximally different two-birth correlation policies. The only inherited gelling point is the closure endpoint q0=1,t=1/3, where every retirement channel vanishes.**

## Exact boundary mechanism

For fixed `q0=1/4`, the equality face is `t=1/5`, `r=2`, with survival
values `(1/4,1/2,1)`.  The only unordered pair with zero retirement is
`(1,2)`.  But its forced survival update is

```text
(1,2) -> (0,b),
```

so the exceptional pair destroys itself and creates a charge-zero handle.
It is not an absorbing sector.  With independent input charges, the exact
one-step mean retirement on this face is `43/100`; loss of the minimum
one-step retirement bound is therefore not loss of retirement activity.

## Exact finite-width charge chains

The chain uses uniform handle-pair selection and the certified fusion update.
The one-newborn marginal is fixed to `p=(t,(1-t)/2,(1-t)/2)`.  The still-open
two-newborn state is not hidden: independent, perfectly equal, and perfectly
conjugate joint births are tested as three extreme correlation controls with
the same marginals.

| K | two-birth policy | states | recurrent classes | spectral gap | K times gap | stationary retirement |
|---:|---|---:|---:|---:|---:|---:|
| 2 | independent | 6 | 1 | 0.730000 | 1.460000 | 0.498031 |
| 2 | equal_pair | 6 | 1 | 0.735425 | 1.470850 | 0.518443 |
| 2 | conjugate_pair | 6 | 1 | 0.294158 | 0.588316 | 0.439236 |
| 3 | independent | 10 | 1 | 0.736898 | 2.210693 | 0.496475 |
| 3 | equal_pair | 10 | 1 | 0.770449 | 2.311346 | 0.503789 |
| 3 | conjugate_pair | 10 | 1 | 0.562734 | 1.688201 | 0.475339 |
| 4 | independent | 15 | 1 | 0.552671 | 2.210683 | 0.496195 |
| 4 | equal_pair | 15 | 1 | 0.569167 | 2.276670 | 0.500527 |
| 4 | conjugate_pair | 15 | 1 | 0.531922 | 2.127689 | 0.483475 |
| 6 | independent | 28 | 1 | 0.368621 | 2.211724 | 0.496016 |
| 6 | equal_pair | 28 | 1 | 0.372582 | 2.235491 | 0.498439 |
| 6 | conjugate_pair | 28 | 1 | 0.362542 | 2.175254 | 0.488995 |
| 8 | independent | 45 | 1 | 0.276517 | 2.212138 | 0.495948 |
| 8 | equal_pair | 45 | 1 | 0.278359 | 2.226872 | 0.497631 |
| 8 | conjugate_pair | 45 | 1 | 0.273651 | 2.189212 | 0.491104 |
| 12 | independent | 91 | 1 | 0.184374 | 2.212484 | 0.495890 |
| 12 | equal_pair | 91 | 1 | 0.185071 | 2.220852 | 0.496935 |
| 12 | conjugate_pair | 91 | 1 | 0.183282 | 2.199379 | 0.492901 |
| 16 | independent | 153 | 1 | 0.138290 | 2.212636 | 0.495865 |
| 16 | equal_pair | 153 | 1 | 0.138655 | 2.218480 | 0.496622 |
| 16 | conjugate_pair | 153 | 1 | 0.137717 | 2.203468 | 0.493703 |
| 20 | independent | 231 | 1 | 0.110636 | 2.212722 | 0.495850 |
| 20 | equal_pair | 231 | 1 | 0.110861 | 2.217211 | 0.496444 |
| 20 | conjugate_pair | 231 | 1 | 0.110284 | 2.205672 | 0.494158 |

Every displayed chain is exactly row-normalized, irreducible, aperiodic, and
has one recurrent class.  Thus no closed zero-retirement charge sector appears
at the generic cone face, even under extreme changes of newborn correlation.

## Approach to the face at fixed law scale

For `K=12`, `q0=1/4`, and independent newborns:

| t | distance above face | spectral gap | stationary retirement |
|---:|---:|---:|---:|
| 1/5 | 0.000000 | 0.184374 | 0.495890 |
| 21/100 | 0.010000 | 0.182842 | 0.531066 |
| 1/4 | 0.050000 | 0.177002 | 0.638699 |
| 1/3 | 0.133333 | 0.166667 | 0.750000 |

The gap remains finite on reaching equality.  Any decrease with `K` is the
ordinary local-update slowdown already present away from the face, not a new
boundary singularity.

## The actual zero-retirement endpoint

Along the equality face write `sqrt(q0)=s`, so `t=s/(2+s)`.  Only the closure
endpoint `s=1` makes all three survival values equal to one:

| s | q0 | t | charge spectral gap | stationary retirement |
|---:|---:|---:|---:|---:|
| 0.50 | 0.250000 | 0.200000 | 0.184374 | 0.495890 |
| 0.75 | 0.562500 | 0.272727 | 0.179036 | 0.293289 |
| 0.90 | 0.810000 | 0.310345 | 0.172112 | 0.127377 |
| 0.99 | 0.980100 | 0.331104 | 0.167222 | 0.013277 |
| 1.00 | 1.000000 | 0.333333 | 0.166667 | 0.000000 |

The charge chain can continue mixing when retirement vanishes, so its spectral
gap is not itself the mass critical observable.  The physically relevant fact
is that stationary retirement tends to zero; at the endpoint the active-mass
process is exactly the previously proved `rho=0` gelling model.

## Consequence

The compatibility cone remains a genuine law/state restriction, but its
generic equality face should be called the **zero-retirement-channel face** or
**loss-of-uniform-ellipticity face**, not a critical surface.  The only
intrinsically selected continuum candidate supplied by this mechanism is its
endpoint `(q0,t)=(1,1/3)`.  Even there, the present evidence establishes a
gelling instability, not a spacetime continuum limit.

Large boundary simulations are therefore rejected.  If this direction is
continued, the next analytic target is endpoint scaling of active mass as
`q0->1` with `K->infinity`, with charge/mass correlations retained.

## Gates

| test | status |
|---|---:|
| equality_face_has_only_the_opposite_nonzero_zero_retirement_pair | PASS |
| zero_retirement_pair_fuses_to_zero_and_is_not_preserved | PASS |
| representative_boundary_iid_retirement_is_exactly_43_over_100 | PASS |
| all_exact_transition_rows_are_normalized | PASS |
| all_boundary_chains_are_irreducible_for_every_width_and_correlation_control | PASS |
| all_boundary_chains_are_aperiodic | PASS |
| all_boundary_chains_have_one_recurrent_class | PASS |
| all_boundary_stationary_retirement_rates_are_strictly_positive | PASS |
| boundary_gap_is_positive_on_every_tested_finite_width | PASS |
| every_correlation_policy_control_has_positive_boundary_gap | PASS |
| fixed_width_gap_is_not_smaller_on_reaching_the_face | PASS |
| retirement_activity_vanishes_at_the_q0_one_endpoint_control | PASS |
| generic_face_points_have_positive_retirement_activity | PASS |


## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | The self-destroying exceptional pair and exact finite transition matrices replace a scaling simulation. |
| 2. Observable well-defined | CLEAN | Recurrent classes, spectral gap, and stationary retirement are properties of the charge transition operator. |
| 3. Smuggled assumptions | FLAG PRICED | The two-newborn joint state is not derived; three extreme fixed-marginal controls are reported separately. |
| 4. Physical vs artifact | CLEAN | Unordered charge counts remove handle labels, birth order, and random-seed dependence. |
| 5. Effect size | CLEAN | The representative face has exact iid retirement `43/100`; numerical gaps and activities are reported directly. |
| 6. Simplest alternative | CLEAN | The result favors the boring explanation: a one-step ellipticity bound was lost, not a phase transition found. |
| 7. Falsifiability | CLEAN | A closed zero-retirement class, boundary-specific gap collapse, or vanishing generic-face activity would reverse the verdict. |

## Reproduction

```text
python working/support_law_state_cone_boundary_gate.py
```
