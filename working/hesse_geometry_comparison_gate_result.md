# Hesse geometry-comparison gate

## Verdict

We now have the first algebraically complete candidate for an off-diagonal boundary quotient between decorated causal fillings.

The construction passes:

- complete positivity and normalization;
- exact incidence-sector preservation;
- disjoint-spectator factorization;
- common cycle-translation covariance;
- all six theta-path basis changes; and
- a branch-gauge-invariant, nonzero cross-history phase.

It is not yet a fundamental CST law. The current growth axioms do not force the required correlation between filling geometry and the hidden cycle coordinate. The result is therefore:

\[
\boxed{\text{an allowed and unusually rigid boundary law, not yet a derived one}.}
\]

## Why two histories were insufficient

For two erased histories the most general symmetric comparison effect has the form

\[
E_+=\frac12
\begin{pmatrix}
1&\kappa e^{-i\theta}\\
\kappa e^{i\theta}&1
\end{pmatrix},
\qquad 0\leq\kappa\leq1.
\]

It is positive, its complement is positive, and it tensor-factorizes over a disjoint spectator. But

\[
|1\rangle\mapsto e^{i\theta}|1\rangle
\]

removes its only phase. The explicit two-history control flattens the phase with zero residual. Thus the chain-versus-V eraser can never contain a gauge-invariant quantum-geometric phase by itself.

Three histories are the minimum. Their invariant is the Bargmann product

\[
\mathcal B_{012}=E_{01}E_{12}E_{20},
\]

which survives independent rephasing of all three branches.

## The new construction

The earlier theta-network calculation produced nine Weyl translates of the qutrit Hesse fiducial. Write those normalized states as \(|\psi_g\rangle\), with (g\in\mathbb Z_3^2). Instead of treating them as SIC measurement outcomes, read their synthesis map backward:

\[
R:\mathbb C^9_{\rm history}\longrightarrow\mathbb C^3_{\rm boundary},
\qquad
R|g\rangle=\frac1{\sqrt3}|\psi_g\rangle.
\]

The Hesse tight-frame identity gives

\[
RR^\dagger=I_3,
\qquad
E=R^\dagger R,
\qquad
E^2=E.
\]

So (R) is an exact coisometric quotient and (E) is a rank-three comparison projector on the nine-dimensional history space. The complementary effect (I-E) completes a projective two-outcome CP instrument.

Numerically:

```text
comparison dimensions                 9 -> 3
coisometry residual                   6.09e-17
projector residual                    8.47e-17
effect spectrum                       0 (x6), 1 (x3)
maximum off-diagonal magnitude        1/6
Kraus completeness residual           2.22e-16
```

This is not a tuned visibility parameter. The magnitude (1/6) follows from the Hesse equiangular overlap (1/2) and the tight-frame normalization (1/3).

## A genuine phase

For the non-collinear cycle labels

\[
g_0=(0,0),\qquad g_1=(1,0),\qquad g_2=(0,1),
\]

the comparison projector has

\[
\arg(E_{01}E_{12}E_{20})=\frac{\pi}{3}.
\]

Random independent rephasing of all nine history flags changes this product by exactly zero at machine precision. Complex conjugation reverses it to (-\pi/3). Thus the phase is relational curvature, not the removable phase of a quantum eraser.

This also identifies why decoration matters. Bare geometry supplies orthogonal filling flags, but no phase reference. The conserved rank-two cycle memory supplies a projective Weyl frame against which a cross-geometry phase can be defined.

## CST anchor

The theta Hasse patch has a two-dimensional cycle kernel over (mathbb Z_3). Every one of its nine cycle flows obeys

\[
B\phi_g=0,
\]

with exact residual zero. Hence the comparator acts entirely inside one public incidence-charge sector.

Three explicit six-event fillings were used:

1. a (K_{2,2}) patch with a third independent parent of the final top;
2. the same patch with one arm delayed before the top; and
3. the same patch with both arms joined before the top.

