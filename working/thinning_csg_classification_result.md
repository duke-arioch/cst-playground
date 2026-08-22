# Uniform-thinning closure and fixed points of finite CSG

## Question

Does uniformly deleting an element from a positive CSG causet and taking the
induced order produce another CSG law? If so, are any nondegenerate laws fixed
under this thinning operation?

Uniform induced deletion is deliberately distinguished from deleting the
last-born maximal element and from conditioning on a post. It is the operation
used by the continuum/manifoldlikeness tests.

## Correct quotient

The induced causet is physically unlabeled. Inherited birth labels are not
uniform after deletion and must be forgotten before comparing distributions.
Requiring equal probabilities for inherited natural labels would create a
spurious obstruction. All closure equations below are therefore aggregated by
unlabeled isomorphism class.

This correction was material: at the inherited-label level the residuals
factor as `a(a+b)` and `b(a+1)`, but those are not physical closure conditions.

## Exact `4 -> 3` calculation

Normalize the source couplings as

```text
(t_0,t_1,t_2,t_3)=(1,a,b,c)
```

and allow the thinned three-element target to have

```text
(u_0,u_1,u_2)=(1,x,y).
```

All forty naturally labelled four-causets are grown with exact CSG
probabilities. Each vertex is deleted with probability `1/4`; induced orders
are canonicalized and aggregated into the five unlabeled three-causets. The
target CSG law is evaluated exactly on the same quotient. All distributions
normalize identically.

The diagonal probabilities determine the only possible `x,y` as rational
functions of `a,b,c`; the remaining unlabeled probabilities are exact closure
equations.

## Closure is not fixedness

There is an exact nontrivial boundary trajectory:

```text
(1,0,0,c)  ->  (1,0,3c/(4+c)).
```

All five unlabeled residuals vanish identically. The source either remains an
antichain or creates a three-parent star at the fourth birth. Deleting the top
returns an antichain; deleting one of the three bottoms produces the
two-parent target, giving the factor `3c/(4+c)`.

Exact-distribution numerical searches at fixed source ordering fractions
`0.05,0.10,0.20,0.40` rediscover this boundary family with TV residuals between
`2e-9` and `7e-8`. Thus one-step CSG closure is not unique to geometric
couplings. These solutions lie on, or arbitrarily close to, a zero-coupling
boundary rather than in the strictly positive interior. A complete
classification of every closure trajectory has not been proved.

Transitive percolation is not exactly closed. Substituting

```text
(1,a,a^2,a^3)
```

leaves unlabeled residuals proportional to `a^3` or `a^4` times strictly
positive polynomials. They vanish only at the antichain endpoint `a=0`.

## Exact fixed-point classification

For a fixed point, the thinned target must retain the same low couplings:

```text
x=a,
y=b.
```

After removing denominator factors `(a+1)(2a+b+1)`, which are positive in the
`t_0>0` patch, the five exact unlabeled equations have lexicographic Gröbner
basis

```text
{a^2-2b, ab, b^2, c}.
```

Therefore

```text
b=0,
a=0,
c=0.
```

The antichain is the only exact `4 -> 3` uniform-thinning fixed point with
`t_0>0`. In particular there is no strictly positive fixed point and no TP
fixed line. Independent constrained searches at ordering fractions from
`0.05` through `0.70` find no nondegenerate fixed point and reproduce the
increasing residual away from the antichain.

The `t_0=0` originary boundary is outside this normalization patch and is not
classified here.

## Consequences

The hoped-for statement “only geometric `t_k=s^k` is thinning-stable” is
false. The correct finite result is:

```text
nontrivial exact closure: yes, on special running boundary trajectories;
nondegenerate exact fixed point: no, already at 4 -> 3;
TP exact fixed point: no;
antichain fixed point: yes.
```

This means the bare `N=7` Minkowski obstruction cannot be transferred to
large randomly thinned causets by invoking an exact CSG fixed line. A viable
classical continuum would require scale-dependent couplings and, generically,
projection back onto CSG after thinning. The previously observed
`p(N)~log(N)/N` trajectory is therefore conceptually the right kind of object,
but its interval-profile failure remains.

The next sharp gate is approximate rather than exact: linearize uniform
thinning plus best CSG projection around the running low-density trajectory.
If every non-geometric direction is irrelevant and the projected flow is
attracted to TP, the TP interval defect becomes the effective classical
obstruction. If a relevant non-geometric direction survives, it is the only
remaining classical channel for incidence/archive backreaction to target.

## Reproducibility

- `thinning_csg_symbolic.py/json`: exact quotient, boundary map, TP control and
  Gröbner fixed-point certificate.
- `thinning_csg_numeric_classification.py/json`: constrained nondegenerate
  closure/fixed-point controls.

