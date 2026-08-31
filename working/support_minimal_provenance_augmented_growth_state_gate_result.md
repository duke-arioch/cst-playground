# Minimal provenance-augmented growth-state theorem

## Verdict

**EXACTLY ONE NONSPLIT PROVENANCE TRIT BEYOND THE PUBLIC QUOTIENT IS NECESSARY
AND SUFFICIENT FOR COMPARISON-RELEVANT APPEND GROWTH.**

Let `E_m=A_m` be the symmetric-sum quotient of the full duplicate archive
`D_m=A_m direct-sum A_m`, and let `W_m=A_m/<1>`.  For any later certified
size `M>m`, zero-extension `i_mM` obeys

```text
ker(q_M i_mM)=0.
```

Indeed, if a zero-extended vector equals a global constant in `A_M`, any new
coordinate forces that constant to vanish, and hence the old vector vanishes.
If a candidate state map `f:A_m -> S` is sufficient for the future public
read, then `q_M i_mM` factors through `f`, so `ker(f)=0`.  Every sufficient
state must therefore retain all of `A_m`.

Since

```text
dim A_m=m-1,  dim W_m=m-2,
```

the minimal overhead is exactly one `F3` register.  `A_m` attains the bound,
and its zero-extension append maps compose strictly.

## Certified dimensions

| m | dim D_m | dim E_m | dim W_m | |E_m| | |W_m| |
|---:|---:|---:|---:|---:|---:|
| 3 | 4 | 2 | 1 | 9 | 3 |
| 6 | 10 | 5 | 4 | 243 | 81 |
| 9 | 16 | 8 | 7 | 6561 | 2187 |

## Quantum realization

On counting Hilbert spaces, `|a> -> |zero_extend(a)>` is a strict append
isometry.  Any reversible Stinespring encoding of the public label needs
environment dimension at least

```text
|A_m|/|W_m|=3,
```

and a one-trit fiber coordinate achieves it.  However, this is not an
equivariantly trivial tensor factor.  Relative to any section, causal
isotropy acts as

```text
(w,c) -> (g w, c+kappa(g,w)),
```

where `kappa` satisfies the exact cocycle identity and has nonzero stabilizer
holonomy:

| scale | group order | nonzero cocycle values | stabilizer witness |
|---|---:|---:|---|
| m3 | 6 | 8 | `{'label': [0, 1, 2], 'permutation': [1, 2, 0], 'fiber_translation': 2}` |
| m6 | 720 | 32400 | `{'label': [0, 1, 2, 0, 1, 2], 'permutation': [1, 2, 0, 4, 5, 3], 'fiber_translation': 2}` |

Thus the provenance trit is a nonsplit fiber, not an independently removable
spectator.  The public Hilbert retract is a read of this state, not a
replacement for it.

## Scope

`E_m` is minimal only for the symmetric comparison channel in this declared
support family.  The complete edge/cycle archive can contain additional
anti-diagonal and context-readable information and remains the fundamental
source of truth.  The theorem neither derives the complex counting metric nor
licenses deletion of that larger archive.

## Gates

| test | status |
|---|---|
| input_divisibility_and_composition_gates_pass | PASS |
| A_m_to_W_m_is_an_exact_p_to_one_fiber_extension | PASS |
| every_later_public_read_is_injective_on_the_minimal_archive | PASS |
| future_read_injectivity_forces_every_sufficient_compression_to_be_injective | PASS |
| exactly_one_provenance_trit_is_necessary_and_sufficient_beyond_W_m | PASS |
| minimal_archive_append_is_strictly_associative_and_subgroup_covariant | PASS |
| counting_Hilbert_append_maps_are_strict_isometries | PASS |
| minimal_Stinespring_environment_has_dimension_p_and_is_achieved | PASS |
| provenance_action_is_an_exact_nontrivial_skew_product_cocycle | PASS |
| stabilizer_holonomy_obstructs_an_equivariant_section | PASS |
| public_retract_is_a_read_of_not_a_replacement_for_the_minimal_archive | PASS |
| scope_does_not_replace_the_full_edge_archive_or_derive_the_read_metric | PASS |
