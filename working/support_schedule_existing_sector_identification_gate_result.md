# Existing-sector identification for the global schedule

## Verdict

**ALGEBRAIC `Z3` MATCH / STRICT PHYSICAL REUSE FAIL.**

There is a clean algebraic unification, but not a cost-free physical one.
The binary schedule cannot be a nontrivial character of the existing
`Z3 x Z3` ledger: exhaustive enumeration gives

```text
|Hom(Z3^2,Z2)| = 1.
```

That sole map is trivial.  In contrast,

```text
|Hom(Z3^2,Z3)| = 9,    nontrivial = 8.
```

The read `lambda(a,b)=b` is uniform on a uniform ledger state, is unchanged by
the certified causal middle swap, and is transported unchanged when the
spectator homology summand is appended.  A three-color schedule therefore has
exactly the right character dictionary.

## The viable ternary law

Using a fixed three-color palette on the path gives a positive, normalized,
restriction-consistent all-depth construction with `mu=1/3`:

| records | minimum eigenvalue | normalization | marginal residual |
|---:|---:|---:|---:|
| 1 | 3.333e-01 | 0.000e+00 | 0.000e+00 |
| 2 | 8.649e-02 | 0.000e+00 | 0.000e+00 |
| 3 | 4.250e-02 | 8.674e-19 | 8.674e-19 |
| 4 | 2.083e-02 | 8.674e-19 | 6.939e-18 |

Resolving the color branch by `lambda(a,b)=b` and averaging the nine uniform
ledger values reproduces the ternary colored POVM with residual
`1.735e-18`.  Simultaneously
rotating the palette and `lambda` has residual
`0.000e+00`.  The three-leg star also
passes positivity, normalization, and `mu=1/3` marginals.

The price relative to the path-optimized binary schedule is exact and modest:
the retained signal is `2/3` as large.  The maximum whole-geometry TV becomes
`0.018566` rather than `0.027849`.

## Why this is not yet physical identification

The actual homology register first exists at stage `4`.
The schedule must already be shared when disconnected support components are
assigned their old marginals.  Using the future cycle character at genesis
would therefore preallocate unsupported topology—the same locality error the
cycle-compensator audit excluded.  Matching group types is not matching
registers.

The constructive cone does not repair this.  Its map is

```text
Q = <Omega_history| tensor I3,
```

and transports every internal qutrit state unchanged, with worst conditioned
residual `1.110e-16`.  It supplies no
schedule value and selects no qutrit state.

## Can the free boundary qutrit do both jobs?

Every previously classified `sigma_v` has uniform raw-label diagonal, so a
raw-label publication produces a perfect uniform three-color schedule.  But
making that label a durable classical record dephases the qutrit:

| `v` | input `s` | post-publication `s` | trace distance |
|---:|---:|---:|---:|
| 0.00 | 0.333333 | 0.333333 | 0.000000 |
| 0.25 | 0.500000 | 0.333333 | 0.166667 |
| 0.50 | 0.666667 | 0.333333 | 0.333333 |
| 0.75 | 0.833333 | 0.333333 | 0.500000 |
| 1.00 | 1.000000 | 0.333333 | 0.666667 |

At the coherent endpoint the state moves by trace distance
`0.666667` and `s` falls from
`1` to `1/3`.  Conversely, the nondemolition central read
`{P_+,P_perp}` preserves `sigma_v`, but it is binary and has probabilities
`(s,1-s)`; it is uniform only at the specially tuned `v=1/4`.

A three-outcome instrument with effects `I3/3` is uniform and can preserve the
state, but it contains no qutrit information.  It is just the independent
schedule coin rewritten as an instrument, not an identification.

## The narrowed architecture

There are now two honest branches:

```text
preserve the free quantum phase:
    keep lambda as one explicit classical coordinate of the global boundary state

avoid a second state coordinate:
    select the recorded-label lift s=1/3 and use its same durable label as lambda
```

The second branch is economical, but it is not free: it chooses the internal
record policy and gives up the coherent qutrit phase.  The first retains the
quantum programme but leaves one additional global classical coordinate.
Neither is a new local coupling, and the ternary character match shows that
the extra coordinate has the same `Z3` language as the existing ledger rather
than being an arbitrary bit.

## Gates

| test | status |
|---|---|
| no_nontrivial_binary_character_of_existing_z3_squared_ledger | PASS |
| nontrivial_ternary_characters_exist | PASS |
| causal_automorphism_preserves_a_nontrivial_ternary_character | PASS |
| selected_character_is_uniform_on_uniform_ledger_state | PASS |
| character_survives_certified_direct_sum_spectator_transport | PASS |
| ternary_path_law_is_positive_normalized_and_mu_one_third | PASS |
| ternary_path_restriction_and_palette_covariance_pass | PASS |
| uniform_character_resolution_equals_ternary_colored_law | PASS |
| ternary_star_law_is_positive_normalized_and_mu_one_third | PASS |
| homology_register_fails_genesis_availability_gate | PASS |
| cone_completion_transports_but_does_not_select_internal_state | PASS |
| raw_qutrit_label_gives_uniform_schedule_but_disturbs_phase | PASS |
| central_qnd_binary_read_is_not_generically_uniform | PASS |

## Decision

The requested strict identification fails under the frozen assumptions.  The
useful positive result is narrower: **the optimal candidate is ternary, not
binary, and its law is exactly character-compatible with the CST ledger.**
What remains is a placement/state question, not another search for a local
dynamical coupling.
