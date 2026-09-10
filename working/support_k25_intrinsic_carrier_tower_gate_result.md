# K_(2,5) intrinsic-carrier tower gate result

## Verdict

**PASS, WITH A PRINCIPLE CHANGE: minimum dimension at each rank is not functorial.  K_(2,5)'s intrinsic minimum has dimension 40 but no K_(2,4)-supported sector.  The unique minimum support-natural carrier has dimension 120 and is the S5-covariant direct sum of five literal 24-state D55 face carriers.  Its invariant algebra remains Abelian, and all twenty Haar descent squares commute when the derived parent-face provenance is retained.**

## Rankwise classification

The joint `GL(2,3) x S5` group has order 5,760 on
`F3^2 tensor F3^4`.  Its twelve character orbits have sizes

```text
1, 40, 80, 80, 120, 480, 480, 720, 720, 960, 1440, 1440.
```

Every nonzero orbit spans all eight dimensions, while
`dim Z^1=dim B^1=8` and `H^1=0`.  The exact proper faithful projective
minimum is therefore 40.

That 40-state carrier fails the locality gate: on every four-branch face its
Haar blocks are `8 x 5`, and no block has complement character zero.  It
contains no character sector supported entirely on a `K_(2,4)` face.

## The support-natural minimum

Exhausting every joint orbit and every invariant orbit union of total size at
most 120 gives one compatible answer: the unique 120-state rank-one orbit.
For each of the five four-branch faces its Haar block census is

```text
one zero-complement block of size 24,
eight nonzero-complement blocks of size 12.
```

The zero block projects **literally**, not merely projectively, to D55's
24-character carrier.  The five zero blocks are pairwise disjoint and
partition all 120 states; `S5` permutes them with zero failures.  Thus

```text
H_120 = direct_sum_(five K_(2,4) faces) H_24(face).
```

This is the induced/provenance carrier.  Naturality, rather than absolute
rankwise minimality, changes the required capacity from 40 to 120.

## Coherent phase read

The 120-carrier permutation commutant is Abelian with dimension 11.  The
canonical 6,561-outcome uniform phase frame has twelve symmetry-orbit effects;
they normalize to residual `5.773e-15`, span
dimension 8, generate all 11 invariant
sectors, and commute to residual `1.640e-15`.  Sector ranks are

```text
1, 3, 4, 5, 5, 12, 15, 15, 16, 20, 24
```

and the maximum exact sector TV is `502/729`.  Support naturality has not
revived the earlier noncommutative refoliation obstruction.

Haar marginalization to a face followed by compression to its canonical
zero-complement sector reproduces C58's complete 729-outcome phase frame with
maximum residual `0.000e+00`.

## The complete three-level tower

There are ten theta subgraphs and two four-branch parents for each, hence
twenty chains

```text
K_(2,5) -> K_(2,4) -> K_(2,3).
```

All twenty restriction maps compose exactly over `F3`, and sequential Haar
descent agrees with direct descent after parent-sector compression with
maximum residual `0.000e+00`.  The two parent sectors for a
common theta are orthogonal, while the transposition of the two complementary
branches maps them into one another with zero covariance failures.

The parent identity is therefore durable provenance already encoded by
character support.  Erasing it would be an additional quotient, not
naturality.  The uncompressed direct theta marginal honestly contains extra
context sectors: on every theta it has 24 blocks of size three and eight of
size six.

## Programme status

- `D57 derived_contract`: absolute rankwise minimality is not functorial;
  support-natural minimality selects the 120-state five-face induced carrier.
- `C60 conditional_extension`: conditional on the uniform phase fiducial, the
  120-carrier is normalized, informative, strictly refoliating, and compatible
  with C58/C59 on all twenty Haar squares.
- This is still one finite tower.  It selects no growth amplitudes,
  publication, geometry response, or cosmological state.

## Premortem

All seven checks are clean with the explicit finite-rank limitation.  The
gate tested rather than assumed rankwise minimality, used support and Haar
conditional expectations rather than a section, and retained the intrinsic
parent-context record.
