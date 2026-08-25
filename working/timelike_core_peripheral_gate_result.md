# Timelike causal cores recover the meridian line, but not the framing

## Verdict

The timelike-core proposal **partially passes**.

Once the crown annulus is interpreted as the lateral boundary of a distinguished timelike core, its ordered past and future circles define a canonical relative temporal class

\[
\tau\in H^1(A,\partial A;\mathbb F_3)
\]

through the connecting homomorphism of the boundary function that is zero in the past and one in the future. This construction uses neither birth rank nor a chosen linear extension.

After every orientation-preserving frame gluing, the closed boundary is a torus and the descended class uniquely distinguishes

\[
\ker\tau=\langle\mu\rangle,
\]

the meridian line. The unit-winding longitudes form the affine torsor

\[
\lambda+n\mu,\qquad n\in\mathbb Z_3.
\]

Thus causal order reduces the former `GL(2,F3)` peripheral ambiguity to meridian orientation and a three-way framing shear. It does **not** select a unique longitude, mutual linking, or the nontrivial Wilson winding.

## Exact construction

The order complex of the causal crown annulus has Betti numbers

```text
(b0,b1,b2) = (1,1,0).
```

To make every frame identification simplicially admissible, the calculation uses two barycentric subdivisions, giving 240 vertices, 672 edges, and 432 triangles. No quotient gluing collapses a simplex.

The past/future boundary constants define a connecting cocycle. Exact finite-field checks give

```text
dim H1(A, boundary; F3)     1
boundary-edge residual      0
cocycle residual            0
class nontrivial             yes
```

Changing the arbitrary interior extension adds a relative coboundary, so the class is extension-independent. This is the crucial protection against accidentally reintroducing a rank function.

## Frame-groupoid closure census

All six crown frame gluings were exhausted.

| gluing type | count | quotient homology over `F3` | temporal class |
|---|---:|---|---|
| orientation preserving | 3 | `(1,2,1)` | unique unit-jump class |
| orientation reversing | 3 | `(1,1,0)` | unique unit-jump class |

The oriented closures are tori. In each case:

- the temporal class descends uniquely;
- its kernel contains exactly the zero cycle and the two orientations of one nonzero meridian;
- its unit level set contains three longitude representatives.

The reflected closures are Klein bottles, not peripheral tori. Time still descends, but the spatial meridian is killed over the odd-characteristic field: their first homology has only the temporal generator. Therefore orientation preservation is precisely what retains the two-cycle torus needed for charge/flux peripheral data.

## Gauge-representative correction

An initial implementation falsely rejected the two rotated oriented closures because it tested one fixed cochain representative. The correct descent equation is

\[
P(\alpha+\delta g)=\delta f,
\]

with fixed past/future values for `f`. Solving simultaneously for the quotient gauge `g` and annulus potential `f` makes the test representative-independent. With this correction all three oriented closures pass, as their mapping-torus topology requires.

This was a computational gauge artifact, not a physical obstruction.

## What the causal structure now derives

The earlier unmarked `T2 x I` cylinder had no intrinsic way to distinguish meridian from longitude. A distinguished timelike core supplies exactly the missing one-form: temporal winding. Consequently:

1. zero temporal winding defines the meridian line;
2. unit temporal winding defines a longitude torsor;
3. orientation reversal is separated from oriented torus closure;
4. arbitrary peripheral basis changes collapse to orientation plus `Z3` shear.

This is a genuine improvement over imposing a Hopf peripheral swap by hand.

## What remains underived

Two independently marked timelike tubes still admit all three mutual-linking residues

\[
0,+1,-1\pmod 3.
\]

Their individual relative temporal classes contain no cross-core braid relation. Likewise, the one-core data leave the self-framing shear

\[
\lambda\mapsto\lambda+n\mu
\]

unfixed. Hence neither faithful Wilson winding nor the physical Dehn twist has yet been derived.

The decisive control remains the unlinked pair: it has exactly the same individual peripheral markings as a linked pair.

## Next gate

The only noncircular geometric test left is a genuine **two-core pure-braid causal complement**. It must be generated with both timelike cores present and then tested to see whether relative temporal monodromy fixes the off-diagonal linking residue to `+/-1` rather than `0`.

If that fails, the honest stopping point is a discrete bridge principle selecting faithful Wilson winding, or else retaining trivial and nontrivial ribbon completions as distinct theories.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Relative and absolute cohomology are exact finite-field calculations. |
| Observable well-defined | CLEAN | Time is a connecting class of ordered boundaries, not a rank or linear extension. |
| Smuggled assumption | CLEAN | Timelike boundary components are distinguished explicitly; mutual braiding is not inserted. |
| Algorithm artifact | CLEAN | All six gluings are exhausted, modulo cochain gauge. |
| Simplest alternative | SURVIVES | Two unlinked cores retain identical one-core peripheral data. |
| Falsifiability | CLEAN | Failed descent or absence of a one-dimensional kernel would have rejected the proposal. |

## Reproduction

```powershell
python working/timelike_core_peripheral_gate.py
```

The full machine-readable certificate is `working/timelike_core_peripheral_gate.json`.
