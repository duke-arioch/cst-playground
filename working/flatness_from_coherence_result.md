# Flatness-from-coherence gate

## Question and answer

Do the overlap and pentagon conditions force the `Z3` diamond flux to be pure
gauge once the configuration is filled?

No.  They force a Bianchi/coherence identity, not zero curvature.  The
distinction survives on the smallest completely filled, contractible cubical
complex, so it is not caused by topology or an unfilled boundary.

## Minimal filled-diamond complex

Use one oriented cube over `Z3`:

```text
8 vertices
12 Hasse-like edges carrying a 1-cochain A
6 square diamond faces carrying F = d1 A
1 filled 3-cell imposing d2 F = 0.
```

The exact coboundary ranks are

```text
rank d0 = 7,
rank d1 = 5,
rank d2 = 1,
```

and both complex identities `d1 d0 = 0` and `d2 d1 = 0` hold exactly modulo
three.

## Exact census

There are `3^6 = 729` possible face assignments.  Exactly

```text
|ker d2| = 3^5 = 243
```

satisfy coherence.  The image of the edge connections also contains exactly
243 fluxes, and the two sets agree.  This is the expected statement that the
filled cube has no `H2`: every coherent face field is realizable as a curvature.
It does **not** say that the curvature vanishes.

For connections,

```text
flat connections       = 3^7 = 2187,
vertex pure gauges      = 3^7 = 2187.
```

Thus flat connections are pure gauge, as expected from vanishing `H1`.  But
modulo vertex gauge there are 243 connection classes: one flat class and
**242 non-flat coherent classes**.

An explicit one-edge connection has diamond flux

```text
(1,0,1,0,0,0)
```

and filled-cell coherence residual `(0)`.  It is the minimal concrete
counterexample to "filled plus coherent implies flat."

## Relation to the support associator

The three already certified support-associator sectors `j=0,1,2` each pass all
pentagon equations.  They concern growth-order/support-overlap coherence,
whereas `F=dA` is Hasse-edge curvature.  In the current model there is no
equation identifying these cochains.

Their direct product therefore supplies

```text
3 x 242 = 726
```

curved, coherent combined gauge classes.  In particular, even the two
nontrivial categorical 3-cocycles do not select a Hasse-flat sector.

## Interpretation

This cleanly separates three statements:

1. `d2 F = 0`: local Bianchi/overlap coherence;
2. `F = d1 A`: curvature comes from edge decorations;
3. `F = 0`: flatness, after which contractibility makes `A` pure gauge.

The first two hold in the test.  The third does not follow from them.

Therefore flatness would need an additional physical ingredient: a delta
constraint, a BF-type multiplier, an action whose ground sector minimizes
flux, or a new coupling equation tying Hasse curvature to the categorical
connection.  None is supplied by the current pentagon.

This negative gate is favorable for the broader CST-to-QG aim.  Coherence does
not erase local curvature; it leaves a genuine dynamical variable which could
later play the role of discrete gravitational field strength.  What remains
unknown is the dynamics or conservation rule governing that curvature.

## Reproduction

Run:

```text
python working/flatness_from_coherence.py
```

Machine-readable output is in `flatness_from_coherence.json`.

