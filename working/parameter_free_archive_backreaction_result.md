# Parameter-free archive backreaction gate

## Verdict

The forced `k=+/-1` cocycle produces a canonical new decoration, but it does
**not** produce weight backreaction or a nontrivial critical fixed point.

The parameter-free completion is the order-27 Heisenberg central extension.
It is associative, Bell-local and becomes fully populated under blocking.
However, a unit phase cannot change a Born probability, and retaining every
output of a coherent order interferometer leaves the complete CP instrument
unchanged. The original tetrahedral RG therefore remains exactly the same.

## Premortem

| Check | Status | Resolution |
|---|---|---|
| Analytical test first | CLEAN | Phase invisibility and complete-port cancellation were tested before interpreting the group flow. |
| Observable well-defined | CLEAN | The central element belongs to the cocycle extension; section changes merely relabel it. |
| Smuggled assumptions | CLEAN | No potential, coupling strength or discarded port was introduced. |
| Physical vs algorithmic | CLEAN | Associativity and all four-leaf bracketings were checked. |
| Effect size | CLEAN | Central mass and total variation were followed through 512 events. |
| Simplest alternative | CLEAN | Uniform finite-group random-walk mixing is used as the null interpretation. |
| Falsifiability | CLEAN | Any marginal change, associator defect or spectator dependence would have changed the verdict. |

## The canonical Heisenberg decoration

For a Weyl/archive label `g=(f,p)` and central coordinate `z in Z3`, define

```text
(g,z)(h,w) = (g+h, z+w+p_g f_h).
```

This is the central extension determined by the already selected cocycle

```text
sigma(g,h)=omega^(p_g f_h).
```

The complete finite audit gives exact zero for the identity, inverse,
associator, all five four-leaf bracketings and the central-commutator formula.
The commutator is

```text
[(g,z),(h,w)] = (0, p_g f_h-p_h f_g),
```

so the group is nonabelian whenever the alternating archive pairing is
nonzero. This is the same exponent-three Heisenberg group of order 27 that
previously appeared as the fusion ring behind the neutral Lagrangian boundary
sector. The finite archive now derives it directly from growth composition.

## Why a phase cannot modify growth weights

For any path amplitude `A` and cocycle phase `r`,

```text
|r A|^2 = |A|^2.
```

More generally, combine two path operators into both balanced coherent ports,

```text
L_+ = (A+rB)/sqrt(2),
L_- = (A-rB)/sqrt(2).
```

Then operator Parseval gives

```text
L_+*L_+ + L_-*L_- = A*A+B*B,

Phi_(L_+) + Phi_(L_-) = Phi_A+Phi_B.
```

The numerical controls give

```text
single-phase probability residual       1.07e-14
complete-port effect residual            7.11e-15
complete-port channel residual           5.34e-15.
```

Thus phase-only coupling is Born-invisible, while a complete interferometer is
only a refinement of the same instrument. To change growth weights one must
discard or postselect a port, or supply an additional positive read. Either is
new physical data and cannot be attributed to the cocycle alone.

## Probability flow on the extension

Embed the representative generic Weyl archive distribution in the zero-center
slice and repeatedly convolve using the Heisenberg product. The distribution
fills the central sectors and approaches the uniform interior point:

```text
events                                    1           512
TV distance to uniform H27             0.834905     4.85e-14
nonzero-center mass                     0            0.666667.
```

The uniform `H27` distribution is fixed exactly. At every depth the marginal
on the original nine Weyl labels agrees with ordinary Weyl convolution; the
worst residual is `5.39e-15`.

This is an interior fixed point of the enlarged *record distribution*, but it
is ordinary aperiodic random-walk mixing on a finite group. It is neither an
interacting critical point nor a modification of the effect RG.

## Bell locality

The Heisenberg update acts only on the two archive labels in the newborn
event's register-aware read. An arbitrary correlated spectator distribution
was carried identically through the local transition. Its marginal changed by
only

```text
5.55e-17.
```

Hence the new central decoration respects the corrected Bell rule, but this
does not rescue weight backreaction.

## What this teaches us

The discrete and continuous problems are now sharply separated:

- conservation, causal composition and coherence derive the nonabelian
  Heisenberg archive kinematics;
- they do not derive a positive functional that converts its phase into a
  growth preference;
- full Weyl invariance cannot provide one: by irreducibility and Schur's
  lemma, an invariant local density is proportional to the identity and has
  no selecting power;
- therefore the missing object must be geometry-conditioned positive data,
  such as a boundary density/metric or local action derived independently
  from causal incidence.

This is not a failure of the decorated-CST escape. It says exactly where its
dynamics begins: the conservation law and archive determine the lawful state
space and connection, while a geometry-dependent positive state is required
to choose transition strengths.

## Recommended next gate

Do not add another scalar coupling. Instead classify the smallest
register-local, `S3`-covariant family of positive boundary densities indexed by
the intrinsic newborn incidence geometry. The gate should ask whether
normalization, gluing and Bell factorization determine that family uniquely.
If they again leave a modulus, the honest conclusion is that CST plus the
present conservation law determines quantum kinematics but not its action.

## Reproduction

```text
python working/parameter_free_archive_backreaction.py
```

Machine-readable output is in `parameter_free_archive_backreaction.json`.
