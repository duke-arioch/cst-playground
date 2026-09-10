# Global holonomy-amplitude extension gate

## Decision

**PASS as a clean obstruction/classification.** The obvious globally normalized extension of C52 preserves disjoint-spectator odds but fails refoliation. The general positive consistency repair is a Doob transform by harmonic endpoint data. Finite-horizon repairs exist exactly, but they are future-cap dependent; the minimal horizon-independent exponential control is forced back to fibre blindness.

## Direct all-child extension

At each marked-diamond descendant, partition every legal precursor according to whether it contains the marked top. Preserve a positive reference law within each class but force the total open-class probability to `p_zero=4/5` or `p_nonzero=1/5` according to holonomy orbit.

This construction is normalized at every state and exactly preserves the tested odds under a disjoint isolated spectator, yet it has refoliation failures `{'zero': 186, 'nonzero': 186}`. The obstruction is therefore path consistency, not Bell-style spectator cancellation, gauge covariance, or numerical precision.

## Doob/harmonic classification

For a strictly positive reference kernel `K`, any positive deformation whose path Radon--Nikodym ratio is endpoint-dependent has

`K'(C,D)=K(C,D)F(D)/F(C)`.

Normalization is equivalent to harmonicity:

`F(C)=sum_D K(C,D)F(D)`.

A positive terminal payoff at horizon `N` can always be propagated backward to produce such an `F`. Every finite-horizon certificate here has zero normalization and refoliation failures and reproduces the C52 probabilities at one step.

But the resulting first-step law changes when the cap moves. The exact first-kernel TVs are `{'zero': {'H1_vs_H2': Fraction(1, 30), 'H2_vs_H3': Fraction(65, 2082)}, 'nonzero': {'H1_vs_H2': Fraction(8, 165), 'H2_vs_H3': Fraction(5240, 214269)}}`. This is a boundary-conditioned “will-have-been” law, not an autonomous growth selector.

## Minimal autonomous ansatz

For the local exponential payoff `F(C,h)=r_h^n_full(C)`, the harmonic equation is

`1=B0(C)+r_h B1(C)=1+(r_h-1)B1(C)`.

Because the full class has positive mass at every tested descendant—and structurally always includes the full precursor—harmonicity forces `r_h=1`. That is the fibre-blind point. More general positive harmonic functions are not excluded, but choosing one is precisely boundary/infinite-tail data unless another principle selects it.

## Scope

The Doob theorem is reference independent. Transitive percolation at `p=2/5` is used only for one exact positive DGC certificate; it is not adopted. The result does not rule out a global law with evolving holonomy, non-diagonal controls, additional local state, or an independently selected infinite-horizon harmonic function.
