# Law/state endpoint condensation crossover

## Scope

This note separates an exact theorem about the certified constant-hazard
active frontier from a finite numerical certificate for its charge-resolved
law/state endpoint.  It is a theorem about the declared bounded-front
effective model, not about bare CST and not yet about a spacetime continuum.

Let

```text
M=sum_i n_i,
Q=sum_i n_i^2,
```

for the `K` active block masses.

## Proposition 1: endpoint retirement channels

On the equality face of the compatibility cone, put

```text
s=sqrt(q0),
t=s/(2+s),
epsilon=1-s.
```

Then `a=(s^2,s,s)`, and the fusion-coboundary law gives exactly

```text
rho(g,h)=1-s^2   if g=0 or h=0,
rho(g,h)=1-s     if g=h is nonzero,
rho(g,h)=0       if {g,h}={1,2}.
```

At `s=1` the charge marginal is uniform.  Averaging the displayed channels
against the face marginal `p=(s,1,1)/(s+2)` gives

```text
rho_iid(s)
 = [(s^2+4s)(1-s^2)+2(1-s)]/(s+2)^2
 = (4/3)epsilon+O(epsilon^2).
```

Thus the closure endpoint, unlike a generic face point, makes total
retirement activity vanish.

## Theorem 2: exact constant-hazard crossover

For the constant-hazard process with retirement probability `rho>0`, the
certified drift closure gives

```text
E[M]=K(1+rho)/(2rho).
```

Solving the exact stationary `M^2,Q` system yields

```text
E[Q]/E[M^2] = A(K,rho)/B(K,rho),

A = K rho^3 + K rho^2 + K rho + K
    -2 rho^3 - rho^2 -3 rho,

B = K^2 rho^3 +2K^2 rho^2 +K^2 rho
    -2K rho^3 -5K rho^2 +K +3rho^2 -3rho.
```

Therefore, for `rho=z/K` with fixed `z>0`,

```text
lim_(K->infinity) E[Q]/E[M^2] = 1/(1+z).
```

The ratio is label-free and lies between the equal-mass scale `1/K` and one.
Its nonzero joint limit means that one or a few blocks carry a macroscopic
fraction of the active mass.  This is a condensation crossover, with scaling
variable `K rho`.

## Conditional charge-resolved corollary

The endpoint charge chain mixes on `O(K)` updates, whereas retirement occurs
on `O(K/epsilon)`.  If its fast charge dynamics homogenizes the rare hazard,
Proposition 1 and Theorem 2 predict

```text
E[M] ~ 3K/(8epsilon),
E[Q]/E[M^2] -> 1/(1+4K epsilon/3)
```

in the corresponding scaling window.

This homogenization statement is not asserted as an all-`K` theorem.  Its
finite certificate retains the charge carried by every mass and tests three
two-newborn laws with the same marginal.  Across 57 trajectories through
`K=128` it finds:

```text
stationary activity/epsilon             1.325204  (limit 4/3)
fixed-K exponent of E[M]               -0.931083  (limit -1)
max condensation residual,
  activity-matched exact model          0.032743
max condensation residual,
  parameter-free endpoint curve         0.034379
max mean-mass surrogate residual        0.073387
max half-window mean-mass drift          0.140458
max half-window condensation drift       0.060696
append-only mass residual                0
```

Equal-pair and conjugate-pair newborn controls preserve nonzero linear
retirement activity and the condensed regime.  The machine certificate is
`support_law_state_endpoint_mass_scaling_gate.py` and its JSON/result files.

## Interpretation

The compatibility cone has two distinct boundary facts:

1. A generic equality point only loses a uniform one-step retirement bound;
   its exceptional pair destroys itself, so the face is not critical.
2. The closure endpoint `(q0,t)=(1,1/3)` makes total retirement vanish and has
   an inverse-`epsilon` mass divergence with a `K epsilon` condensation
   crossover.

The second fact is genuinely new dynamics inside the bounded-front model, but
it is not a continuum-gravity result.  Condensation can produce one dominant
causal block rather than an extended manifold.  A continuum interpretation
requires an additional intrinsic geometric observable—causal distance,
interval abundance, dimension, or metric response—to scale nontrivially on
these mass partitions.

