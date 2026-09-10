# Two-observer geometry-induction trilemma

## Setup

Let

```text
X = {T subset {0,...,5} : |T|=4}
```

with the uniform state `Omega(T)=1/15`. Two distinct anchors `j,k` define
commuting binary records

```text
m_j(T)=1[j in T],    m_k(T)=1[k in T].
```

Spacelike observer-events publish either record with independent occurrence
hazards. A common-future event uses the records available in its causal past
to choose between two genuine causal geometries, represented by the relation
`y<g` being absent or present.

## Theorem

### A. Exact overlap law

For distinct `j,k`, the four joint record fibers have cardinalities

```text
(m_j,m_k) = 00,01,10,11
cardinality =  1, 4, 4, 6.
```

Hence, with `r=E[m_j]=2/3`, the centered membership variable obeys

```text
E[m_k-r | m_j] = -(1/5)(m_j-r).                 (1)
```

This is the first nontrivial eigenvalue of the two-coordinate conditional
expectation on the fixed-cardinality support orbit.

### B. Additive martingale renormalization

Let the one-record geometry propensity be

```text
Q1(m)=q_bar+beta_1(m-r)
```

and the symmetric two-record propensity be

```text
Q2(m,n)=q_bar+beta_2[(m-r)+(n-r)].
```

Requiring either one-record view of `Q2` to equal `Q1` under `Omega` forces

```text
beta_2 = beta_1/(1-1/5) = (5/4) beta_1.         (2)
```

Thus a stage-independent reuse of the same additive coefficient fails unless
`beta_1=0`. For the certificate values `q_bar=1/2`, `beta_1=1/4`, the failed
unrenormalized residual is exactly `1/30`, while (2) gives

```text
Q1(0)=1/3,      Q1(1)=7/12,
Q2(00)=1/12,    Q2(01)=Q2(10)=19/48,    Q2(11)=17/24.
```

### C. Nonuniqueness of the positive lift

The additive solution is not selected by marginal consistency. Write the
general exchange-symmetric lift as

```text
Q2(01)=Q2(10)=x.
```

The two marginal equations determine

```text
Q2(11)=[5Q1(1)-2x]/3,
Q2(00)=5Q1(0)-4x.
```

For the displayed `Q1`, positivity is equivalent to

```text
1/6 <= x <= 5/12.                               (3)
```

The lift therefore retains one continuous parameter.

### D. Universal projectivity scalarizes

Suppose instead that the two marginal identities must hold for every input
probability measure on `X`, using one state-independent pair `Q1,Q2`.
Measures concentrated on individual supports force

```text
Q2(b,c)=Q1(b)=Q1(c)
```

on every occurring pattern. Since `01` and `10` both occur,

```text
Q1(0)=Q1(1).
```

Therefore every universally projective classical response is scalar and
record blind.

### E. Martingale induction does not change the unread growth law

For a fixed reference `Omega`, any tower satisfying the conditional-
expectation identities is a martingale. Optional observation merely determines
which conditional propensity is available. Averaging over every observer
occurrence and outcome returns

```text
E[Q_available]=E[Q_fine]=q_bar.                 (4)
```

Thus informational induction changes conditional realized-branch
probabilities and creates record/geometry correlation, but cannot change the
unread geometry marginal. In the certificate, (4) holds as `Pr(y<g)=1/2` for
all sixteen hazard pairs, while the fully observed record pattern and geometry
share `0.107553884` bits.

## Consequence: the induction trilemma

One cannot simultaneously demand all three of:

1. nontrivial record-sensitive geometry response;
2. state-independent two-sided projectivity under observer forgetting;
3. interpretation of observation as mere information refinement.

The available branches are:

```text
universal state-independent projectivity
    -> scalar geometry response;

Omega-relative martingale induction
    -> nontrivial conditional branches, fixed unread geometry marginal;

active publication or coherent joint dynamics
    -> possible change of the unread growth law, but new dynamics.
```

The second branch is explicitly law/state coupled. The coefficient (2) uses
the `Omega` conditional expectation. A biased-support control changes the
one-record marginal by `1/48`, so the same fixed coefficients are not
projective for that state.

## Causal realization

The exact cell contains `K_(2,6)`, two anchored read ports, two spacelike
observer-events, and a neutral event `y`. Both observer birth orders reach the
same relation. A common-future event `g` descends from both observers and
chooses whether to include `y` in its precursor. The two outcomes differ by
the intrinsic relation `y<g`.

The membership PVMs commute, their optional-publication instruments are CPTP,
and the retained-record observer-plus-geometry map is an isometry. All 720
top permutations and every ordered pair of distinct anchors intertwine the
construction. The shared record distribution differs by TV `4/45` from
independent resampling, so overlap memory cannot be replaced by two fresh
coins.

## Scope

This theorem does not derive the uniform `Omega`, the observer hazards, the
one-record coefficient, a point of interval (3), or an all-causet extension.
It also does not forbid coherent geometry amplitudes or active publication
backreaction. It classifies what a classical conditional-expectation induction
can accomplish before either mechanism is added.

The executable certificate is
`support_two_observer_geometry_induction_gate.py`. All sixteen registered
tests pass.
