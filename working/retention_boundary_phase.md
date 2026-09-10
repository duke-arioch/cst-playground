# Retention boundary phase: Kc and Ki survive all depths

## Outcome

Both unresolved retention cylinders have positive all-depth central support.
A four-class, zero-stamp boundary phase gives

```text
P(S,Kc)       = (rho-1)/rho^2 = 0.2333517917...,
P(S,T,T,Ki)   = (rho-1)/rho^4 = 0.0321139371...,
```

for either fixed choice of the displayed ordered actions. Here
`rho=2.6956207696...` is the largest real root of
`rho^3-4 rho^2+5 rho-4=0`.

Thus the decreasing finite entrance envelopes approach positive values
rather than zero. Together with the fusion boundary phase, we now have
positive projective support for representative cylinders of all five
primitive types T, S, Kc, Ki and F.

This is not strict full support. The retention phase assigns zero to fusion
and capacity-crossing splits; the fusion phase need not cover every other
context. A mixture covers these named witnesses, not every finite history.
No boundary state or support restriction is adopted.

The [certificate](support_retention_boundary_phase_gate.json) passes ten
checks. The global zero-extension has an analytic monotonicity argument below;
its finite census is a control, not the proof.

## Four active classes

Consider the zero-stamp states with diagnostic capacity `C<=2`:

- O: one carrier;
- C: two co-located carriers;
- P: two carriers at comparable owners;
- I: two carriers at incomparable owners.

Retain only successors in these four classes. With unit primitive weights,
the exact multiplicity matrix in order O,C,P,I is

```text
M = [[1,1,0,0],
     [0,1,2,0],
     [0,0,1,1],
     [0,1,0,2]].
```

Its typed rows are:

```text
O: T -> O;       S -> C
C: Kc -> C;      two T -> P
P: one T -> P;   one T -> I
I: Ki -> C;      two T -> I.
```

Six split actions and one fusion action leave this support. Their primitive
weights remain positive, but their successor profile is zero, so their
induced occurrence probability is zero in this phase.

The positive right eigenprofile is

```text
phi(O) = 1,
phi(C) = rho-1,
phi(P) = (rho-1)^2/2,
phi(I) = (rho-1)^3/2,
M phi  = rho phi.
```

Substitution gives the cubic above. Therefore
`H_n(x)=rho^(-n) phi(x)` supplies normalized, projectively consistent forward
probabilities on this support.

## Why this is a boundary phase, not a cap

Extend phi by zero to every other active stamped state. The extension solves
the eigen-equation on the full graph:

1. T/K preserve C and stamps.
2. S never decreases C.
3. F never decreases C and turns zero-stamp inputs into a positive stamp.
4. Therefore no state outside the four-class sector transitions back into it.

For an outside state, phi and all successor contributions are zero. For an
inside state, the equation reduces to M because each exiting successor has
zero phi. No enabled action was removed; the boundary state selects zero
support on the exits.

Operationally this resembles a two-carrier cap within the phase, but no such
cap has been installed as a law. The script checks the zero-extended equation
on all 35,709 ordered-history states through five births; the maximum residual
is `4.45*10^-15`. Monotonicity gives the all-depth closure.

## Exact cylinder probabilities

For an action x to y,
`p(a|x)=phi(y)/(rho phi(x))`. For source S followed by Kc,

```text
p(S)=(rho-1)/rho,
p(Kc)=1/rho,
p(S,Kc)=(rho-1)/rho^2.
```

For a specified split, first-child T, second-child T, then Ki sequence,
the product is `(rho-1)/rho^4`. Individual T actions are retained; quotient
multiplicities are not mistaken for one action. Reversing their independent
order gives the second cylinder with equal probability.

The depth-seven entrance envelopes were `8/33=0.242424...` for Kc and
`3/79=0.0379747...` for Ki, both above the exact infinite values. Their
decline therefore did not establish transience.

## Programme consequence

| Phase | T | S | Kc | Ki | F |
|---|---:|---:|---:|---:|---:|
| Zero-stamp retention | positive | positive at O | positive | positive | zero |
| Fusion comb | in defining prefix | positive tail | unclassified | unclassified | positive |

A nontrivial convex mixture makes the five **named representative cylinders**
positive. This proves more than finite-horizon feasibility, but it does not
cover each operation at every stamped owner context.

Strict full support is an infinite family of cylinder conditions. The next
target is a covering theorem:

> Does every finite active-history cylinder admit at least one projective
> central boundary extension?

If yes, enumerate the countable cylinders, select one supporting measure per
cylinder, and mix them with positive summable coefficients. The result would
be normalized, central and full-support. If one cylinder is nonextendible,
the active interface cannot meet the desired positivity.

This should be attacked with a general tail construction and obstruction
criterion, not one cylinder at a time. Spectator covariance comes afterward:
mixtures can introduce correlations, so it cannot be assumed to survive.

## Premortem

| Check | Status | Note |
|---|---|---|
| Analytic first | CLEAN | The four-row eigenproblem supplies exact all-depth measures. |
| Observable | CLEAN | Specified ordered cylinders retain action multiplicity. |
| Assumptions | FLAG for adoption | Unit weights and zero support outside the phase are boundary choices. |
| Algorithm artifact | CLEAN for existence | Full-graph extension follows from the monotone. |
| Scale | CLEAN | Probabilities are all-depth constants, not fitted limits. |
| Alternative explanation | CLEAN | Finite decay was convergence toward this phase. |
| Falsifier | CLEAN | An outside-to-support transition or failed eigen-equation breaks the result. |

The flag prevents treating this phase as fundamental or unique; it does not
undermine the conditional existence result.

## Reproduction

Run `python working/support_retention_boundary_phase_gate.py`.
[Script](support_retention_boundary_phase_gate.py),
[certificate](support_retention_boundary_phase_gate.json).
The certificate checks upstream entrance and spectral results. It does not
test nonunit weights, coherent quantum boundaries, spectators or geometry.

## Follow-up: full archive closes existence

[Full-archive cylinder extension](full_archive_cylinder_extension_theorem.md)
proves that every finite cylinder extends to a central boundary measure once
H is allowed to distinguish the native full append-only causal state. A
common-future cap followed by a universal transport chain fixes the endpoint
multiplicity; a countable positive mixture gives strict full support. This
does not solve the stronger active-only compression or Bell/spectator
locality, and the mixture is not adopted.
