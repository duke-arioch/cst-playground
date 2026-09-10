# Joint interface-holonomy overlap classification

## Verdict

The all-heat-time Bochner problem is
**infeasible**.  In fact the obstruction already occurs at uniform heat,
before reflection or subdivision is imposed: all 81 joint-character
expectations lie in the positive real interval
`[0.491354,
1.000000]`.
No convex Bochner mixture can have expectation zero.

The decisive result is a rigidity theorem: **no normalized positive-definite
joint overlap can both depend nontrivially on holonomy and reduce to the old
`O6` public-interface kernel when holonomy is Haar-forgotten.**  The old kernel
already places total Fourier mass one on its six public characters.  Positivity
leaves exactly zero mass for a new holonomy-dependent character.

## Exact all-time reduction

The diagnostic complete-history diagonal is

```text
U_r(g,h) = A(g,h) + r B(g,h),       r=exp(-t).
```

For a Bochner overlap `z=sum_k w_k chi_k`, normalization for every face area is
equivalent to only

```text
sum_k w_k Ahat_k = 0,
sum_k w_k Bhat_k = 0,
w_k >= 0,  sum_k w_k = 1.
```

Thus no sampled-area fit is involved.  Reflection reduces the 81 dual
characters to `45` weight orbits.

The first equation alone is impossible: at `r=0`, every `Ahat_k` is strictly
positive (maximum imaginary part
`8.762e-17`).
This is a Fourier half-space certificate, so the negative result is not an LP
or reflection artifact.

| Fourier support allowed | Feasible? | affine dimension | representative support |
|---|---:|---:|---:|
| all | NO | -- | -- |
| g_only | NO | -- | -- |
| h_only | NO | -- | -- |
| joint_only | NO | -- | -- |

`g_only` tests the failed public-ledger repair; `h_only` tests whether a boring
holonomy-only answer suffices; `joint_only` forbids both coordinate axes.

## Subdivision

There are `0` reflection-covariant single characters
that satisfy both all-time normalization equations.  A single character would
compose locally because its phase is multiplicative.  A non-extremal Bochner
mixture instead requires its dual-character label to be retained across every
subdivision.  Treating independent faces as resampling that label would be a
different dynamics.  The gate therefore does not disguise a global latent
record as a local face law.

## Old-kernel rigidity

Haar averaging in `h` deletes every Fourier coefficient with `k_h != 0`.
Reproducing `z_O6(g)` fixes six `k_h=0` weights to `1/6` each:

```text
fixed mass = 6(1/6) = 1,
remaining positive mass for h-dependence = 0.
```

The forced extension is exactly `z(g,h)=z_O6(g)` and retains the hard-diagonal
normalization defect `0.695532`--
`0.811351`.  Consequently a
joint positive-definite overlap cannot simultaneously repair the new diagonal
and preserve the old quantum kernel.

## Meaning

This closes the scalar positive-definite coupling route on the hard-control
diagonal.  The honest remaining possibilities are:

1. keep the old `O6` sector and the curvature law factorized;
2. derive a different complete-history diagonal whose Fourier transform
   actually reaches zero, rather than product-extending the current scalar
   event weights;
3. relax the archive-Gram/positive-definite condition, which would be genuinely
   new physics and loses the existing Bochner interpretation;
4. move from one scalar overlap to a complementary CP instrument, where
   normalization is supplied by outcome completeness rather than cancellation
   in a single global functional.

Only the first is presently certified as a compatible construction, and it is
not backreaction.  The fourth is the next principled dynamical possibility, but it must preserve
the unread curvature-weighted diagonal and pass subdivision as an instrument.

## Premortem status

The direct-product `Z3 x Z3` diagonal remains flagged as a diagnostic modelling
extension.  Nothing in this gate is promoted into the programme.  The analytic
rigidity result itself does not depend on that extension; it follows from
positive-definite Fourier mass and exact recovery of the old normalized `O6`
kernel.

Reproduce with:

```text
python working/support_joint_interface_holonomy_overlap_classification_gate.py
```
