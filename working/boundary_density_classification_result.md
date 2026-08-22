# Register-local boundary-density classification

## Verdict

The proposed selector fails exactly. A register-local, `S3`-covariant positive
boundary density is not new dynamical information: together with its curvature
prior it is precisely a reparameterization of the existing three-coupling
tetrahedron.

Indexing the density by the five intrinsic newborn shapes `h_sigma` makes the
underdetermination larger, not smaller. Worse, the complete inventory of those
shape labels is not sufficient state information for causal gluing: the first
counterexample occurs on four-element causets.

## Premortem

| Check | Status | Resolution |
|---|---|---|
| Analytical test first | CLEAN | The covariance commutant and positivity interval were solved before scanning. |
| Observable well-defined | CLEAN | Density spectra and Born pairings are frame-covariant. |
| Smuggled assumptions | CLEAN | No metric equation or fitted shape potential was introduced. |
| Physical vs algorithmic | CLEAN | Canonical gluing and unlabelled causets were used. |
| Effect size | CLEAN | Exact modulus dimensions and constraint ranks are reported. |
| Simplest alternative | CLEAN | Reparameterization of the old tetrahedron is explicitly tested. |
| Falsifiability | CLEAN | Any unique positive solution or autonomous shape state would have reversed the verdict. |

## Exact local density cone

For one intrinsic causal shape, phase-frame and stabilizer covariance force the
normalized seeds to

```text
rho_d = (1-lambda_d) I/3 + lambda_d |+><+|,
-1/2 <= lambda_d <= 1.
```

Reflection identifies the two curved fibres, so there are exactly two density
moduli:

```text
lambda_0  : zero-curvature qutrit sharpness,
lambda_1  : curved-fibre qutrit sharpness.
```

Let `P` be the total zero-curvature prior. Multiplying the normalized densities
by `P` in the flat fibre and `(1-P)/2` in each curved fibre gives the effect
coordinates

```text
p = 2P(1-lambda_0)/3,
q =   P(1+2lambda_0)/3,
r = 2(1-P)(1-lambda_1)/3,
s =   (1-P)(1+2lambda_1)/3.
```

This map is a bijection onto the old positivity tetrahedron. The inverse is

```text
P        = p+q,
lambda_0 = (2q-p)/(2P),
lambda_1 = (2s-r)/(2(1-P)),
```

away from inactive boundary fibres. The numerical reconstruction residual is
`3.33e-16`.

Thus a boundary prior plus two density sharpnesses are exactly the three old
couplings in different coordinates. Treating them as a selector would be
circular.

## Constraint ranks

For arbitrary interior values throughout the positive domain:

```text
S3 covariance residual                 2.29e-16
effect normalization residual          4.45e-16
Bell spectator residual                3.33e-16
maximally mixed fixed-density residual 4.44e-16
weak gluing residual                    2.78e-16.
```

All of these conditions pass on the entire family. Their selector rank is
zero.

The five causal shapes

```text
(0,0), (1,0), (2,0), (1,1), (2,1)
```

are scalars under the internal `S3`, so covariance cannot relate their
densities. Consequently the minimal shape-indexed family has

```text
2 density moduli per shape  -> 10,
3 effect moduli per shape   -> 15.
```

## Weak and strong gluing

Weak gluing merely asks for closure under canonical blocking. It preserves the
whole tetrahedron and removes no modulus.

Strong gluing asks for exact RG fixedness. It leaves the three already known
points:

| fixed point | boundary coordinates `(P,lambda_0,lambda_1)` | commutant dimension |
|---|---|---:|
| sharp flat `S` | `(1,1,inactive)` | 3 |
| uniform `U` | `(1/3,0,0)` | 9 |
| scalar flat `D` | `(1,0,inactive)` | 9 |

None has scalar-only commutant dimension one, so none realizes full quantum
transfer to the archive. If the five shapes are permitted independent fixed
densities, strong gluing leaves

```text
3^5 = 243
```

assignments. Requiring the same law on every shape still leaves three choices,
not one.

## The shape state is not autonomous

The exact undecorated causet census asks whether two causets with the same
complete multiset of vertex `h_sigma` labels possess the same numbers of legal
newborn moves of each shape. They do through three elements and fail at four:

```text
stage                    2   3   4   5   6
ambiguous shape classes  0   0   3  19  55.
```

The first pair has shape inventory

```text
{(0,0),(0,0),(1,0),(1,0)}.
```

Canonical mask `72` is two disjoint two-element chains. Canonical mask `192`
is a two-child fork plus an isolated point. Their future newborn-shape
histograms, ordered by the five shapes above, are

```text
mask 72  : (1,2,1,2,3),
mask 192 : (1,2,1,2,4).
```

The local shape inventory forgets whether the two one-parent vertices share a
parent, and that forgotten incidence changes the next legal moves. Therefore
`h_sigma` is a valid local observable but not a sufficient causal-boundary
state for an autonomous action or gluing law.

## Interpretation

This identifies a firmer foundational boundary:

- CST order plus decorated conservation determines the allowed histories,
  archive algebra and causal connection;
- a density assigned independently to each local shape only renames the free
  transition weights;
- the missing dynamical state must retain enough boundary incidence to predict
  future legal moves;
- a positive action on that sufficient state is still required.

The next non-arbitrary step is therefore not another ansatz for the density.
It is an exact **causal-state refinement**: partition finite causets by their
future decorated transition signatures, iteratively refine until the partition
is Markov/lumpable, and measure whether the minimal sufficient boundary state
stabilizes at finite dimension. Stabilization would supply the carrier on
which a positive density should live; unbounded growth would show that no
finite-memory local action of this type can be fundamental.

## Reproduction

```text
python working/boundary_density_classification.py
```

Machine-readable output is in `boundary_density_classification.json`.
