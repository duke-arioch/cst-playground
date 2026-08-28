# Schedule-channel fixed-point gate

## Verdict

**EINSELECTION ATTRACTOR PASS / UNIQUE GLOBAL STATE FAIL / `tau` DELETION
FAIL.**

The induced qutrit channel has the exact Schur form

\[
\Phi_F(|a\rangle\langle b|)=F_{ab}|a\rangle\langle b|.
\]

Every tested `F` is positive semidefinite with unit diagonal, so the channel is
CPTP and unital.  The nine matrix units are already its eigenoperators.  All
offdiagonal eigenvalues have modulus below one, while the three diagonal units
have eigenvalue one.  Therefore

```text
fixed operator algebra = all raw-label diagonal matrices = C^3.
```

Repeated schedule use kills every raw-label coherence.  It sends every state
with uniform diagonal—including all previously classified `sigma_s`—to
`I3/3`, but sends a general state to its own diagonal rather than selecting a
unique vacuum.

| support | geometry input | min `|F_ab|` | max `|F_ab|` | pair spread | fixed dim | distance to `I3/3` after 256 uses |
|---|---|---:|---:|---:|---:|---:|
| path_010 | maximally_mixed | 0.818118 | 0.934913 | 0.116794 | 3 | 1.097e-08 |
| path_010 | coherent_product | 0.353553 | 0.707107 | 0.353553 | 3 | 2.037e-13 |
| path_010 | generic_product | 0.791047 | 0.924008 | 0.132961 | 3 | 5.444e-10 |
| star_012 | maximally_mixed | 0.874591 | 0.874591 | 0.000000 | 3 | 2.840e-14 |
| star_012 | coherent_product | 0.500000 | 0.500000 | 0.000000 | 3 | 2.368e-14 |
| star_012 | generic_product | 0.854999 | 0.854999 | 0.000000 | 3 | 3.789e-14 |

## Symmetric versus asymmetric support

On the three-leg star, all three offdiagonal multipliers agree.  For the
coherent product they are exactly `1/2`, and the invariant family closes as

\[
s'={1+\frac12(3s-1)\over3}.
\]

On the path `(0,1,0)`, the three pair multipliers differ.  A generic output is
not a member of the one-parameter `sigma_s` family; the maximum trace distance
from the state inferred only from its reported `s` is
`0.086888`.  Twirling returns it to that family, but
twirling is an additional operation, not part of the colored schedule law.

Thus the fixed coloring creates transient relational anisotropy before all
coherences decay.  A single effective `s` is sufficient on symmetric supports
but not on the full append-only support category.

## Why `tau` remains free

The history evaluation kernel `K_tau` is a separate tensor factor.  Applying
the internal schedule channel leaves its complete matrix—including every
offdiagonal history entry—unchanged with residual
`4.441e-16`.  The
schedule therefore derives an internal-qutrit einselection flow, not the
history coherence coordinate of `M(s,mu,tau)`.

## Architectural result

The useful simplification is narrower than deleting `tau`:

```text
finite schedule use       predicts an internal dephasing channel
repeated use              selects I3/3 inside the uniform-diagonal sector
arbitrary initial state   retains its diagonal probabilities
history K_tau             exactly unchanged
```

This is a real dynamical derivation of the recorded internal endpoint under
repeated scheduling, conditional on the inherited Lüders instrument.  It is
not a unique cosmological-state theorem.

## Gates

| test | status |
|---|---|
| every_overlap_matrix_is_a_positive_correlation_matrix | PASS |
| every_schedule_channel_is_CPTP_unital_Schur_dephasing | PASS |
| full_fixed_operator_algebra_is_exactly_three_dimensional_diagonal | PASS |
| all_offdiagonal_qutrit_coherences_are_strictly_contracted | PASS |
| uniform_diagonal_states_converge_to_I3_over_3_under_repetition | PASS |
| symmetric_star_closes_on_sigma_s_family | PASS |
| asymmetric_path_generically_exits_sigma_s_family | PASS |
| S3_twirl_returns_outputs_to_sigma_s_family_but_is_extra_operation | PASS |
| coherent_star_has_exact_one_half_visibility_map | PASS |
| internal_schedule_channel_leaves_history_K_tau_exactly_unchanged | PASS |
