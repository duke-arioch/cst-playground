# Minimal holonomy-controlled geometry-amplitude gate

## Decision

**PASS as a conditional admissibility/classification result; NOT a selected growth law.** A non-fibre-blind operator amplitude survives gauge invariance, `GL(2,3)` covariance, exact completeness, spectator locality, and refoliation. The existing contracts do not determine its parameters.

## Smallest concrete cell

The parent is the completed four-event causal diamond. Precursors `0b0111` and `0b1111` are both legal and produce nonisomorphic five-event children, adding respectively `3` and `4` causal relations. Their binary competition is the declared local decision cell; it is not claimed to exhaust every possible child of the parent.

The inherited conserved control is the gauge-invariant holonomy `h in F3^2`. Exhaustive componentwise verification covers `2187` edge/gauge cases with `0` failures.

## Exact classification

`GL(2,3)` has order `48` and exactly two orbits on `F3^2`: `{0}` and the eight nonzero values. Hence every positive diagonal/nondemolition equivariant binary isometry has the form

`|h> -> |h>[sqrt(p_o)|open> + exp(i delta_o)sqrt(1-p_o)|full>]`,

with one unit amplitude vector for each orbit `o in {zero, nonzero}`. The canonical positive probability sector is therefore the square `(p_zero,p_nonzero) in [0,1]^2`, not a single selected point.

For the explicit witness `p_zero=4/5`, `p_nonzero=1/5`, `delta_nonzero=2*pi/3`:

- completeness residual: `2.221e-16`;
- `GL(2,3)` covariance residual: `0.000e+00`;
- distance of the open Kraus operator from its closest scalar: `0.397523196000`;
- spectator probability/state, disjoint-refoliation, and shared-control commutator residuals: `2.220e-16`, `8.442e-17`, `0.000e+00`, `0.000e+00`.

On the D45 Haar holonomy state, `P(open)=4/15` while `P(h=0|open)=1/3`, compared with prior `P(h=0)=1/9`. The exact branch contrast is `p_zero-p_nonzero=3/5` and the orbit/geometry mutual information is `0.114712647054` bits. Thus the coupling genuinely changes geometry amplitudes according to conserved quantum data.

## The symmetry fork

Full translations `h -> h+g` act transitively and would force the two orbit vectors to coincide, recovering the fibre-blind law. But those translations change physical holonomy; they are not vertex gauge transformations. Imposing them is therefore a new global symmetry axiom, not a consequence of gauge redundancy.

## What was and was not obtained

The no-coupling theorem is false for this minimal declared cell: a local operator-valued backreaction exists. What remains unselected are its two probability parameters and relative phases, its embedding into a globally normalized all-child append law, and any continuum limit. This is an admissible categorical family, not yet an explanation of why a particular event occurs.
