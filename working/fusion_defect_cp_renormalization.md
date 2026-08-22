# Fixed-channel renormalization of pentagon holonomy

## Protocol

The geometry-controlled defect coupling has nonzero Fibonacci pentagon
holonomy.  Rather than fitting a separate repair to every history, this test
asks for one local completely positive channel in

```text
K_before = P_path^dagger (id x R)(K_after) P_path.
```

The test is deliberately identifying:

- 25 of the 27 labeled pentagons are training cells;
- the two fully nontrivial four-tau sectors are held out;
- every Hermitian geometry matrix times all four Pauli matrices is tested;
- the same channel is used on every cell;
- complete positivity and trace preservation are verified from Kraus/Choi
  data; and
- zero maps and information-erasing limits are reported explicitly.

## Defect-only channels fail

For a completely general trace-preserving qubit channel,

```text
R(I) = I + r_x X + r_y Y + r_z Z,
```

with positivity requiring the output Bloch vector to lie in the unit ball.
Path covariance for the identity input already gives an inconsistent linear
system on the training cells:

```text
system shape                 680 x 4
coefficient/augmented rank   3 / 4
best Bloch vector            approximately 0
relative identity residual   1.0 training / 1.0 held-out
```

Therefore no defect-only trace-preserving channel—whether or not it is phase
covariant—can close the pentagons on a spanning operator basis.

The phase-covariant CPTP family

```text
I -> I + kappa Z
X -> eta X,  Y -> eta Y,  Z -> eta Z
```

confirms the obstruction.  Even `eta=0`, a complete replacement of the
defect state, leaves relative residuals `0.466034 / 0.701503` on
training/held-out cells.  Increasing retained Bloch information monotonically
worsens the result, reaching `0.790602 / 0.916427` at the identity channel.

This is a useful negative result: coarse-graining the defect alone cannot
repair a holonomy that also acts on the fusion geometry.

## The joint holonomy is fully peripheral

For each cell let

```text
H = P_upper P_lower^{-1}.
```

Every eigenvalue of every tested `H` lies on the unit circle, and the
unitarity residual is below `5e-16`.  Hence a joint geometry--defect
conditional expectation can exist.

Grouping cells by joint Hilbert-space dimension gives common fixed-Hermitian
space dimensions

```text
joint dimension 2:  fixed dimension 2 across 21 cells
joint dimension 4:  fixed dimension 2 across 5 cells
joint dimension 6:  fixed dimension 6 for the single available cell
```

The dimension-two algebra common to the independently constrained groups is

```text
span{I, I_geometry tensor Z_defect}.
```

This identifies the only universally demonstrated nontrivial information
that exact renormalization can retain in the present data: the two classical
defect-Z populations.

## Universal CPTP sector channel

Let the geometry fusion space have dimension `g`, and define

```text
P_z = I_g tensor |z><z|,

R_g(X) = sum_{z=0,1} Tr(P_z X) P_z / g.
```

Equivalently, Kraus operators are

```text
K_{z,i,j} = |i,z><j,z| / sqrt(g).
```

Thus `R_g` is completely positive, trace preserving, idempotent, and has
range dimension two for `g=1,2,3`.  It is a fixed formula, not a pathwise fit.

On the full spanning basis:

```text
training pentagon residual   3.331e-16
held-out pentagon residual   5.606e-17
```

The formula succeeds on the untrained six-dimensional four-tau sector as
well as the held-out four-dimensional sector.  Channels on independent local
factors commute.

The less destructive operation that merely dephases the defect in the Z
basis while retaining geometry fails with residual `0.8406817`.  Exactness
therefore requires depolarizing the local geometry inside each charge sector,
not merely deleting defect coherence.

## Physical reading

This is a real fixed-channel solution, but not yet quantum matter dynamics.
The renormalized theory remembers one classical charge bit and forgets:

- coherence between the two charge sectors;
- all local fusion-geometry information within each sector; and
- the geometry--defect entanglement that supplied the original operational
  backreaction signal.

In the event-log picture this looks like an honest coarse-graining map from a
path-sensitive quantum record to a path-independent classical register.  It
could be the beginning of a quantum-to-classical regime map, but it cannot by
itself support propagating quantum defects.

That construction target is now met algebraically in
`fusion_defect_tube_retention.py`.  The seven-dimensional Fibonacci tube
regular representation retains `C^3 + M_2` under a universal CPTP
expectation, passes the same training/held-out protocol, and composes on
independent patches.  Its `M_2` summand is genuinely noncommutative.  The
remaining task is geometric: derive the full tube multiplication and its
left/right actions through the state-sum engine rather than supplying the
known Wedderburn block form.

## Reproduction

```powershell
python working/fusion_defect_cp_renormalization.py
```
