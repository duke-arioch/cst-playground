# Overlapping-observer effect compatibility theorem

## Scope

Take the established `K_(2,4)` public holonomy record

```text
J = (a,b,c) in F3^3
```

and its two overlapping theta-chart reads

```text
A = (a,b),        B = (b,c).
```

The shared trit `b` is the fiber-product constraint already derived by the
overlapping-theta sewing theorem.  Consider one binary coarse geometry
question `Y`.  In each chart, `GL(2,3)` invariance leaves only the zero and
nonzero record sectors.  Thus observer A assigns

```text
Pr(Y=1 | A) = alpha_0     if A=0,
              alpha_n     if A!=0,
```

and observer B has coefficients `beta_0,beta_n`.

The theorem classifies compatibility of these two effects conditional on the
canonical normalized-Haar conditional expectation used to forget a private
trit.  It does not select the coefficients, a growth law, or a publication
trigger.

## Theorem 1: literal common reads are scalar

On the 27-state glued record, the two invariant algebras are

```text
A_inv = span{1, 1_(a,b)=0},
B_inv = span{1, 1_(b,c)=0}.
```

Their sum has dimension three, so

```text
dim(A_inv intersect B_inv) = 2+2-3 = 1.
```

Therefore a diagonal operator that can literally be represented as the same
invariant local read in both charts is scalar.

This is not the appropriate compatibility condition for two observers on
different causal carriers.  It would require both observers to possess the
same operator, rather than requiring their reads to arise as marginals of one
operator on their union.

## Theorem 2: overlap-marginal agreement identifies the coefficient pairs

Haar-forgetting A's private coordinate `a` gives the shared-`b` effect

```text
b=0:   (alpha_0 + 2 alpha_n)/3,
b!=0:  alpha_n.
```

The same formula holds for B with `beta`.  Equality on the common algebra is
therefore equivalent to

```text
alpha_n = beta_n,
alpha_0 = beta_0.
```

Marginal agreement contracts two independent two-parameter squares to one
two-parameter square.  It correlates the observers but does not make the
effect scalar.

## Theorem 3: positive joint lift is an exact hexagon

Write the common coefficients as `(alpha_0,alpha_n)`.  A joint effect is a
function

```text
0 <= h(a,b,c) <= 1
```

whose normalized conditional expectation over `c` gives A's effect and whose
conditional expectation over `a` gives B's effect.  For `b!=0`, the constant
choice `h=alpha_n` works.

For `b=0`, average any lift over the finite linear stabilizer of the two-chart
overlap and over the outer-chart swap.  No marginal or positivity condition
changes.  The resulting `3 x 3` matrix has the form

```text
      c=0 c=1 c=2
a=0    x   y   y
a=1    y   u   u
a=2    y   u   u
```

with exact marginal equations

```text
x + 2y = 3 alpha_0,
y + 2u = 3 alpha_n.
```

The conditions `0<=x,y,u<=1` have a solution exactly when

```text
max(0, (3 alpha_0-1)/2, 3 alpha_n-2)
    <=
min(1, 3 alpha_0/2, 3 alpha_n).
```

Equivalently, the unit square is cut by

```text
alpha_0 - 2 alpha_n <= 1/3,
-alpha_0 + 2 alpha_n <= 4/3.
```

The resulting normalized compatibility body is the hexagon with vertices

```text
(0,0), (1/3,0), (1,1/3), (1,1), (2/3,1), (0,2/3).
```

Every point has a positive lift.  Since `1-h` is also positive and has the
complementary marginals, every point defines a complete binary effect family.

### Necessity without assuming symmetric lifts

The two nontrivial inequalities are not artifacts of symmetrization.  At
`b=0`, row zero carries mass `3 alpha_0`.  Its `(0,0)` entry can carry at most
one, while columns one and two together carry total mass `6 alpha_n`.  Hence

```text
3 alpha_0 <= 1 + 6 alpha_n.
```

Similarly, the two nonzero rows carry mass `6 alpha_n`; column zero carries
only `3 alpha_0`, and the remaining four cells carry at most four.  Hence

```text
6 alpha_n <= 3 alpha_0 + 4.
```

These are precisely the two cuts above.  The displayed symmetric construction
proves sufficiency.

## Corollaries

1. The sharp sector-opposition effects `(1,0)` and `(0,1)` do not globalize.
   For `(1,0)`, the cell `a=0,b=0,c=1` must be one from A's deterministic row
   and zero from B's deterministic column.
2. Scalar effects `alpha_0=alpha_n` all survive.
3. Non-scalar effects also survive, with exact bound

   ```text
   |alpha_0-alpha_n| <= 2/3.
   ```

   The bound is attained at `(1,1/3)` and `(0,2/3)`.
4. For `(1,1/3)`, an explicit witness is

   ```text
   h(a,0,c) = [[1,1,1],[1,0,0],[1,0,0]],
   h(a,b,c) = 1/3 when b!=0.
   ```

5. The witness construction is invariant under all 72 invertible linear
   transformations preserving the ordered overlap pattern, and under exchange
   of the two outer charts.

## Interpretation

This answers the first overlapping-observer question more sharply than either
extreme expectation:

```text
overlap naturality is not vacuous,
overlap naturality is not scalar collapse,
overlap naturality is a positivity-limited compatibility condition.
```

It is the first principled reduction of the D53 observer-readable effect
freedom by overlap.  The most contradictory sharp rules are removed, but an
order-one two-dimensional family remains.  Causal overlap therefore supplies
a real constraint without selecting a unique geometry law.

The result is deliberately limited to one binary coarse geometry question at
the effect level.  It certifies a single joint read on the fiber-product
record.  It does not certify independent sequential local Lueder instruments;
those are already known not to sew on overlapping theta charts.  Nor does it
classify simultaneous normalization across all five diamond geometry orbits.

The subsequent C55 multioutcome gate completes this extension. It proves that
one normalized five-outcome geometry instrument exists exactly when every
binary outcome subset satisfies this hexagon. It removes every sharp
non-scalar D53 extreme while retaining a full-dimensional unsharp non-scalar
body. See `overlapping_observer_multioutcome_effect_theorem.md`.

## Machine certificate

`support_overlapping_observer_effect_compatibility_gate.py` checks:

- the scalar literal intersection by exact rational rank;
- the two shared-marginal equations;
- the six exact vertices;
- a positive, complete, chart-covariant joint lift at every vertex;
- infeasibility of the sharp `(1,0)` control;
- the exact maximum contrast `2/3`;
- equivalence of the interval and half-space descriptions on a 625-point
  rational corroboration grid.

The exact output is in
`support_overlapping_observer_effect_compatibility_gate.json` and the concise
report is in
`support_overlapping_observer_effect_compatibility_gate_result.md`.
