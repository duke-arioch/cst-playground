# Minimal joint-covariant coherent carrier theorem

## Verdict

For the full `F3^2` holonomy of the four-branch `K_(2,4)` carrier, the minimum
proper faithful character carrier covariant projectively under

```text
GL(2,3)_decoration x S4_branches
```

has exactly **24 states**. Its invariant operator algebra is Abelian with five
sectors, so every invariant positive-square-root instrument satisfies strict
independent-branch refoliation automatically.

This intrinsic minimum does not extend the earlier 16-state `C x C` tensor
frame. The minimum covariant carrier that preserves a projective copy of that
whole frame has **241 states**. The two answers solve different problems and
must not be conflated.

> **Subsequent D56/C59 resolution.** The 24-state carrier does preserve the
> old *local* theta-qutrit observable algebra.  Section-free Haar restriction
> gives eight `GL(2,3)`-covariant copies of `M3` on every theta chart, and two
> overlapping charts sew into four projective-axis `M6` sectors.  It does not
> contain the old global `M4` character simplex.  Thus 241 is required only
> for literal old-frame continuity, not for operational local-observer
> continuity.  See `intrinsic_carrier_theta_descent_theorem.md`.

## Joint character module

The holonomy-dual character space is

```text
V = F3^2 tensor F3^3,
dim_F3 V = 6.
```

An element can be written as a `2 x 3` matrix. Internal `GL(2,3)` changes its
two decoration rows; causal `S4` acts through the established three-cycle
representation on its columns. The two actions commute and give a faithful
joint group of order

```text
48 x 24 = 1,152.
```

The action has seven exact orbits on the 729 characters:

| matrix rank | orbit sizes |
|---:|---:|
| 0 | 1 |
| 1 | 24, 32, 48 |
| 2 | 144, 192, 288 |

Every nonzero orbit linearly spans all six dimensions. Hence `V` is
irreducible as a joint finite-field module.

## Why projective covariance does not lower the answer

Let `S` be a proper faithful character set satisfying

```text
gS = S+t_g
```

for every joint symmetry `g`. Its translation stabilizer

```text
T={v:S+v=S}
```

is a joint invariant subspace. Irreducibility makes `T` either zero or all of
`V`; because `S` is proper, `T=0`. Consequently every `t_g` is unique and the
family `g -> t_g` is a group one-cocycle.

The exact generator-and-relation calculation over `F3` gives

```text
dim Z^1 = 6,
dim B^1 = 6,
dim H^1(GL(2,3)xS4,V) = 0.                   (1)
```

Thus the cocycle is a coboundary: one common translation converts `S` into a
literally invariant character set. Every proper projectively covariant
carrier is therefore a union of the seven linear orbits above.

The smallest nonzero orbit has size 24 and already has affine rank six. This
proves the exact minimum.

## Structure of the 24-state carrier

Every character in the minimum orbit is a rank-one `2 x 3` matrix. It can be
understood as

```text
nonzero F3^2 decoration covector
    tensor
one of three S4-related branch-pairing directions,
```

modulo the ordinary inverse rescaling of the two rank-one factors. The three
causal directions are the three pairings of four branches. Joint symmetry
acts transitively on the resulting 24 weights.

The permutation commutant has five orbitals. All five orbital matrices commute,
so

```text
End_(GL2 x S4)(C^24) = center,
dimension = 5.
```

Its five irreducible sectors occur with multiplicity one and have ranks

```text
1, 2, 3, 6, 12.                                (2)
```

The multiplicity obstruction found on the frame-relative `M4 tensor M4`
candidate has disappeared. It was a feature of that coordinate split, not of
the minimum intrinsic carrier.

## Canonical coherent phase frame

Let the carrier weights be `w_1,...,w_24` and let

```text
|s> = 24^(-1/2) sum_i |w_i>.
```

For each of the 729 holonomies `h in V*`, define

```text
|psi_h> = diag(omega^(<w_i,h>)) |s>,
E_h = (24/729)|psi_h><psi_h|.
```

Distinct characters give the exact tight-frame identity

```text
sum_h E_h = I_24.
```

The joint symmetry partitions the holonomies, and therefore the effects, into
seven orbits of sizes

```text
1, 24, 32, 48, 144, 192, 288.
```

Their orbit sums linearly span four dimensions but generate the complete
five-dimensional algebra under products. Since that algebra is Abelian, all
orbit effects and all their positive square roots commute. Two incomparable
geometry decisions interrogating this same coherent archive therefore close
their strict outcome-resolved CP/refoliation square without any additional
central projection.

The five sector-conditioned orbit distributions are distinct. Their maximum
exact total variation is

```text
64/81.                                           (3)
```

Thus the intrinsic coherent read is informative and permits substantial
state-to-geometry response. Equations (1)--(3), however, select no classical
postprocessing from the seven holonomy orbits to the seven append orbits.
Refoliation is automatic for every such invariant effect family precisely
because the commutant is Abelian.

The uniform phase frame is consequently recorded as a conditional instrument
on a derived carrier, not as a derived growth law or state.

## Continuity with the old phase-frame route

The earlier scalar character simplex was

```text
C={(1,1,1),(0,1,1),(0,0,1),(0,0,0)}.
```

C57 used the 16-character set `C x C`. No projective translate of that set is
contained in the 24-state orbit; the largest intersection is only three
characters. The intrinsic minimum is therefore a replacement, not a symmetry
completion of the old tensor observer.

To preserve the entire old frame, take its orbit saturation under the joint
group. It meets exactly the character orbits of sizes

```text
1, 48, 192,
```

and hence has dimension

```text
1+48+192 = 241.                                  (4)
```

Exhausting all 729 common projective translations cannot lower (4); exactly
four translations attain it. Therefore 241 is the exact minimum covariant
**extension** of `C x C`.

Before D56/C59, the exact carrier comparison left the continuity fork:

```text
24 states
    minimum intrinsic carrier;
    discards the special old tensor frame.

241 states
    minimum covariant frame-preserving carrier;
    retains the earlier phase-frame construction at substantial cost.
```

D56/C59 now narrow that fork.  The 24-state carrier canonically retains the
useful local scalar phase-frame phenomenology as eight covariant qutrit
sectors, despite lacking the old global `M4` scaffold.  The 241-state branch
therefore remains necessary only if literal carrier inclusion—not local
readable-algebra continuity—is imposed as an additional requirement.

## Programme status

The representation result is recorded as `D55 derived_contract`:

> Faithful projective internal/causal covariance fixes the minimum proper
> full-core character capacity at 24 and makes its invariant algebra
> multiplicity-free and Abelian.

The uniform holonomy phase instrument is recorded separately as
`C58 conditional_extension`. It is positive, normalized, covariant,
informative, and strictly refoliating, but its use as a geometry read and every
postprocessing probability remain law choices.

The 241-dimensional frame-preserving carrier is an exact alternative
classification, not an adopted model component.

## Premortem and certificate

All seven premortem checks are clean. The gate keeps intrinsic minimization and
frame-preserving extension separate, treats automatic refoliation as ordinary
commutant Abelianity, and gives explicit falsifiers.

`support_minimal_joint_covariant_coherent_carrier_gate.py` exhausts all 1,152
joint actions, all 729 characters, all 729 translates of `C x C`, the exact
finite-field cocycle constraints, every carrier orbital, all seven phase
orbits, the five sector projectors, and their rational probability
distributions.
