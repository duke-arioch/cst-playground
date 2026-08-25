# Finite audit: closed-sector regional-operator obstruction

## Decision

The exact finite audit passes every representative group and cover size. A one-region public-register transition preserves the closed sector only when it is diagonal.  Its canonical two-region dressing always preserves closure, but distinct compensator choices agree only on the diagonal part.  The complete marked family is exactly permutation covariant.

| group | regions | closed states | undressed closure | dressed closure | partner agreement | covariance failures/checks | pass |
|---|---:|---:|---:|---:|---:|---:|---:|
| Z2 | 3 | 4 | 0.500000 | 1.000000 | 0.500000 | 0/48 | True |
| Z2 | 4 | 8 | 0.500000 | 1.000000 | 0.500000 | 0/384 | True |
| Z2 | 5 | 16 | 0.500000 | 1.000000 | 0.500000 | 0/3840 | True |
| Z3 | 3 | 9 | 0.333333 | 1.000000 | 0.333333 | 0/162 | True |
| Z3 | 4 | 27 | 0.333333 | 1.000000 | 0.333333 | 0/1944 | True |
| Z3 | 5 | 81 | 0.333333 | 1.000000 | 0.333333 | 0/29160 | True |
| Z4 | 3 | 16 | 0.250000 | 1.000000 | 0.250000 | 0/384 | True |
| Z4 | 4 | 64 | 0.250000 | 1.000000 | 0.250000 | 0/6144 | True |
| Z4 | 5 | 256 | 0.250000 | 1.000000 | 0.250000 | 0/122880 | True |
| Z2xZ2 | 3 | 16 | 0.250000 | 1.000000 | 0.250000 | 0/384 | True |
| Z2xZ2 | 4 | 64 | 0.250000 | 1.000000 | 0.250000 | 0/6144 | True |
| Z2xZ2 | 5 | 256 | 0.250000 | 1.000000 | 0.250000 | 0/122880 | True |
| F3^2 | 3 | 81 | 0.111111 | 1.000000 | 0.111111 | 0/4374 | True |
| F3^2 | 4 | 729 | 0.111111 | 1.000000 | 0.111111 | 0/157464 | True |
| F3^2 | 5 | 6561 | 0.111111 | 1.000000 | 0.111111 | 0/7085880 | True |

For every row, the exact fractions are `1/|K|`, `1`, and `1/|K|`. Thus every off-diagonal public transition leaks when undressed and distinguishes the compensator when dressed.

## Positive translation-invariant control

The local effect `E=|+><+|` was dressed on each pair and represented as a full matrix on the closed three-region sector.  Every dressing and equal average is a positive contraction.  The dressings remain partner dependent, but the symmetric averages commute in this control.

| group | dimension | partner norm gap | average spectral interval | max commutator | pass |
|---|---:|---:|---:|---:|---:|
| Z2 | 4 | 1 | [-2.15e-16, 1] | 0 | True |
| Z3 | 9 | 1 | [-1.47e-16, 1] | 3.93e-17 | True |
| Z4 | 16 | 1 | [-1.82e-16, 1] | 0 | True |
| Z2xZ2 | 16 | 1 | [-2.35e-16, 1] | 0 | True |
| F3^2 | 81 | 1 | [-8.12e-16, 1] | 0 | True |

This control prevents an overclaim: closure and compensator dependence are universal, while noncommutativity of averaged regional reads depends on the local effect.  The previously audited Hesse effect supplies a noncommuting example (`0.066396` probe commutator), not a universal corollary.

## Scope

The enumeration is evidence and regression protection; the theorem is analytic.  It applies to arbitrary finite abelian `K`, any `m>=3`, and an arbitrary finite private fiber.  It classifies undressed one-region operators and canonical one-compensator dressings.  It does not exclude general collective operators on the closed sector.

Overall gate: **PASS**.
