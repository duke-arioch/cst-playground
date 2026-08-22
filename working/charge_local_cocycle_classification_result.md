# Local charge-cocycle classification

## Question

Is there a genuinely new positive scalar factor `f(q,phi)`—depending on the
old parent charge and its new edge mark—that preserves covariance and fine
sewing?

For incomparable updates, path covariance requires

```text
x(q,phi)+x(q+phi,psi)
=x(q,psi)+x(q+psi,phi),       x=log f.
```

## Exact classification

The 729 sewing squares were solved exactly after quotienting the 81 ordered
`(q,phi)` pairs into the six `GL(2,3)` orbits. The integer system has rank three
and nullity three. Its entire solution is

```text
log f(q,phi)
 = a
 + b 1[phi != 0]
 + c (1[q+phi != 0] - 1[q != 0]).
```

- `a` is a constant edge factor absorbed into geometry/star normalization.
- `b` is exactly the iid nonzero-edge modulus ruled out by the preceding gate.
- `c` is the coboundary `log F(q+phi)-log F(q)`.

After fixing `f(q,0)=1`, only the edge modulus and coboundary remain. Therefore
there is **no additional positive scalar charge-sensitive bulk direction**.

## Check against the implemented amplitude

Across 15,069 raw birth events through stage three, the existing `gamma`
factor obeys

```text
A_charge(event)=P(charges_after)/P(charges_before),
P=product_v exp(-gamma 1[q_v != 0])
```

with maximum residual `9.61e-16`. It is exactly the classified coboundary and
telescopes to a terminal charge potential. Varying `gamma` is therefore a
boundary/state reweighting, not new bulk dynamics.

## Consequence

The scalar local branch is exhausted:

```text
positive scalar geometry weights        fail full stationarity
iid scalar charge edge factor           analytically fails
parent-charge scalar factor             edge factor + coboundary only
existing gamma dependence               terminal-state coboundary
new scalar charge-sensitive bulk law    absent.
```

The next genuine dynamical possibility must be non-scalar: a matrix-valued or
CP retained-record update whose coherently transported local register belongs
to the event read. The alternative is to embrace the coboundary explicitly as
a cosmological state/boundary-selection principle rather than calling it bulk
dynamics.

