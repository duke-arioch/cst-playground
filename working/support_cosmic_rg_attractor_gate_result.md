# Cosmic-renormalization attractor gate

## Verdict

The established post-induced CSG map produces **functional-form universality
in a broad basin, but no numerical selector**.

It can erase microscopic structure and leave a transitive-percolation law,
but the surviving rate is the largest rate already present in the initial
couplings.  Every pure transitive-percolation rate is an exact fixed ray.  The
full positive CSG cone also contains runaway sequences that approach no finite
ray.  The map therefore cannot reduce our surviving local-law freedom to a
unique constant.

The decorated payload conclusion is even sharper: the CSG post map does not
define a nontrivial renormalization channel on the bounded cycle carrier.  In
the canonical spectator-natural extension, ancestral tree edges do not enter
the cycle coordinates and all eight payload-orbit masses remain fixed.

## 1. Exact map and observable

For a post with `N` ancestors, the inherited CSG transformation is

```text
(M^N t)_k = sum_(l=0)^N binom(N,l) t_(k+l).
```

Overall multiplication of all couplings is physically irrelevant.  The gate
therefore uses projective successive ratios and the support observable

```text
R = [(M^N t)_3+(M^N t)_4] / [(M^N t)_2+(M^N t)_3],
```

which is exactly the full-support versus partial-support weight ratio in the
newly classified support causet.

No simulation, fitting, or truncation is involved.  Every reported value is
an exact rational number.

## 2. The transitive-percolation fixed line remains a line

For `t_k=s^k`,

```text
(M^N t)_k = (1+s)^N s^k.
```

The prefactor disappears projectively, so every `s` is fixed.  Exact controls
at `s=1/4,1/2,1,2` and post sizes `1,2,5,12` have zero residual, and the support
ratio remains exactly `R=s`.

Hence the selector rank on the numerical rate is zero.  Attraction to the
transitive-percolation family must never be described as selection of one
member of that family.

## 3. What the map does select: the largest existing exponential rate

For a finite positive rate mixture

```text
t_k = sum_a w_a s_a^k,
```

the transformation is exact Bayesian reweighting:

```text
w_a(N) = w_a(1+s_a)^N / sum_b w_b(1+s_b)^N.
```

If there is a unique largest rate `s_*`, all smaller components are suppressed
relative to it by powers of

```text
(1+s_a)/(1+s_*).
```

Two very different mixtures with largest rate `2/3` both converge to the same
`2/3` ray.  Their support ratios at post size 64 are respectively
`0.6666666660` and `0.6666500884`.  A mixture whose largest rate is `3/2`
instead converges to `1.5`, with nonmaximal posterior mass about
`1.35e-17` at the same post size.

This is real universality of functional form.  Its simplest explanation is
also its exact mechanism: the post conditions the latent mixture toward the
component that makes a large ancestral era most probable.  It reveals an
initial endpoint; it does not manufacture one.

The basin extends beyond positive mixtures of nonnegative rates.  The
strictly positive sequence

```text
t_k=(2/3)^k [1+(1/3)(-1)^k]
```

has its alternating component erased exponentially.  Its maximum successive
ratio error falls from `2/3` to about `1.91e-23` by post size 32.

## 4. The global-attractor claim is false

The positive CSG sequence

```text
t_k=k!
```

is admissible.  It is also the moment sequence of an unbounded positive rate
distribution.  Under the post map its first effective ratio runs as

```text
N:                 8       16       32       64
(M^N t)_1/(M^N t)_0: 8.0000  16.0000  32.0000  64.0000
```

and the support ratio grows from `11.20` to `67.03`.  It approaches no finite
transitive-percolation ray.  Thus exponential-tail control or compact rate
support is a basin assumption, not a consequence of nonnegative CSG
couplings.

## 5. Extension to the bounded newborn carrier

The support carrier has `V=9`, `E=15`, and cycle rank

```text
beta_1=E-V+1=7.
```

Adding `N` tree-like ancestors below its unique minimum adds `N` vertices and
`N` edges.  Exact counts through `N=8` retain `beta_1=7`; the new edges have
zero coefficient in every old cycle.  Therefore the old cycle-coordinate map
is the identity.  The eight causal-automorphism orbit masses—including an
explicit unequal control—do not run.

This is the only canonical conclusion supplied by the present axioms.  A
general decorated past of a post could itself contain cycle memory, but the
ordinary CSG post transformation says nothing about how that memory should be
read into a future newborn payload.  Any nonidentity map would be an additional
archive-to-payload dynamical channel and must be justified and tested as such.

## Consequence for the programme

Cosmic renormalization improves the classification but does not close it:

```text
generic controlled CSG detail  -> often irrelevant
largest finite TP rate         -> retained, not selected
unbounded-tail laws            -> possible runaway
decorated response values      -> no canonical flow
newborn orbit masses           -> identity under spectator extension
K_t                            -> separately durable global state
```

The proposed renormalization selector is therefore exhausted.  More iterations
of the same map cannot determine the remaining constants.

The productive next move is architectural rather than another selection
search: state the minimal toy theory with its derived laws, its finite list of
local constants, and its global state data, then ask which observable
predictions are insensitive to those constants.  Universality should now mean
parameter-insensitive predictions, not parameter elimination.

