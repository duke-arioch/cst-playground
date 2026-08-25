# Durable crown frame and winding gate

## Question

Can the already-derived durable incidence archive supply the pointwise frame needed by the six-cycle causal annulus, and do three append-only seam advances then realize the Wilson-character phase of one closed winding?

## Exact setup

The previous induction theorem supplies a minimal three-top carrier of dimension 27, and its certified product representative is

\[
M_{27}\cong \mathbb C^3\otimes\mathbb C^3\otimes\mathbb C^3.
\]

I represented that product basis by triples \((a,b,c)\in\mathbb Z_3^3\). The theorem shows that the product representative attains the minimum; it does not uniquely select this tensor presentation as a physical point frame. A crown frame is a proper three-colouring: the three entries must be distinct. The script exhausts all 27 triples, all factor rotations/reflections and global colour transformations, and all 81 pairs of \(\mathbb Z_3^2\) charge and holonomy.

## Gate 1: archive capacity is not frame selection

The rank census is

| sector | rank |
|---|---:|
| full product archive | 27 |
| proper bijective frames | 6 |
| zero-sum triples | 9 |
| diagonal zero-sum triples | 3 |

Both the six-dimensional frame projector and the nine-dimensional zero-sum projector commute with crown rotation, reflection, global colour translation, and inversion (all residuals zero at machine precision). Thus covariance does not distinguish them.

More sharply,

\[
\{a+b+c=0\}=\{\text{six proper frames}\}\sqcup
\{(0,0,0),(1,1,1),(2,2,2)\}.
\]

So even if a total-zero conservation law were added, it would not select a frame. The inherited uniform product state has

\[
P(\text{frame})=\frac{2}{9},\qquad
P(\text{frame}\mid a+b+c=0)=\frac{2}{3}.
\]

This gate therefore **fails as a derivation**: a certified \(M_{27}\) representative has enough room for the six records, but the current postulates neither privilege the tensor presentation as a physical frame nor choose its six proper-colouring states.

## Gate 2: the conditional crown geometry closes

Conditional on a proper cyclic frame, use reduced positions \(i\in\mathbb Z_3\) and an integer lift. One forward seam advance sends

\[
(t,i)\longmapsto(t+1,i+1).
\]

After three advances every reduced endpoint returns to itself, while its lift changes by \(+3\). Hence the closed ribbon has winding \(+1\). Reversal changes the lift by \(-3\) and gives winding \(-1\). This is a mapping-cylinder closure: initial and final causet events are not identified, so no causal cycle is introduced.

The six proper frames split into two orientation orbits of three. Their Fourier doublet realizes

\[
R=\operatorname{diag}(\omega,\bar\omega),\qquad
S=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\]

with \(R^3=S^2=1\) and \(SRS=R^{-1}\), all to residual below \(1.4\times10^{-15}\).

## Gate 3: the old linear clock is the wrong winding lift

For charge \(c\) and holonomy \(h\), let

\[
\chi_c(h)=\omega^{c\cdot h}.
\]

If one assigns \(\chi_c(h)\) to each elementary advance, the three-step closed phase is \(\chi_c(h)^3=1\), not the required once-wound phase \(\chi_c(h)\). This fails in exactly the 48 nontrivial-character sectors out of 81. The earlier scalar \(C_3\) character was therefore a boundary clock, not yet a Wilson winding operator.

## Gate 4: a holonomy-twisted qutrit carry works exactly

Introduce one qutrit counter and define

\[
W_m|0\rangle=|1\rangle,\quad
W_m|1\rangle=|2\rangle,\quad
W_m|2\rangle=\omega^m|0\rangle,
\qquad m=c\cdot h\pmod 3.
\]

Then, in every one of the 81 sectors,

\[
W_m^3=\chi_c(h)I.
\]

The counter returns to its initial value after the closed winding and leaves exactly the Wilson phase behind. The exhaustive checks give:

- \(W_m^3-\chi I\): residual exactly 0;
- unitarity: maximum residual \(1.1\times10^{-16}\);
- reversed winding: residual exactly 0 and phase \(\bar\chi\);
- moving the phase-bearing wrap link: diagonal-gauge residual \(1.1\times10^{-16}\);
- reflection versus reversed conjugate: diagonal-gauge residual \(6.5\times10^{-16}\).

This is the minimal central/projective lift of the finite boundary rotation: locally it is a three-state carry, globally its third step records the nontrivial winding. It uses the qutrit and Wilson character already present in the architecture rather than introducing a new decoration group.

## Locality scope

The inherited character compensator already has zero disjoint-support residual, and the new operator acts only on the charge-holonomy character sector and one qutrit counter, tensor identity on spectators. Moving the location of the wrap phase is gauge, so no absolute starting point is physical.

That does **not** certify the new frame projection. We have checked locality of the conditional carry and covariance of the projector, but no existing growth rule dynamically produces that projector.

## Verdict

There is now a clean minimal **conditional construction**:

1. a six-state proper crown frame;
2. three append-only advances forming one closed lifted winding;
3. a holonomy-twisted qutrit carry depositing \(\chi_c(h)\);
4. conjugate phase under reversal and exact spectator locality.

But a physical Dehn twist has not been derived. Two inputs remain unselected:

1. a covariant local rule that identifies the relevant three factors and imposes nondegeneracy/proper colouring, removing the three diagonal zero-sum states and selecting rank 6 inside \(M_{27}\);
2. a CST sewing rule that forces the Wilson character to appear as the wrap cocycle rather than allowing us to install it by hand.

The useful new conclusion is that the algebraic problem is solved and the selection problem is now precise. The next gate should attack the first missing input: determine whether incidence nondegeneracy, faithful boundary reads, or overlap coherence forces the proper-colouring projector. If none does, the frame is extra structure and this line should stop being advertised as emergent.
