# A certified joint law with recurrent native exchange

## Outcome

**The joint feasibility problem has a positive solution.** On the supplied
Ki-only exchange support, a strictly positive occurrence law simultaneously
satisfies normalization, every disjoint-event square, and the retained charged
Ki/F balance. With the existing native CP shapes it gives an all-depth
regenerative process in which both charged decisions and carrier exchange
occur infinitely often almost surely.

This is an existence construction, not a selection of physical rates. The law
is defined exactly as the unique root of an explicit polynomial system inside
a certified rational box. It is not the floating-point approximation at the
box's center. A local three-parameter family is also certified; we have not
classified its global extent or interpreted those parameters physically.

The [fixed-hazard failure](regenerative_exchange_gate.md) remains correct.
What changed is that **all occurrence weights are now solved jointly** rather
than preserving the independent-component scheduler underneath an extra hazard.
The native operations, charge group, and core profile are unchanged.

Artifacts:

- [Support and equation construction](support_joint_regenerative_exchange_feasibility.py).
- [Exact-integer verifier](support_joint_regenerative_exchange_interval.py).
- [Self-contained numerical data and exact bounds](support_joint_regenerative_exchange_interval.json).

Nineteen checks pass. The verifier checks source hashes, regenerates the
support and equations, and verifies the contraction inequalities using integer
and rational arithmetic. Numerical optimization is used only to construct a
candidate certificate, not to accept it.

## What is supplied, and what is proved

Keep the two distinguished roles, core and spectator, with one or two carriers
in each. The previous native return support remains: singleton S, either arm T
at a co-owned pair, only the lower arm T at a comparable pair, core Ki/F at an
incomparable pair, and spectator F at an incomparable pair. Previously excluded
actions remain excluded.

The first slot in each role is the supplied exchange partner. If their owners
are incomparable, X joins them by native Ki and routes each carrier into the
other role's selected slot. It does not swap their charges, erase records, or
reset a state. The distinction between the two roles is retained, but permanent
membership of carriers in those roles is not.

The charge group remains `Z3 x Z3`. The core shapes retain
`F_Ki = 1 + M/4` and `F_F = 1 - M/2`, where `M(q,z)=g(q)g(z)`,
`g(0)=1`, and `g(q!=0)=-1/8`. All other allowed shapes, including exchange,
are the unfiltered native TP shapes. Thus scalar core weights must satisfy
`s_Ki = 2*s_F`. This is not adjusted during the search.

The additional modeling choice is that occurrence weights depend only on the
finite interface defined below. This is an allowed constructive Markov ansatz,
not a theorem that the full archive is physically irrelevant. In particular,
it is not a necessity claim about all possible growth laws.

## The finite interface is exact for this support

An interface records each role's size and the complete owner relation among its
ordered live slots: equal, ancestor, descendant, or incomparable. There are at
most four live carriers. Unlike the old 25-state product interface, this one
keeps cross-role co-ownership and comparability.

Why it closes without a depth cutoff: after any allowed append, the newborn
owner is above exactly those surviving live owners that were equal to or below
some consumed owner. All other surviving owner relations are unchanged. All
fresh outputs have the same newborn owner. These updates, the menu, and the
role routing can therefore be computed from the interface alone. The script
independently computes this update and checks it against actual native appends
on every edge of the reachable quotient.

| Support variant | Reachable interfaces | Positive edges | Native squares | Positive / zero squares |
|---|---:|---:|---:|---:|
| Ki-only exchange | 64 | 185 | 2421 | 135 / 2286 |
| Ki plus co-owned Kc exchange | 64 | 194 | 2421 | 141 / 2280 |

Neither support has a one-sided positive square. Endpoints match as actual
marked causal structures after swapping the two new birth labels; positive
paths also agree in their role assignments. **Only the Ki-only probability
law is constructed here.** The Kc variant is a support control, not a second
certified law.

