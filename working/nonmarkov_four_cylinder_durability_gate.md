# Four-cylinder durability gate

The full gate does **not yet pass**.  Linear projective durability with exact
public endpoint probabilities exists, but the tested exact lift loses global
positivity before the inherited three-cylinder kernel becomes NPT.  Conversely,
the spectrum-optimal conditional lift preserves the PSD/NPT interval but fails
the enlarged refoliation and public-endpoint constraints.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Cylinder lifting and whitened spectral preservation were derived before materializing kernels. |
| Observable well-defined | CLEAN | Public probability means the complete relative-causet endpoint event, not merely a path diagonal. |
| Smuggled assumptions | CLEAN | Conditional lifting and public-null lifting are reported as alternative constructions, not derived dynamics. |
| Physical vs algorithmic | CLEAN | DGC is imposed generator-by-generator; no arbitrary global group closure is used. |
| Effect size | CLEAN | Exact residuals and threshold ratios are reported. |
| Simplest alternative | CLEAN | A poorly conditioned lift is separated from a genuine positivity obstruction. |
| Falsifiability | CLEAN | A valid lift must satisfy cylinder, DGC, endpoint neutrality, PSD, and inherited NPT simultaneously. |

The premortem audit also strengthened the preceding result: the three-cylinder
construction preserves complete unlabeled endpoint-event probabilities at the
two earlier cuts to below (8	imes10^{-16}), not only individual path
diagonals.

## Four-birth census

- (D_3) histories: 4,018
- (D_4) histories: 132,283
- children per (D_3) history: 14–88
- relative endpoint orbits: 21,595, with orbit sizes 1–24
- adjacent-refoliation generators: 3

Closing the generators as one global permutation group is the wrong
computation: dependency sectors realize different swap relations and create a
large product group.  Generator-local history and pair orbits impose exactly
the required invariance and remain bounded.

## Exact public-null lift

A public-null sector built only from history pairs belonging to different
(D_4) endpoint orbits gives:

- candidate invariant orbitals: 96,234
- sparse cylinder-operator entries: 1,852,620
- CGLS iterations: 3,761
- cylinder recovery residual: (2.91	imes10^{-13})
- public endpoint probability residual: exactly zero
- DGC generator residual: exactly zero
- nonzero lifted perturbation entries: 1,262,166

Thus an exact linear four-cylinder extension exists.  Its positivity is the
problem.  For percolation-0.7:

- inherited (D_3) NPT onset: (1.8371	imes10^{-3})
- certified balanced (D_4) PSD threshold: (1.3410	imes10^{-4})
- certified threshold ratio: 13.699
- sign-specific Lanczos estimate of the ratio: 12.033

The diagnostic agrees with the certificate qualitatively: this particular
exact lift genuinely loses PSD well before NPT, rather than merely suffering a
loose row bound.

## Spectrum-optimal conditional lift

The analytical lift

\[
L_{a|h}=p(a|h),\qquad H_4=L H_3 L^\mathsf{T}
\]

has (CL=I).  With
(V_{a|h}=\sqrt{p(a|h)}), its whitened operator is
(W_4=V W_3V^\mathsf{T}), so its nonzero spectrum exactly equals the (D_3)
spectrum.  It therefore inherits the favorable threshold ratio 0.1425.

However, direct testing of 4,747,487 lifted ordered entries gives:

- DGC residual: (9.87	imes10^{-4})
- public endpoint probability residual: (5.90	imes10^{-3})

It is spectrally optimal but not a valid covariant public-neutral growth law.

## Conclusion

Quantum append-history memory is linearly extendable to four cylinders, but
positive covariant durability has not yet been established.  The remaining
question is now a sharply defined optimization problem:

> Among DGC-invariant, public-endpoint-null lifts with cylinder image (H_3),
> minimize the adverse whitened eigenvalue and test whether its PSD threshold
> exceeds the inherited NPT onset.

This is an SDP/operator-extension problem, not another undirected orbital scan.
A lower bound excluding the required threshold would be a four-cylinder
no-go; a feasible optimizer would complete the durable toy quantum-growth law.
