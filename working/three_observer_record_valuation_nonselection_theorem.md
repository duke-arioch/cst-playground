# Three-observer record-valuation nonselection theorem

## Setup

Let

```text
X = {T subset {0,...,5} : |T|=4}
```

and let three spacelike observer-events publish the commuting membership
records

```text
m_i(T)=1[i in T],  i=0,1,2.
```

The common-future event has access to the commutative record algebra generated
by whichever publications occurred. D66/C66 proposed an active term
`A=delta R`; the two-observer cell identified `R` simultaneously with log
algebra dimension and with the number of independent binary generators.

## D67: exact atom census

Every one-record partition of `X` has two nonempty atoms. Every two-record
partition has all four Boolean atoms. The three-record partition has exactly

```text
001,010,011,100,101,110,111,
```

and no `000` atom. Indeed, a four-element support cannot avoid all three
queried anchors because only three unqueried anchors remain. Thus the atom
counts are

```text
1,2,4,7                                                (1)
```

for zero through three distinct records.

Consequently two intrinsic continuations that agreed on every earlier gate
separate at the first non-Boolean context:

```text
R_H(A)   = log2(number of atoms of A),
R_gen(A) = minimum number of binary questions separating the atoms,

R_H(A_012)   = log2(7),
R_gen(A_012) = 3.                                     (2)
```

Their exact separation is

```text
kappa = 3-log2(7) = 0.192645077942... .               (3)
```

For the inclusion-exclusion cube, `R_H` has defect `-kappa`, whereas `R_gen`
has zero defect. The former detects the forbidden joint atom; the latter
counts the binary questions needed to distinguish the seven surviving atoms.

## Composition does not select

For either endpoint valuation define the incremental drive by

```text
dR(A -> A join B) = R(A join B)-R(A).                 (4)
```

Equation (4) is an exact coboundary. It telescopes along every publication
order, assigns zero increment to duplicate joins, and depends only on the
endpoint accessible algebra. On the actual three-observer causet cube all six
observer orders reach the same named causal relation; every observer is
spacelike to the other two and lies below the common-future event. All 30,240
tested `S6` transports preserve the atom census.

More strongly, on this symmetric cube every endpoint value

```text
2 <= R(A_012) <= 3                                    (5)
```

is monotone, subadditive, agrees with the established zero-, one-, and
two-record values, and yields a flat coboundary through (4). Hence the existing
contracts do not select (2), nor any other point of (5).

## Optional-publication response

For three distinct publication hazards `p0,p1,p2`, the two witnesses predict

```text
E[R_H]   = p0+p1+p2-kappa p0 p1 p2,
E[R_gen] = p0+p1+p2.                                 (6)
```

At `delta=1/12` and full publication, a neutral base propensity `1/2` becomes

```text
1/2 + log2(7)/12 = 0.733946243505...,
1/2 + 3/12       = 0.75.                             (7)
```

Both admit a pure completion when the support and geometry outcome are
retained. Equation (7) is an operational distinction between the candidate
laws, not a prediction of the current programme.

## Correction to C66

The literal C66 formula `log2(number of nonempty atoms)` extends consistently
and should be called **accessible Hartley capacity**. Beyond Boolean cells it
is not the integer number of independent binary generators. That broader
identification is withdrawn.

C67 is therefore a conditional family: choose an intrinsic valuation of the
accessible record algebra and then choose whether and how geometry couples to
it. Neither composition, covariance, durable-record idempotence, nor the
two-observer data chooses Hartley capacity over generator count, or selects
`delta` and its sign.

## Consequence

The observer-induction picture survives, but in a narrower form:

```text
information refinement             -> D65 martingale;
accessible-algebra endpoint change -> possible exact active coboundary;
choice of algebra valuation         -> new law data;
sampling append relations           -> accumulated causal geometry.
```

Thus the programme has located a possible interface for dynamical induction,
not derived its constitutive law. The next useful discriminator must add a
principle that distinguishes capacity from presentation—for example product
composition, operational distinguishability, or a state-weighted information
law—and test it across nonisomorphic record algebras rather than merely adding
more observers to the same symmetric carrier.

The executable certificate is
`support_three_observer_record_valuation_composition_gate.py`; all eighteen
registered tests pass.