Their relation counts are respectively (9,12,13), so they are nonisomorphic, while all have the same one-point future boundary. Assigning the three displayed cycle labels to these three fillings activates the (pi/3) Bargmann phase.

That last assignment is the unresolved premise. Incidence conservation permits it, but sequential growth has not yet been shown to force it.

## Locality and covariance

| gate | result |
|---|---:|
| disjoint-spectator coisometry residual | `1.11e-16` |
| spectator operator-Schmidt rank | `1` |
| common cycle-translation residual | `2.83e-16` |
| translated-effect residual | `3.33e-16` |
| six theta-path covariance residual | `3.72e-16` |
| path-effect residual | `1.39e-16` |
| public-sector commutator | `0` |
| orientation-conjugation residual | `0` |

A disjoint spectator therefore contributes only an identity factor. A spectator that translates the shared cycle register is not literally invisible, but its action is transported by the qutrit Weyl representation and changes the history description only by branch gauge. All six changes of theta-cycle basis similarly commute with the quotient projectively.

This is stronger than the freely chosen erasers of the previous gate: their phase circle was unselected, whereas the Hesse quotient has a nontrivial closed-loop invariant and exact causal-basis covariance.

## What has—and has not—been achieved

The missing boundary functor (Q) now has a concrete local candidate:

\[
Q_{\rm Hesse}:\text{nine incidence-equivalent decorated fillings}
\longrightarrow M_3.
\]

This is a new connection inside the project: the Hesse SIC was originally introduced as a positive geometry read. Its synthesis map can instead be interpreted as a filling-comparison quotient. The same qutrit simultaneously supplies:

- a basis-covariant memory for rank-two causal cycles;
- a normalized positive instrument; and
- non-removable phases between erased decorated histories.

What remains unproved is equally clear:

1. growth must itself associate filling differences with the (mathbb Z_3^2) cycle labels;
2. the quotient must be natural under extensions that change the cycle rank, not merely spectators, translations, and basis changes of a fixed patch;
3. reflection exchanges the two orientation sectors, so an unoriented theory must double them or dynamically choose one; and
4. the special Hesse frame must be selected rather than merely admitted by the boundary conditions.

Until these pass, this is quantum decorated geometry at one boundary, not yet a complete quantum sequential-growth law.

## Premortem ledger

| check | status | note |
|---|---|---|
| analytical test first | CLEAN | The (2\times2) gauge identity and (9\times3) tight-frame identity decide the gate exactly. |
| observable well-defined | CLEAN | The claimed phase is the branch-gauge-invariant Bargmann product. |
| smuggled assumption | **FLAG** | The filling-to-cycle-label assignment is permitted but not derived from growth. |
| algorithm artifact | CLEAN | Finite exact linear algebra; no simulation ordering or sampling. |
| effect size | CLEAN | Off-diagonal magnitude (1/6), phase (pi/3). |
| simplest alternative | CLEAN | The removable two-history phase is explicitly separated from the triangular invariant. |
| falsifiability | CLEAN | Failure of multi-horizon naturality or connected-spectator Bell covariance rejects the quotient as fundamental. |

## Next decisive gate

Promote (Q_{\rm Hesse}) from one boundary to a natural transformation on actual growth cylinders. The first test should include:

1. an extension that leaves the theta cycle rank fixed;
2. an extension that creates or destroys one independent cycle;
3. every common connected Bell spectator for the compared births; and
4. the two conjugate orientation sectors.

If the naturality squares force the displayed filling/holonomy correlation, the project has its first derived cross-geometry quantum dynamics. If they leave the correlation arbitrary, the Hesse quotient remains valuable—but it is a boundary condition, not the fundamental law.

## Reproduction

```powershell
python working/hesse_geometry_comparison_gate.py
```

The full certificate is `working/hesse_geometry_comparison_gate.json`.