The quotient is finite; the underlying event archive grows without bound.
This is not a simulation of only 64 events or an extrapolation from a fixed
number of generations.

## The simultaneous equations

There is one positive scalar unknown per supported interface action: 185 in
total. Impose all of the following together:

1. Sixty-four row sums: `sum_e s_e = 1` at each interface.
2. One hundred thirty-five positive-square equations:
   `s_a*s_(b after a) = s_b*s_(a after b)`.
3. Sixteen core-balance equations: `s_Ki = 2*s_F`.

The zero squares were already checked at support level. Active CP shapes are
unchanged under every positive disjoint append. The native maps commute on
disjoint consumed factors, including consistently named output records. The
[joint instrument normal form](joint_instrument_normal_form.md) therefore
turns a positive scalar solution with these balances into the full CP-law
solution, not merely a normalized probability table.

On the strictly positive orthant, the square equations and Ki/F balances become
linear equations in `log(s_e)` and the constant `log(2)`. Exact rational row
reduction selects 118 independent equations spanning all 151. This is used
only to remove redundant equations for the existence certificate; it neither
introduces a logarithmic physical observable nor replaces operator dynamics.

Together with the 64 row sums these give 182 equations. Three branch weights
are supplied as convenient coordinates for one example:

`p130 = 9/16`, `p166 = 3/11`, `p24 = 1/7`.

The indices refer to the deterministic edge enumeration in `system(False)`.
They are not new physical constants with a derived meaning. Their purpose is
to locate one member of a family for certification. No observable, geometry,
or desired outcome was fitted to choose them.

## Exact existence, not a residual threshold

The numerical solve found an interior candidate. Direct rational reconstruction
did not succeed, and symbolic elimination was stopped rather than treated as a
proof. Failure to reconstruct rationals does **not** prove the weights irrational.
The abandoned elimination scratch output was removed; the final proof does not
depend on it.

Let `F` denote the selected 185 polynomial equations, including the three pins.
The certificate supplies a dyadic center `x0`, a dyadic matrix `B`, and radius
`r=2^-30`. Define the Newton-like map `T(x)=x-B F(x)` on the closed infinity-norm
box centered at x0 with radius r. The matrix B need not be an exact inverse.

The verifier computes these bounds exactly:

```text
c   = ||B F(x0)||_infinity
eta = ||I - B J(x0)||_infinity
b   = ||B||_infinity
q   = eta + 4*b*r.
```

Every polynomial is linear or a difference of two quadratic monomials. Its
total absolute Hessian-coefficient sum is at most four, so throughout the box
`||J(x)-J(x0)||_infinity <= 4*r`. Consequently q bounds the Lipschitz constant
of T. The exact rational checks establish

`eta < 1`, `q < 1`, and `c + q*r < r`.

Thus T is a strict contraction mapping the box into itself. It has exactly one
fixed point there. Since `eta<1`, B is invertible, so that fixed point is a zero
of F. Every point in the box has all weights strictly between zero and one.
Positivity makes the omitted logarithmic equations exact consequences of the
selected ones. Hence the root satisfies **all** original constraints.

Approximate values below are for readability only; the JSON stores fractions
and the verifier's comparisons are exact:

| Certificate quantity | Bound |
|---|---:|
| Radius r | 9.31323e-10 |
| Center correction c | 5.34263e-14 |
| Inverse defect eta | 9.01434e-10 |
| Contraction q | 3.64927e-5 |
| Self-mapping displacement c+q*r | 8.74128e-14 |
| Every scalar weight | greater than 0.03023764 |
| Every supported physical branch probability, for any input state | greater than 0.01511882 |

For the last bound, every retained charged effect is at least one-half of the
identity. No maximally mixed preparation, state reset, or independent-input
assumption is used to obtain this uniform lower bound.

The exact coefficients are specified implicitly by an isolating box and its
polynomial equations, rather than a closed elementary formula. The rounded
center must not be used as though it obeyed the equations exactly.

