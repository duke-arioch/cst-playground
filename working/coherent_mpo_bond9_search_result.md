# Coherent MPO bond-9 completion gate

> **Superseded capacity interpretation.** A later natural-label audit showed
> that the suppressive bond-nine certificate has serial rank 9 in only 12 of
> 24 gauge-equivalent labelings and rank 16 in the other 12. The matrices and
> searches remain valid, but canonical serial MPO rank is not an intrinsic
> archive-capacity observable. See `natural_label_mpo_covariance_result.md`.

## Question

After the standard CP-comb route failed, can the coherent quantum-measure
cylinder law be represented inside the fixed nine-state archive `M9`?

## Premortem and acceptance rule

This is a rank-constrained nonconvex construction. Therefore:

- a pass must supply an explicit positive matrix whose independently audited
  coherent marginals, local diamond kernels, symmetries and MPO ranks meet a
  `2e-8` tolerance;
- a failed search is not a no-go theorem;
- the canonical newborn-insertion (Lehmer) coordinate is fixed before fitting;
- the known bond-16 representatives must pass as controls.

The bond constraint is imposed exactly on the second canonical unfolding.
Transpose symmetry is imposed exactly by its symmetric--symmetric and
antisymmetric--antisymmetric parity blocks. The first search used split `6+3`;
a subsequent census checked all seven total-rank-nine splits.

## Control

At bond 16, the known representatives are reconstructed directly:

| Sector | Gate residual | Minimum eigenvalue | MPO ranks | Result |
|---|---:|---:|---:|---|
| constructive, `z=1` | `2.67e-15` | `-5.16e-16` | `[4,16]` | PASS |
| suppressive, `z=-1/2` | `7.99e-15` | `0.500` | `[4,16]` | PASS |

The tiny negative value in the first row is roundoff on its forced PSD kernel.
This control verifies the parameterization and independent audit.

## Bond-nine result

| Sector | Gate residual | Minimum eigenvalue | MPO ranks | Result |
|---|---:|---:|---:|---|
| constructive, `z=1` | `1.49e-4` | `-5.18e-5` | `[4,9]` | FAIL |
| suppressive, `z=-1/2` | `8.88e-16` | `0.467` | `[4,9]` | PASS |

The suppressive certificate also has

```text
C4 diagonal residual              3.33e-16
two-window agreement              3.33e-16
C3 diagonal residual              0
left local-kernel residual        8.88e-16
right local-kernel residual       2.22e-16
reflection residual               3.33e-16
largest discarded singular value 2.05e-16
C3 minimum eigenvalue             0.487
```

It was found independently from two starts after equality-only trust-region
polishing; one gave `1.75e-13` and the other the displayed machine-precision
certificate. The positivity constraint is inactive by a large margin, so this
is not a boundary artefact.

The constructive sector was tested from six starts during the census. All
settled near the same slightly nonpositive boundary, with gate residuals of
order `1e-4`. Additional high-precision polishing did not remove the defect.
All parity splits from `3+6` through `9+0` also failed a one-start PSD gate.

However, removing positivity and polishing the equalities gives exact affine
rank-nine solutions at both `6+3` (`8.88e-16`) and `7+2` (`2.00e-15`). They
have minimum eigenvalues `-0.0579` and `-0.0523`. Hence there is no affine rank
obstruction: the unresolved issue is specifically whether the rank-nine
variety intersects the PSD cone.

## Decision

```text
coherent suppressive sector fits M9                  PASS
coherent constructive sector fits M9                 NOT FOUND
full selected quantum kernel fits M9                 NOT CERTIFIED
all constructive bond-9 completions excluded         NO
known full coherent completion                       PASS at bond 16
```

Thus `M9` is not simply too small for coherent quantum-measure dynamics. It
can carry an exact, positive, nonclassical suppressive hierarchy. The capacity
problem is sign-sensitive: the present obstruction is localized to maximal
constructive interference.

This is a sharper outcome than a generic memory failure. It suggests that a
nine-state archive may itself select suppressive interference, but the claim
now depends entirely on a PSD-semialgebraic obstruction, not insufficient
affine rank.

## Next rigorous gate

Pure determinantal elimination is closed because affine rank-nine points
exist. The useful next question is semialgebraic: whether positivity is
impossible on every rank-nine parity stratum. An SOS/Positivstellensatz or
interval-global certificate would prove the no-go; an explicit positive point
would overturn it. Until then, the honest result is one certified sector and
one unresolved sector.

Reproduction:

```text
python working/coherent_mpo_bond9_search.py
```

Machine outputs:

- `working/coherent_mpo_bond9_search.json`
- `working/coherent_mpo_bond9_certificate.npz`
- `working/coherent_mpo_bond16_search.json`
- `working/coherent_mpo_bond16_certificate.npz`
