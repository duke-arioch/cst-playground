# Successive native-carrier composition gate

## Result

A positive, spectator-local, deletion-order-independent observer-functor
segment now exists across two changing-carrier steps:

\[
 10\longrightarrow9\longrightarrow8.
\]

All 20 gates pass.

## Resolution schedule and scope

The construction starts from the positive ten-cap canonical parent at single
strength `0.9`.  The first correlated descent produces the inherited nine-cap
law at strength `0.6`; the second produces the native-eight target law at
strength `0.4`.  Both lower pair laws are inherited postprocessings of the
positive native reference `eta=0.8672` law.

The values `0.6` and `0.4` are deliberately interior admissible choices. They
are not dynamically selected constants.

## Carrier composition

The composed quantum comparison is

\[
 Q_{10\to8}=Q_8Q_9.
\]

It is a coisometry to `2.66e-15`, maps all eight retained rays with residual
`1.81e-15`, and has squared ray scale `0.984848484848484`.

The key path check swaps the two source caps that will ultimately be deleted.
The composed carrier map is invariant under that swap to `2.34e-15`. Thus its
definition does not secretly privilege which deleted cap is removed first.

## The inherited `9 -> 8` repair

The second kernel is solved against the actual inherited nine-cap pair law,
not a freshly canonicalized `eta=0.6` law. Its conditional operator
coefficients are

```text
(c0,c1,c2)=(0.0163364228, 0.0275956417, 0.4910509646).
```

It has:

- coefficient residual `2.50e-16`;
- classical Frechet slack `0.114418`;
- optimized common count-cell floor `0.00305263642`;
- full hierarchy residual `1.52e-14`;
- maximum spectator residual `2.44e-15`.

So the second adjacent repair remains strictly inside the stochastic cone and
is local on every retained output context.

## Composition square

Three complete eight-cap POVMs were constructed:

1. delete original cap 9, apply `K9`, delete cap 8, apply `K8`;
2. delete original cap 8 first, canonically relabel, then delete cap 9;
3. restrict directly to eight caps and apply the composite stochastic kernel
   `K_(10->8)=K_(9 marginal) K8` together with `Q8 Q9`.

The complete-parent residuals are

```text
alternate deletion orders       4.51e-17
two-step versus direct composite 2.05e-16
```

The direct composite kernel is strictly positive, with minimum transition
`2.99813e-4`, row residual `1.22e-15`, covariance residual `9.71e-17`, and
spectator residual below `2.45e-15` for every retained size one through seven.

The common eight-cap output parent has:

- minimum effect eigenvalue `4.14972e-4`;
- completeness residual `5.77e-15`;
- single-law residual `1.55e-15`;
- pair-law residual `2.16e-15`;
- permutation-covariance residual `2.44e-17`;
- positive and complete marginals for every one of its 255 nonempty contexts.

## Interpretation

This is the first nontrivial finite segment of a changing-carrier observer
functor. The result is stronger than two isolated adjacent repairs: the two
maps compose, the composite is itself spectator-local and covariant, and two
different deletion orders give the same full output parent.

It still does not select a unique functor. The sharpness schedule and higher
conditional moments are admissible bridge choices, and only the sizes
`10,9,8` have been connected. The next mathematical problem is no longer
whether composition can work, but whether one can find a uniform recursive
section of the count-moment polytopes for every `n`, preferably with an
analytic formula and nonvanishing positivity margin.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Carrier deletion-order invariance was checked before the stochastic solve. |
| Observable well-defined | CLEAN | Equality is tested on complete POVMs and canonically relabeled carrier maps. |
| Smuggled assumptions | CLEAN | The `0.6,0.4` schedule and LP section are declared bridge choices. |
| Physical vs artifact | CLEAN | Full positive parents and stochastic matrices are compared, not optimizer paths. |
| Effect size | CLEAN | Every positivity margin and residual is reported. |
| Simplest alternative | CLEAN | Direct-equals-composite is treated as a control; alternate deletion order is the nontrivial gate. |
| Falsifiability | CLEAN | Failure of deletion-order equality, locality, or any full-parent square would reject the construction. |

Artifacts:

- `support_successive_native_carrier_composition_gate.py`
- `support_successive_native_carrier_composition_gate.json`
