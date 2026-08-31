# CST pointed-double boundary functor gate result

## Result: construction passes; physical selection remains conditional

For every tested surjective restriction `f`, the map

```text
Q_f|x,a> = 3^(-dim ker(f)/2)|f(x),b>  when a=f*(b)
```

is a coisometry, composes exactly, and compresses the candidate pointed-center
`S` and character-transport `T` matrices.

## Certificate

- surjective maps through rank two: `61`;
- maximum coisometry residual: `1.11e-16`;
- modular-`S` compression residual: `5.55e-17`;
- transport-`T` compression residual: `1.57e-16`;
- basis-sector composition checks: `223,705`;
- composition failures: `0`;
- within-fiber phase obstruction: `1`;
- nonconstant sector-phase `S` obstruction: `1/sqrt(3)`;
- overlap covers: `12,769`;
- doubled-seam dimension failures: `0`.

## New structural result

A quantum-double seam requires both the `s`-trit holonomy seam `K` and its
`s`-trit dual provenance `K*`.  On `C4`, forgetting the pair loses a factor
`9`; restoring only the flux seam still loses a factor `3`.  This exactly
accounts for the two units in the annular entropy signal.

The mathematical boundary functor is now explicit.  The remaining obstruction
is physical: CST still supplies no modular-`S` cylinder or ribbon/Dehn-twist
operation selecting the pointed-double interpretation.

