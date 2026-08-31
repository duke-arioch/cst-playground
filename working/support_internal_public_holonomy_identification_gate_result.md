# Internal public-`H` / conserved-holonomy identification gate

## Verdict

The internal observer's public Weyl record `H` and the conserved incidence
holonomy `h` are **equivariantly and additively compatible**, but their physical
identity is not yet forced.

Their finite algebraic match is almost maximally rigid:

- both are `F3^2`;
- both carry the same actual `S3` fixed-label character
  `(9,3,3,3,3,3)`;
- among all 81 linear `2 x 2` maps there are exactly three intertwiners:
  the zero map and two invertible maps;
- the two invertible maps are

  ```text
  B  = [[1,1],[0,1]],
  -B = [[2,2],[0,2]],
  ```

  so the nonzero identification is unique up to charge conjugation;
- both maps preserve the additive public-ledger law exactly;
- transporting the certified holonomy/provenance pairing through either map
  gives a unitary, exactly equivariant Fourier comparison.

This makes `h = +/- B H` a very economical bridge.  It does not make it a
derived identity.

## The decisive underdetermination

Two exact joint laws survive everything currently imposed.

### Locked law

\[
P_{\rm lock}(h,H)=\frac19\,\delta_{h,BH}.
\]

The public record determines holonomy with probability one.  Its mutual
information is

\[
I(h:H)=\log_2 9=3.169925\ \text{bits}.
\]

### Independent law

\[
P_{\rm ind}(h,H)=\frac1{81}.
\]

The public record guesses holonomy with probability `1/9` and

\[
I(h:H)=0.
\]

Nevertheless both laws have exactly the same uniform `h` and `H` marginals,
are invariant under all six paired `S3` actions, and are fixed by additive
two-block convolution.  Thus the already certified marginal, covariance, and
composition laws cannot select their correlation.

## Fourier/publication consequence

If the locked bridge is adopted, broadcasting the already-public `H` record
is also a read of `h`.  The public pinching therefore dephases holonomy, and
the transported conjugate provenance read is exactly Haar.

For the coherent nine-state control:

| publication model | holonomy off-diagonal | Fourier Haar defect |
|---|---:|---:|
| independent public `H` | `1/9` | `8/9` |
| locked `h=B H` | `0` | `0` |

So internal-observer Haar statistics follow from one discrete bridge:

```text
public additive Weyl record H
        + locked identification h = +/- B H
        -> repeatable disjoint-reader broadcast of holonomy
        -> holonomy dephasing
        -> conjugate provenance read is Haar
```

Without that bridge, broadcasting `H` does not touch a coherent `h` archive.

## What has and has not been selected

The residual freedom is now discrete rather than continuous:

- **derived:** the two modules, their addition laws, and their Fourier
  comparisons are uniquely compatible up to charge conjugation;
- **not derived:** whether the physical Weyl outcome and the geometric cycle
  functional are locked or independent;
- **conditional theorem:** under the locked identification, the existing
  internal-observer copier supplies the missing holonomy publication and gives
  exact Haar provenance statistics.

The absent construction is an event-level coupling from edge decoration to
the Weyl instrument outcome on arbitrary causets.  Symmetry alone cannot
replace it.

## Premortem audit

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | All 81 linear maps and two exact joint controls exhaust the small question. |
| Observable well-defined | CLEAN | The observables are the equivariant additive map and `I(h:H)`. |
| Smuggled assumptions | CLEAN | `H=h` is a tested locked branch, not inserted into the source certificates. |
| Physical vs artifact | CLEAN | Exact finite-field actions and rational laws; no optimizer or sampling. |
| Effect size | CLEAN | Locked versus independent gives `log2(9)` bits versus zero. |
| Simplest alternative | CLEAN | Two unrelated nine-valued registers with matching symmetry is retained explicitly. |
| Falsifiability | CLEAN | No invertible intertwiner or a unique joint law of the opposite type would reject the classification. |

## Reproducibility

- Script: `support_internal_public_holonomy_identification_gate.py`
- Machine ledger: `support_internal_public_holonomy_identification_gate.json`

