# Frame-POVM CP-instrument lift gate

## Verdict

**THE ALL-DEPTH EFFECT TOWER DOES NOT LIFT TO THE NAIVE STRICT
SAME-CARRIER INSTRUMENT TOWER.**

The certified statement is an exact finite obstruction at the maximal
`lambda=1` boundary. A full-rank-null scan gives strong evidence that the same
obstruction persists for every `lambda>0`, but that extension is not yet a
dual-certified theorem.

## What was tested

For each frame effect, an instrument branch is a CP map `I_i` satisfying

```text
I_i(I)=F_i.
```

For every possible deletion coisometry `D_d:M_4->M_3`, strict instrument
naturality would require

```text
D_d I_i^(4) = I_k^(3) D_d                 retained cap i -> k,
D_d (I_0^(4)+I_d^(4)) = I_0^(3) D_d       deleted cap d -> null.
```

These are superoperator equations, not merely equality of POVM effects.

## Results

The effects themselves descend for all four deletions below `1.45e-15`.
However, the square-root/Lüders instruments fail, with minimum full
superoperator residual `0.06644` over the tested strengths.

That failure is not by itself decisive because a POVM does not select its
instrument. The cap effects are rank one for every `lambda>0`, so every CP cap
branch necessarily has Holevo form

```text
I_i(A)=tr(sigma_i A) F_i.
```

This classifies all possible same-carrier cap operations. Solving their exact
linearity equations shows:

- one distinguished deletion has a positive measure/prepare lift;
- all retained cap branches admit one common solution for all four deletions,
  with residual `2.45e-15` and positive poststates;
- therefore neither CP existence nor the retained branches are the problem.

At `lambda=1`, the null effect is also rank one. The complete instrument is
then entirely of Holevo form. The all-deletion linear system has 116 variables,
rank 116, and no solution even when the poststates are allowed to be arbitrary
real matrices: maximum least-squares residual `0.0596252`, compared with
`5.78e-15` for one distinguished deletion. Thus Hermiticity and positivity are
not responsible for the failure. The obstruction is exactly the simultaneous
deleted-cap/null merge.

## Full-rank-null scan

For `lambda<1`, `F_0` is full rank and the exact rank-one null argument no
longer applies. A second gate represented the null operations by unrestricted
real Choi matrices, imposed every affine effect and deletion square, and
optimized the remaining three-dimensional affine family against the PSD cone.

| `lambda` | optimized best null-Choi minimum eigenvalue |
|---:|---:|
| 0.001 | `-8.555e-5` |
| 0.01 | `-8.555e-4` |
| 0.1 | `-8.555e-3` |
| 0.5 | `-4.278e-2` |
| 0.9 | `-9.607e-2` |
| 1.0 | `-1.212e-1` |

No positive point was found. These are optimized primal margins, not a dual
PSD obstruction certificate, so the `lambda<1` conclusion remains evidence.

## Interpretation

The effect tower is still valid and important. What fails is the stronger
assumption that a measurement and deletion should be strict natural
endomorphisms of the already-compressed cap Hilbert space.

The architecture already contains the natural escape: retain outcome and
deletion provenance in the immutable quantum/archive history. Then different
deletion presentations need only be related by an interchanger or higher
comparison map. In categorical language, the dynamical lift should be
pseudonatural on an enlarged carrier, not strictly natural after throwing the
provenance away.

This is not a cosmetic relaxation. The one-deletion control proves that
choosing a preferred foliation would also solve the equations, but at the cost
of label/refoliation covariance. The archive supplies the missing information
without selecting such a foliation.

## Machine certificates

```text
python working/support_frame_povm_cp_instrument_lift_gate.py
python working/support_frame_povm_null_channel_cp_feasibility_gate.py
```

The exact boundary gate passes `7/7`. The full-rank scan is deliberately
reported as a scoped feasibility study rather than promoted to a theorem.
