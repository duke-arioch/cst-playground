# Reduced-H0 cut-flux Bell gate

## Verdict

The public reduced-\(H_0\) cut flux is exactly the additional locality register
needed on the minimal two-vertex overlap.

This is a qualified positive result:

- retaining the flux as an orthogonal read sector gives a CP-normalized,
  \(S_3\)-covariant, register-aware Bell-local instrument;
- coherently deleting the flux fails Bell locality;
- the flux restricts which Hesse charts are compatible, but does not select a
  unique Hesse effect; and
- sufficiently informative publication removes the flux dependence entirely.

## Geometry

The old core is the `K3,3` Hasse graph with three minimal events and three
incomparable tops. A fourth incomparable top is appended above two of the
minima:

```text
      new top
       /   \
     a0     a1       a2
```

The new V-shaped support is a tree, but its intersection with the old core is
the disconnected set \(\{a_0,a_1\}\). Exact incidence algebra gives

\[
\dim H_1(\text{core})=4,
\qquad
\dim H_1(\text{attachment})=0,
\qquad
\dim H_1(\text{union})=5.
\]

The missing direction is the Mayer--Vietoris connecting image of

\[
\widetilde H_0(\{a_0,a_1\};\mathbb F_3)\cong\mathbb F_3.
\]

Writing this cut flux as \(g\), the old three top records obey the affine
closure condition

\[
k_0+k_1+k_2=(-g,g).
\]

There are three disjoint flux sectors, each containing 81 histories. Their 243
edge chains are exactly the complete final cycle space. Boundary closure,
flux recovery, and the unique relative-tree lift all have residual zero.

## Why the zero-flux Hesse read cannot simply be reused

At \(g=0\), the inherited alternating quotient

\[
d=k_0-k_1
\]

produces the already certified top-symmetric Hesse effect. For nonzero flux,
cyclically permuting the old tops translates \(d\) by the interface-flux
direction. The inherited effect is no longer invariant.

Its maximum entrywise covariance defect is

\[
0.0320750.
\]

The effect-entry scale is \(1/27=0.0370370\), so this is a relative defect

\[
0.866025=\frac{\sqrt3}{2}.
\]

The failure is therefore large relative to the observable, despite the small
absolute matrix entries.

## Complete chart census

All 48 elements of \(GL(2,\mathbb F_3)\) were exhausted.

```text
charts tested                         48
charts restoring both nonzero sectors 12
distinct restored Hesse effects        6
worst restored S3 residual              2.48e-17
```

The passing charts are exactly those that carry the cut-flux direction into
the translation stabilizer of the displayed Hesse effect. Thus the causal
interface supplies genuine selection pressure on the decoration chart.

It does not finish the selection: the 12 charts still represent six distinct
effects, every one separated from the inherited zero-flux effect by relative
distance \(\sqrt3/2\). Choosing among those six remains part of the additional
Hesse boundary structure.

## The register-aware repair

Keep \(g\) as an orthogonal public sector and define

\[
E_{\rm read}
=E_0\oplus E_1\oplus E_2,
\]

where \(E_0\) is the inherited zero-flux effect and \(E_1,E_2\) use one fixed
interface-adapted chart. Its complement is \(I-E_{\rm read}\).

The resulting binary continuation instrument has

```text
CP-normalization residual       4.88e-15
global S3-covariance residual   2.48e-17
```

Within every fixed flux read class, an additional boundary-neutral connected
cycle is transported as an exact identity factor. The largest corresponding
Bell cross-ratio residual over all publication choices is

\[
2.08\times10^{-17}.
\]

No attachment datum beyond \(g\) exists on this minimal V-shaped tree: its
relative chain lift is unique. Hence reduced \(H_0\) is sufficient here, not
merely helpful.

## Why coherent flux erasure is wrong

If the flux output is coherently deleted, the selected effect contains the
projector

\[
|+\rangle_g\langle+|
\]

rather than the identity on the flux register. This alternative remains CP
and normalized, so normalization alone does not reject it. But its entire
off-diagonal flux block is nonlocal relative to the claimed read.

Two states with the same core component and different flux states then give
selected/complement ratios

\[
1
\qquad\text{and}\qquad
0.
\]

Thus “forgetting the value of a retained register” and “coherently erasing the
register” are physically different operations. Bell locality permits the
former and rejects the latter when the register is claimed to be unread.

## Interaction with publication

| Publication | Largest flux-blind effect mismatch | Ratio shift |
|---|---:|---:|
| none / final aggregate | 0.032075 | 1.05806 |
| one event record | 0.032075 | 0.0611321 |
| alternating quotient `d` | numerical zero | numerical zero |
| any two event records | numerical zero | numerical zero |
| complete log | numerical zero | numerical zero |

The quotient publication is particularly informative. It removes the
cut-chart mismatch while retaining a nonzero state response of \(1/3\). Thus
flux independence does not require complete classicalization; it requires
publishing the variable in which the competing adapted reads agree.

Any two event records or the full log go further and make the selected effect
the scalar \(I/27\), eliminating all Hesse state dependence.

## Structural rule now supported

```text
disconnected overlap
    -> derive reduced-H0 cut flux from incidence
    -> retain it as an orthogonal read sector
    -> choose/transport a comparison compatible with that sector
    -> tensor all boundary-neutral memory with identity
```

This joins the memory and Bell-locality arms of the project. The same
Mayer--Vietoris datum that was needed to complete homological gluing is also
the datum needed to state the correct dynamical read class.

## Scope

The gate proves necessity and sufficiency of the one-dimensional cut flux on
this minimal overlap. It does not derive the Hesse frame or choose among the
six compatible effects. It also does not prove that independently retained
cut registers compose consistently on multiple overlaps.

## Next gate

Introduce two simultaneous two-vertex interfaces. Their pairwise cut records
must satisfy the triple-overlap Čech relation already found in the append-only
memory gate. Test whether flux-conditioned instruments:

1. agree in both append orders and parenthesizations;
2. descend through the Čech relation rather than reading redundant pairwise
   registers; and
3. remain Bell-local to any boundary-neutral residual memory.

This is the next possible obstruction: pairwise locality may fail to compose
into associative multi-interface locality.

## Reproduction

```powershell
python working/append_only_cut_flux_bell_gate.py
```

Machine-readable output is in `working/append_only_cut_flux_bell_gate.json`.
