# Handoff: closing the categorical PBC support hexagon

## Question

After quotienting marked Fibonacci closures by the glued-face `S3` action,
parallel-edge equalities and every support rectangle leave one canonical
incidence hexagon, with closure triple

```text
(000000, 010101, 110111).
```

Does this define a genuine Bell-compatible holonomy, or is it removed by
categorical coherence or a legal growth-consistency relation?

## Answer on the finite sphere web

The holonomy is compatible with product Bell causality and closure covariance,
but it is removed by the full-edge-density elementary `1 -> 3` Turaev--Viro
kernel recursion.  No separate F/pentagon identity is needed for this scalar
support hole.

The executable test constructs an exact cochain over `F_101` which annihilates
all canonical parallel/rectangle relations and evaluates to one on the
hexagon.  Exponentiating it gives the exact phase

```text
zeta = exp(2*pi*i/101).
```

This phase still satisfies every sampled physical PBC relation, but changes
the normalized `1 -> 3` pullback spread from `3.682e-16` to `6.262e-02`.

The representative-independent infinitesimal rank test gives

| constraint family | rank |
|---|---:|
| canonical parallel and support-rectangle relations | 3437 |
| plus 1,258 elementary `1 -> 3` consistency rows | 4069 |
| plus the canonical hexagon row | 4069 |

The final unchanged rank says that the hexagon row is already in the span of
the local relations and elementary consistency equations.  Thus no
infinitesimal representative of the nontrivial holonomy survives modulo
configuration and closure potentials.

The finite-web conclusion is therefore

```text
PBC + closure covariance + full elementary kernel consistency
    => categorical read-local normal form.
```

## Essential scope qualification

This conclusion uses the full-edge-density rank-one kernel and includes
`1 -> 3` among the stage/restriction equations.  The separate exponent audit
finds that `(p_state,p_event)=(1,1)` passes the tested representatives of all
three elementary boundary moves, whereas half density `(1/2,1/2)` fails the
tested `1 -> 3` and `2 -> 2` equations.  Half density remains exact on the two
tested vertex-burying `3 -> 1` shells, where it is not uniquely selected.

Consequently, if the intended theory imposes only those half-density
`3 -> 1` restriction maps, the equation filling the hexagon is absent and the
holonomy remains unclassified.  The allowed stage maps and density convention
must be stated together.

## Direct comparison with the state-sum arm

`notes_fusion_growth_findings_e1_e3.md` currently states both that the
half-density component law is the binding all-stage convention and that
full-density single-event weights fail pointwise.  Its cited E1 consistency
evidence, however, consists of checks 8a/8b on two vertex-burying `3 -> 1`
shells.  The exponent audit reproduces those successes but finds a different
answer when representatives of `1 -> 3` and `2 -> 2` are also required to be
rank-one pullback maps: half density fails them, while full density passes all
four tested representatives.

This is an unresolved definition/convention fork, not a numerical
disagreement about checks 8a/8b.  Before merging the two arms, the referee
should decide whether:

1. only vertex-burying/coarse-graining shells are stage restrictions, in
   which case E1's half-density statement is exact with that narrower scope
   and the present hexagon remains open; or
2. every elementary boundary move is required to satisfy the same pullback
   recursion, in which case the tested rank-one kernel selects full edge
   density and its `1 -> 3` equation fills the hexagon.

The phrase "all-stage consistency" should not be used without making that
choice explicit.  The hexagon conclusion is conditional on branch 2.

## Files to referee

New findings and their executable evidence:

1. `working/fusion_t3_handoff.md` -- this compact handoff.
2. `working/fusion_t3_structure.md` -- theorem, proof, incidence measurements,
   canonical hexagon, and final consistency result.
3. `working/fusion_t3_incidence.py` -- construction and rank analysis of the
   supported incidence web.
4. `working/fusion_t3_hexagon_test.py` -- exact `F_101` phase witness, nonlinear
   pullback failure, and gauge-independent augmented-rank calculation.
5. `working/fusion_selection_note.md` -- interpretation of the density and
   stage-map fork.
6. `working/fusion_selection_exponents.py` -- executable density audit.

Tracked dependencies, included only for reproduction rather than new review:

- `working/fusion_t3_bc_web.py`
- `working/fusion_e1_fib_tv.py`

An additional uncommitted extension in `working/fusion_t3_bc.py` verifies that
the final scalar monoidal torsion is trivial for Fibonacci and recovers two
and four characters for `Vec_Z2` and `Vec_Klein`.  It is relevant to the
larger T3 structure claim, but is not required to reproduce the support-
hexagon result.

## Suggested referee commands

```text
python working/fusion_t3_incidence.py
python working/fusion_t3_hexagon_test.py
python working/fusion_selection_exponents.py
python working/fusion_t3_bc.py
```

The central claim should be rejected if the reviewer finds any of the
following: the canonical quotient is not the stated `S3` quotient; a claimed
PBC row is not a legal supported square; the `1 -> 3` equations do not arise
from the stated full-density kernel; the augmented-rank containment is
numerically unstable or field-dependent; or configuration/closure gauge
directions have not been treated consistently.