## A local three-parameter family, not an isolated tuned point

The same contraction estimate gives invertibility of the full pinned Jacobian
at the root. Its first 182 rows are independent. Therefore the positive
un-pinned solution set near this root is a smooth three-dimensional family,
locally parameterized by the three pinned branch weights.

There is also an explicit conservative neighborhood: each pin may change by
at most `(r-c-q*r)/(2*b)`, about `4.75e-14`, while the same box and contraction
certificate still work. This small bound is a consequence of deliberately
using one tiny isolating box. It is not a measured physical sensitivity or an
estimate of the full allowed parameter range.

This is a local statement. There may be other components, singular solutions,
or broader parameter ranges. We have not classified all interface-Markov laws,
and still less all archive-dependent laws. These remaining freedoms must not
be silently presented as selected by the axioms.

## Recurrent exchange, without an additional simulation

The 64-state directed support graph has one closed strongly connected class,
containing all 64 interfaces. It contains 32 active core-decision edges and
25 actual exchange edges.

Every supported physical branch has the positive uniform lower bound above,
even conditional on the entire quantum/record history. From any interface,
there is a bounded-length supported path to a chosen edge in that class.
Repeated block attempts therefore have a uniform positive conditional success
probability. The probability of avoiding that edge forever is zero. Applying
this after each finite time shows that charged decisions and exchange recur
infinitely often almost surely.

This argument does not assume that the reduced geometry process is Markov once
the quantum state is forgotten. It uses the finite support and uniform lower
bound. It also does not mean each exchange transfers a nonzero amount of charge:
equal input charges can be exchanged without changing component totals.

Old charge records remain in the native maps. We have not calculated a joint
stationary state or imported the old fixed-component stationary distributions
into this exchanged process.

## Premortem and interpretation

| Check | Status | Reason |
|---|---|---|
| Analytic test first | CLEAN | Exact support and finite update audited before numerical weights |
| Observable | CLEAN | Scalar weights distinguished from state-conditioned physical probabilities |
| Assumptions | CLEAN for existence | Restricted support, roles, profile, Markov ansatz and pins explicitly supplied |
| Algorithm artifact | CLEAN | Optimizer output replaced by an exact contraction certificate |
| Scale | CLEAN | All-depth consequence of a closed quotient, not finite-depth extrapolation |
| Simpler explanation | CLEAN | Joint scheduling resolves the previous defect; no new charge mechanism invoked |
| Falsifier | CLEAN | A failed integer inequality, unsupported square, changed shape or invalid quotient defeats certification |

Zero-preconditioner and undersized-box controls fail the required contraction
tests as expected. Earlier source certificates are hash-checked, and the native
gauge/column audit is rerun. This is not a new independent line-by-line audit
of every upstream module or of the earlier general normal-form theorem.

What this adds is a conditional, mutually coupled regenerative benchmark:
the core can repeatedly receive carriers from the spectator without violating
the inherited charge, record, normalization or independent-order contracts.
It is not a derivation of the chosen decorations, an observer trigger, universal
pairing, a selected growth law, geometry interference, a continuum limit or QG.
The live carrier bound remains four; unbounded archive growth does not establish
an emergent spatial universe.

The useful next target is to understand the **three remaining scheduling
freedoms** and seek a compact characterization of this family. We should not
add generations or new ingredients before understanding what has just become
compatible. In particular, whether any freedom is operationally redundant
must be tested, not inferred from calling it a clock parameter.

## Reproduction

From the project root:

```text
python working/support_joint_regenerative_exchange_interval.py
```

This verifies the saved certificate without an optimizer or a file rewrite.
NumPy is used with arbitrary-precision object integers in the matrix checks;
SymPy performs exact rational row reduction. Optional `--build` regenerates
the numerical center and certificate; it is not needed to verify the result.
The baseline regenerative and fixed-hazard test files are unchanged.
