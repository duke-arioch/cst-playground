# Fixed-charge edge-to-face heat coarse graining

## Verdict

**The heat identity is exact only after forgetting the physical charge
boundary.  It fails on fixed charge fibres.**

The map

```text
four edge marks  <->  (four vertex charges, cycle flux Phi)
```

is bijective on all `81` configurations: every one of the
`27` charge fibres contains exactly one lift at each
`Phi=0,1,2`.  This makes the negative result a physical conditional statement,
not information loss inside a fibre.

## The unconditional identity survives

After the charge coboundary is removed, summing over the boundary charges gives

```text
P(Phi) = [0.350485408958, 0.324757295521, 0.324757295521]
        = q_t(Phi),   t=3.660170976917,
```

with residual `5.551e-17`.  This confirms the previous
edge-to-heat result independently.

But retaining charge gives

```text
I(charge:Phi)                  = 0.469109 nats
joint/product TV               = 0.426407
conditional-profile TV diameter= 0.923540.
```

The heat marginal is therefore produced by averaging correlated charge
contexts; it is not a sufficient joint law.

## Torsor and heat classifications

There are `5` inequivalent profile shapes even after
allowing an arbitrary charge-dependent translation of the flux origin:

| charge contexts | canonical profile up to translation | exact symmetric heat contexts | continuous-semigroup contexts |
|---:|---|---:|---:|
| 1 | `[0.011983, 0.011983, 0.976034]` | 1 | 1 |
| 4 | `[0.032137, 0.096545, 0.871318]` | 0 | 4 |
| 4 | `[0.032137, 0.871318, 0.096545]` | 0 | 4 |
| 6 | `[0.052493, 0.473753, 0.473753]` | 0 | 0 |
| 12 | `[0.199833, 0.199833, 0.600333]` | 12 | 12 |

Consequently:

```text
one universal profile                         NO
one universal profile up to recentering       NO
charge-dependent symmetric heat profile       13/27
general continuous Z3 semigroup after shift   21/27
nonembeddable fibres                           6/27
```

The six nonembeddable fibres have an `anti-heat` shape with two large equal
outcomes and one suppressed outcome.  No choice of torsor origin turns them
into a finite-time continuous convolution semigroup.  The maximum best heat
fit still misses by TV `0.210630`.

No affine-linear charge rule selects all best flux centers: the best rule
matches `19/27` contexts.  A nonlinear
context-dependent origin would therefore be additional structure, and would
still not repair the six nonembeddable fibres.

## Covariance is not the problem

```text
middle reflection residual       = 2.220e-16
diamond birth-order residual      = 0.000e+00
disjoint spectator ratio residual = 3.553e-15.
```

The conditional family is lawful and covariant.  It is simply not one
universal face heat law.

## Meaning

The old edge fugacity supplies a genuine microscopic diffusion whose
**charge-forgotten shadow** is the heat kernel.  It does not derive the
non-coboundary face action on the full decorated state space:

```text
retain charges    -> contextual bridge profiles, 5 torsor shapes
forget charges    -> exact universal Z3 heat kernel.
```

So the apparent edge/face unification is operational, not fundamental.  It is
available to an observer who cannot read the incidence boundary.  A
decoration-faithful dynamics still needs either the separate face interaction
or a larger joint generator on `(charge,Phi)`.

The next minimal constructive question is whether the 81-state joint
charge/flux transfer admits a small reflection-covariant continuous generator
whose charge-forgotten quotient is the heat semigroup.  That would retain the
physical correlations while turning the five contextual profile shapes into
one Markovian joint law.  Failure would establish the genuine face term as an
independent coupling rather than a coarse description of edge diffusion.

## Premortem scope

No charge-dependent center, area, drift, or generator has been installed.  The
increasingly permissive fits are falsifying controls only.  Nothing is adopted
into the programme.

Reproduce with:

```text
python working/support_fixed_charge_edge_to_face_heat_coarse_graining_gate.py
```
