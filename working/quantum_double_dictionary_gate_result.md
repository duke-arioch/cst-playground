# Quantum-double dictionary gate

## Verdict

The other chat recognized a real structure, but its strongest wording is one
step premature.

We have now certified a **quantum-double-shaped kinematic skeleton**.  We have
not yet proved that one unique Drinfeld center is the physical category of the
CST model.

The reason is informative: two nested quantum-double dictionaries pass
different parts of the data exactly.

## Dictionary A: the public Weyl algebra and `D(Z3)`

Write the nine public labels as

```text
g=(f,p) in Z3 x Z3.
```

They have the correct sector count for the untwisted quantum double of `Z3`:

```text
|D(Z3)| = 3^2 = 9.
```

For canonical charge-flux exchange phases

```text
R(g,g') = omega^(p f'),
```

the ratio between the two exchange orientations is

```text
R(g,g') / R(g',g)
  = omega^(p f' - p' f).
```

This is exactly the already certified public Weyl interchanger, across all 81
label pairs:

```text
maximum residual = 6.00e-16.
```

Thus the public label algebra is precisely the finite Heisenberg/string
operator skeleton associated with `D(Z3)`.

What is not yet derived is the ribbon twist

```text
theta_(f,p)=omega^(pf)
```

as a physical Dehn-twist observable.  The earlier central-label gate already
proved that interpreting a raw top-swap phase as topological spin would add a
new ribbon axiom.

## Dictionary B: independent public and Wilson ledgers and `D(Z3^2)`

The full construction instead has

```text
public character label g in Z3^2,
hidden Wilson holonomy h in Z3^2,
```

with all pairs independent.  Therefore

```text
number of pairs = 9 x 9 = 81,
|D(Z3^2)|       = |Z3^2|^2 = 81.
```

Using the character table already present in the CST model, the Wilson phase

```text
chi_g(h)=omega^(g.h)
```

is exactly the candidate untwisted-double spin formula for sector `(h,g)`.
The formula residual over all 81 pairs is zero, and separate addition of the
two ledgers has the pointed fusion law.

But a Wilson transport phase is not automatically a topological spin.  That
upgrade requires a cylinder/ribbon theorem identifying the transport with an
actual Dehn twist.  The full mutual braiding matrix has likewise not yet been
measured from causet cylinders.

## Exact modular controls

The complete analytic modular data were generated for both candidates.

| Candidate | sectors | twist multiplicities `(1,omega,omega^2)` | modular identities |
|---|---:|---:|---:|
| `D(Z3)` | 9 | `(5,2,2)` | pass |
| `D(Z3^2)` | 81 | `(33,24,24)` | pass |

For both, the following pass to roundoff:

```text
S=S^T,
S S^dagger=I,
S^2=C,
(ST)^3=C,
T^3=I,
pointed Verlinde/fusion character identity.
```

Worst residuals are `1.26e-15` for `D(Z3)` and `2.34e-15` for
`D(Z3^2)`.

These are exact pointed-center data, equivalent to the expected TV torus
dimensions.  The project's existing triangulated pointed-TV engines use XOR
and unoriented exponent-two labels, so they were not incorrectly reused for
oriented `Z3`.  An oriented triangulation implementation remains a possible
independent check, but it cannot decide the missing physical dictionary by
sector count alone.

## Where the compensator sits

The causal symmetry-selected character carrier has three values, and the
Wilson quotient has three flux values.  Its effective phase space therefore
has

```text
3 x 3 = 9
```

values—the size of `D(Z3)`.  This explains why the compensator looks like a
dyonic read.  It sees a `D(Z3)`-sized quotient of the full 81-pair ledger while
leaving the orthogonal holonomy component unread.

This is not automatically a braided subcategory or anyon condensation.  Such
a statement requires an explicit braided functor or condensation algebra.

## What is certified

```text
public Weyl algebra ↔ D(Z3) R-ratio skeleton             YES
full (public,Wilson) ledger ↔ D(Z3^2) label skeleton     YES
Wilson evaluation ↔ candidate double phase formula       YES
compensator as a D(Z3)-sized quotient                     YES
one uniquely selected quantum double                      NO
physical modular S from CST cylinders                     NO
physical ribbon T from a CST Dehn twist                   NO
full Drinfeld-center equivalence                           NOT YET
```

Thus “quantum-double kinematics” is justified.  “The causet theory has derived
the quantum double” is not yet justified.

## Premortem

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Both modular candidates and every available phase identity are exact finite calculations. |
| Observable well-defined | FLAG | Candidate `S,T` exist mathematically but are not yet both realized as CST cylinder observables. |
| Smuggled assumptions | FLAG | Calling `chi_g(h)` topological spin requires a ribbon identification. |
| Physical vs algorithmic | CLEAN | No sampling or triangulation convention enters the dictionary. |
| Effect size | CLEAN | All matches and missing maps are exact. |
| Simplest alternative | FLAG | A finite Heisenberg/Wilson algebra explains the current formulas without a full center. |
| Falsifiability | CLEAN | A CST-derived `S` or `T` disagreeing with these matrices rejects the identification. |

Accordingly, the claim upgrade stops here.  The next experiment remains the
twisted-propagator cylinder, but it should be treated as an independent test
of whether the candidate modular phases are realized physically—not as a
confirmation assumed in advance.

Reproduction:

```text
python working/quantum_double_dictionary_gate.py
```
