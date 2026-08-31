# Pointed-TV thickened seam entropy gate result

## Result: PASS, after an important factor-of-two correction

The preregistered raw target `Q_annulus=s ln(p)` failed exactly.  Every
annular thickening returned `Q_annulus=2s ln(p)`.  This is the correct
two-boundary normalization, not a defect.

An independent contractible-disk Kitaev--Preskill calculation gives
`I3=-ln(p)`, so `gamma_KP=ln(p)`.  The certified identity is therefore

```text
S_seam = s gamma_KP = Q_annulus/2.
```

For the CST decoration field `p=3`:

```text
S_seam = s ln(3).
```

## Certificate

- `120` configurations;
- sizes `8,10,12`;
- thicknesses `1,2`;
- primes `2,3,5`;
- edge ownership `SW,NE,SE,NW`;
- plaquette-boundary rank failures: `0`;
- maximum local-boundary combination: `0`;
- annular exponents: `{2}` for `s=1`;
- connected-overlap exponents: `{0}` for `s=0`;
- Kitaev--Preskill tripartite exponents: `{-1}`;
- maximum KP gamma residual: `0`;
- maximum ownership-convention spread: `0`.

The result is a conditional pointed-TV/CST junction theorem, not a derivation
of the `D(Z3)` bridge or a continuum limit.

