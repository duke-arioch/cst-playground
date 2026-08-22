# First non-factorizing defect backreaction witness

## Question

The marked defect model derives F/R transport from tetrahedral and ribbon
incidence, but its transfer still factorizes:

```text
T_total = T_geometry tensor U_defect.
```

Can a local geometric closure control the defect transport, producing a
positive consistent kernel in which geometry and defect are genuinely
entangled?

## Product-kernel rigidity

Decompose the marked 2-to-2 transfer into its 15 resolved geometric closure
components `T_r`.  Linearize the most general closure-dependent infinitesimal
SU(2) rotation,

```text
delta T = sum_(r,a) h_(r,a) T_r tensor (i sigma_a F),
```

while requiring the old maximally mixed product kernel to remain consistent.
Including a rate variation gives 46 real variables.  The real/imaginary
constraint matrix has shape `20000 x 46`, rank 43, and nullity three.  Those
three directions are exactly the closure-independent X, Y, and Z rotations.

Thus no closure-dependent matrix coupling can preserve the old product kernel
at first order.  Backreaction requires the kernel itself to become
geometry--defect correlated.

This rank decision is numerical but extremely well separated: the smallest
four nonzero singular values are approximately `734, 306, 306, 306`.

## Controlled local coupling

Choose the local geometric observable

```text
q(r) = number_of_tau_labels(r) - 4
```

and a coupling angle `theta = 0.35`.  The resolved marked transport is

```text
U_r = exp(i theta q(r) Z) F,
T_coupled = sum_r T_r tensor U_r.
```

This is closure-local and non-factorizing.  Its distance from the factorized
transfer in the tested norm is `1.012905`.

## Coherent entangled kernel

Start from a positive product kernel at the later interface and pull it back:

```text
K_before = T_coupled^dagger K_after T_coupled.
```

The result is automatically strongly positive.  The experiment finds:

- kernel rank `2`;
- minimum eigenvalue `-1.66e-12`, numerical zero;
- operator Schmidt rank `4`, compared with `1` for a product kernel;
- normalized Schmidt ratios `1, 0.316, 0.129, 0.049`.

The operator Schmidt rank proves that the kernel cannot be written as a
geometry kernel tensor a defect density matrix.

## Operational backreaction

Repeat the pullback with the defect in fusion channel `1` and in fusion
channel `tau`, then trace out the defect and normalize the geometric kernels.
Their maximum entrywise difference is

```text
0.06252075.
```

Thus the geometric quantum measure at the earlier stage depends on the defect
state.  This is a concrete operational backreaction signal, not merely an
entangled choice of notation.

## Three-stage coherent family

The coupled 2-to-2 event is preceded by the verified remote 1-to-3 growth
event.  Pulling the kernel through both stages gives

```text
geometry x defect dimensions: 30 -> 100 -> 100
kernel ranks:                 2  -> 2   -> 2
stage-0 operator Schmidt rank: 4
recursion residuals:           0, 0.
```

The entangled backreaction therefore persists through a nontrivial
nonstationary append-only history.

## What is proved and what is not

Proved on the finite history:

1. the old product kernel is infinitesimally rigid against closure-controlled
   SU(2) transport;
2. a local non-factorizing transfer produces a positive rank-two entangled
   coherent family;
3. the geometry marginal responds to the defect channel; and
4. the response persists across three stages.

Not yet proved:

1. that `q(r)` or `theta` is dynamically selected;
2. a closed local formula for the entangled kernel at arbitrary stages;
3. covariance around competing Pachner/pentagon paths;
4. Bell/Markov locality for multiple interacting defect patches; or
5. a classical force, mass, dispersion relation, or curvature limit.

The exact recursion here is nonstationary pullback consistency: valuable, but
abundant in general.  The next discriminator is **multi-path covariance**.
The coupling must survive pentagon and independent-square relations, or be
replaced by a fixed local covariant renormalization channel.

## Reproduction

```text
python working/fusion_defect_backreaction.py
```
