# Mayer--Vietoris / TQFT entropy junction gate result

## Result: qualified pass

The exact positive result is

```text
S_seam = s ln(3) = s gamma[D(Z3)].
```

This identifies each `F3` seam trit with one pointed-`Z3` topological entropy
unit.  It does not identify the unprocessed seam entropy with physical TEE.

## Machine results

- Upstream all-rank seam and quantum-double skeleton gates pass.
- `C4`: seam `1`, direct flat-state Schmidt rank `3`, entropy `ln(3)`, and
  `gamma[D(Z3)]=ln(3)`.
- `K(2,4)`: seam `0`, but direct flat-state Schmidt rank `3` and entropy
  `ln(3)`.  This is the preregistered falsifier of the naive equality.
- Across all `12,769` ordered four-vertex covers:
  - equality: `10,495`;
  - mismatch: `2,274`;
  - raw-minus-seam exponent: always nonnegative and in `{0,1,2,3}`.
- Alternative categorical constants do not equal one seam trit:
  - `D(Z3^2)`: residual `ln(3)`;
  - doubled Fibonacci: residual `0.1873184926`.
- The pointed prime-family identity `gamma[D(Zp)]=ln(p)` passes exactly for
  `p=2,3,5,7`.

## Interpretation

The seam is an algebraic shadow of a pointed topological edge-mode correction.
The missing physical step is a two-dimensional thickening plus a genuine
ground-state entropy subtraction.  Until that is built, “topological
entanglement entropy” remains too strong; “group-matched topological seam
unit” is certified.

Reproduction:

```text
python working/support_mayer_vietoris_tqft_entropy_junction_gate.py
```

