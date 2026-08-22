# Birth-induced causal-fiber maps

## Question

Do the rank-4/rank-6 causal-separator fibers found in the decorated
four-birth model admit coherent growth maps, or does the result depend on the
order in which two spacelike births are adjoined?

The commuting square is

```text
             add A              add D
       BC ----------> ABC --------------> ABCD
        |                                     ^
  add D |                                     | add A
        v                                     |
       BCD -----------------------------------+
```

## Gauge-safe construction

Raw eigenvectors and SVD vectors were not compared: their bases and signs are
gauge choices. For every positive Gram matrix `C`, a minimal factor `F` was
constructed with

```text
C = F^T F.
```

If a causal restriction `N` obeys

```text
N C_fine N^T = m C_coarse,
```

then the birth map on supported Gram spaces is the isometry

```text
J = (F_fine N^T / sqrt(m)) pinv(F_coarse).
```

The audit checks `J^T J = I`, the intertwining equation, and equality of the
two composite maps. The underlying combinatorial reason for possible
commutativity is the exact nested-restriction identity

```text
M_BC<-ABC N_ABC<-ABCD = M_BC<-BCD N_BCD<-ABCD.
```

## Result

All physical sector representatives pass:

| Sector representative | supported ranks `BC -> chart -> ABCD` | worst gate residual | path residual |
|---|---:|---:|---:|
| constructive | `1 -> 4 -> 21` | `7.99e-15` | `3.89e-16` |
| suppressive, bond-16 completion | `2 -> 6 -> 24` | `1.47e-14` | `5.34e-16` |
| zero-overlap control | `2 -> 6 -> 24` | `2.22e-16` | `0` |
| suppressive, serial-bond-9 completion | `2 -> 6 -> 24` | `2.55e-15` | `7.27e-16` |

The same gate was then applied to the sewn decorated support:

```text
supported four-decoration histories      27
constructive rank-4 chart histories        1
suppressive rank-6 chart histories         2
zero-overlap rank-6 chart histories        24
largest residual over all histories      1.47e-14
passing histories                         27/27.
```

The support is unchanged at archive scales `0.10`, `0.57`, and `2.00`.
Every representative also passes under all 24 natural labelings of the four
incomparable births; the worst relabeled residual is `1.47e-14`.

For separator keys with multiple supported outer decorations, the zero-sector
order map is the same on every branch. The branchwise commuting equality
therefore descends to the common rank-6 predictive quotient rather than merely
holding in a chosen raw-history basis.

## Assumption check caught by the gate

The first control run paired the serial-bond-9 four-event completion with the
older suppressive three-event Gram. Its marginal residual was `0.198`, so it
failed—as it should. The bond-9 certificate contains its own rank-6
three-event marginal. Pairing each completion with its actual boundary data
reduces the worst residual to `2.55e-15`. This is evidence that the gate is
testing coherent families, not automatically accepting any positive matrix.

## Decision

```text
isometric birth maps on tested fibers             PASS
path independence on the four-birth square        PASS
27-history decorated support                      PASS
24-natural-label covariance                       PASS
unique suppressive/global completion              FAIL TO SELECT
explicit incidence-flow transport of public key   NOT YET TESTED
all-stage functorial closure                       OPEN
```

This is the first positive evidence that the public-key-conditioned
rank-4/rank-6 states really behave as fibers of a causal growth functor, rather
than being a rank coincidence in one static separator. It does not yet fix the
dynamics: both suppressive completions define coherent commuting maps.

The next narrow gate is to couple this order-fiber isometry to the already
classified same-sign incidence flow and check that the transported public
`Z3^2` key, its incidence-image sector, and the hidden fiber form one
commuting update. After that, the decisive test is a five-birth overlap cube;
a four-birth square alone cannot establish all-stage coherence.

Reproduction:

```text
python working/causal_fiber_birth_maps.py
```

