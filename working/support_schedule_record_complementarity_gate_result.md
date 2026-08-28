# Record-algebra complementarity gate

## Verdict

**STRICT RECORD-ALGEBRA COMPLEMENTARITY PASS / FULL-DILATION SATURATION
CONTROL.**

For schedule values `i,j`, let `V_ij` be the offdiagonal multiplier of the
controlled Lüders dilation, let `D_record` be the total-variation
distinguishability of the published geometry outcomes, and let `B_record` be
their classical root fidelity.  Then

\[
|V_{ij}|\le B_{\rm record},\qquad
B_{\rm record}^2+D_{\rm record}^2\le1,
\]

so

\[
|V_{ij}|^2+D_{\rm record}^2\le1.
\]

The first inequality is the triangle inequality after resolving the dilation
by published outcome.  The second is the classical fidelity/variation bound.
The finite gate checks `42` rows spanning the asymmetric path, the
symmetric star, five pure controls, and two mixed controls.

## Exact coherent-path values

| pair | `V` | `D_record` | `B_record` | `1-V^2-D_record^2` | `D_full` |
|---|---:|---:|---:|---:|---:|
| (0, 1) | 0.353553 | 0.707107 | 0.544331 | 0.375000 | 0.935414 |
| (0, 2) | 0.500000 | 0.693627 | 0.666667 | 0.268882 | 0.866025 |
| (1, 2) | 0.707107 | 0.471405 | 0.816497 | 0.277778 | 0.707107 |

The `1/sqrt(2)` family is exact, but the published record is strictly below
saturation.  Its three gaps are order one.  If the complete coherent
postmeasurement geometry is also available, the two conditional outputs are
pure and

\[
D_{\rm full}=\sqrt{1-|V|^2}.
\]

Hence `V^2+D_full^2=1` to residual
`0.000e+00` for every pure control.  This is the general
two-pure-state identity.  It is not evidence that the classical geometry
record possesses the missing information.

## Physical content

The model-specific theorem is therefore not a new derivation of the abstract
Englert inequality.  It is the placement theorem:

```text
complete quantum dilation   contains the saturating which-schedule information
published geometry record   receives a strict coarse-graining of that information
```

That makes the earlier read/unread exclusivity principle quantitative and
observer-algebra relative.

## Gates

| test | status |
|---|---|
| every_conditional_schedule_instrument_is_normalized | PASS |
| coherent_path_values_match_exact_algebraic_numbers | PASS |
| instrument_visibility_never_exceeds_record_root_fidelity | PASS |
| classical_record_fidelity_and_TV_obey_duality_bound | PASS |
| record_algebra_visibility_and_distinguishability_obey_complementarity | PASS |
| published_record_is_strictly_below_saturation_on_coherent_path | PASS |
| full_quantum_dilation_saturates_for_all_pure_controls | PASS |
| record_and_full_dilation_distinguishability_are_not_conflated | PASS |
