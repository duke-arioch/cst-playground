# Marked CST / fixed-`M9` archive selector

## Question

Does the coherent nine-direction Weyl archive, together with CPTP evolution,
`SL(2,3)` covariance, disjoint-spectator locality, projective gluing and a
stationary archive density, fix or relate the two parameters of the minimal
marked transitive-percolation model?

The parameters are

```text
p      = probability that a potential link is present,
theta  = probability that a present link has the zero F_3^2 mark.
```

## Exact embedding

The public one-link record has ten mutually exclusive outcomes:

```text
absence:                         1-p,
present with zero mark:          p theta,
present with mark g != 0:        p(1-theta)/8  for each of eight g.
```

The corresponding hidden archive action uses the qutrit Weyl operators
`W_g`.  Both absence and the zero mark act by `W_0=I`.  After forgetting the
public outcome and compressing to the fixed nine-direction archive, the
channel is therefore

```text
Phi_(p,theta)(rho)
  = [1-p+p theta] rho
    + [p(1-theta)/8] sum_(g != 0) W_g rho W_g^dagger.
```

Consequently it depends on the two microscopic parameters only through

```text
q = p(1-theta),
```

the probability of a nontrivial Weyl action.  In the Weyl basis its spectrum
is exactly

```text
1                         on I,
d = 1 - 9q/8              on each of the eight traceless W_g.
```

## Gate results

The implementation tested 25 points spanning the closed `(p,theta)` square.
The largest residual across normalization, CPTP completeness, unitality,
raw-ten-outcome to `M9` channel compression, `I/3` stationarity, all 24
`SL(2,3)` label transformations, an entangled disjoint spectator, two-site
projective marginalization and Weyl diagonalization was

```text
5.565e-16.
```

The results are:

```text
selector rank of the structural equations on (p,theta):  0
parameter rank of the full public record:                 2
parameter rank of the unread M9 channel:                  1
```

The rank-one claim has an explicit witness.  The two points

```text
(p,theta) = (1, 1/3),
(p,theta) = (3/4, 1/9)
```

both have `q=2/3`.  Their hidden archive superoperators agree to
`1.671e-16`, while their public probability vectors differ by `1/4` in max
norm.

Even demanding a unique mixing fixed density does not select a value.  For
every `q>0`, `|d|<1`, so `I/3` is the unique fixed density and the channel is
primitive.  At `q=0` the channel is the identity and the whole algebra is
fixed.  Primitivity removes only that boundary; it supplies no equation in the
interior.

## What a stronger fixed-point postulate would do

There is one real but optional selection result.  If "archive fixed point" is
strengthened to mean that the unread one-link transfer channel itself is
idempotent under blocking,

```text
Phi^2 = Phi,
```

then `d^2=d`.  There are two branches:

```text
q=0       (the nonmixing identity channel),
q=8/9     (the primitive fully depolarizing channel).
```

After retaining primitive mixing, this gives the rank-one relation

```text
p(1-theta)=8/9,
8/9 <= p <= 1,
theta = 1 - 8/(9p).
```

On this curve all nine Weyl actions have weight `1/9`.  Four exact curve
controls gave a maximum idempotence residual of `1.444e-16`.

This is not yet a derivation from the existing archive functor.  The proven
"fixed `M9` archive" means a fixed finite coefficient/archive space under
composition; it does not mean that every reduced transfer channel is
idempotent.  Projective iid gluing likewise composes channels but does not set
`Phi^2=Phi`.  Treating idempotence as implied would therefore smuggle in a new
scale-invariance axiom.

## Interpretation

The coherent archive sharpens the model, but does not choose its constants.
It proves an identifiability statement:

```text
public causet + marks       sees p and theta separately,
unread coherent M9 archive sees only p(1-theta).
```

The reason is structural, not numerical: the hidden Weyl dynamics cannot tell
"no link" from "a zero-decorated link" because both apply the identity.  Thus
no condition expressed only in the unread archive channel can supply two
independent selector equations.

The optional idempotence condition can select one combination, and selects the
uniform/depolarizing value in a natural way, but one parameter remains.  A
second genuine selector must involve the public growth record--or another
observable that distinguishes absence from a zero decoration--and must come
with a canonical coarse-graining rule rather than an arbitrary blocking
choice.

## Reproduction

```text
python working/marked_m9_archive_selector.py
```

Machine-readable output is in `working/marked_m9_archive_selector.json`.
