# Pointed-TV thickening and the correctly normalized seam entropy identity

## Verdict

Conditional on the pointed `D(Z3)` vacuum bridge, the CST Mayer--Vietoris
seam is exactly one topological entanglement unit per seam:

```text
S_seam = s gamma_KP = s ln(3) = Q_annulus / 2.
```

The factor of two is essential.  The annular boundary-matched subtraction has
two entangling boundaries and returns `Q_annulus=2s ln(3)`.  An independent
disk Kitaev--Preskill tripartite subtraction returns
`I3=-gamma_KP=-ln(3)`.  The earlier hope that the unnormalized annular
combination itself would equal `s ln(3)` is false.

## Vacuum and exact entropy formula

On an `L x L` torus cellulation with `Z_p` variables on edges, use the
trivial-logical-sector quantum-double vacuum

```text
|Psi> = |im(partial_2)|^(-1/2)
        sum_{b in im(partial_2)} |b>.
```

For any edge subsystem `A`, its entropy follows exactly from finite-field
ranks:

```text
S(A)/ln(p)
  = rank(P_A partial_2)
  + rank(P_Ac partial_2)
  - rank(partial_2).
```

No density matrix, fit, sampling, or asymptotic extrapolation is needed.

## Annular seam subtraction

Two thickened path regions `U,V` cover an annulus.  Each is connected, their
intersection has two components, and their union is connected, so

```text
s=c(U intersection V)-c(U)-c(V)+c(U union V)=1.
```

The boundary-matched combination

```text
Q_annulus
  = S(U)+S(V)-S(U intersection V)-S(U union V)
```

cancels the dual-boundary length exactly.  The result is

```text
Q_annulus = 2 ln(p) = 2s ln(p).
```

For connected-overlap disk covers, `s=0` and the same combination is zero.
Thus the nonzero annular result is not an uncancelled local boundary term.

## Independent disk normalization

Partition a contractible disk into three pairwise adjacent regions `A,B,C`.
The Kitaev--Preskill tripartite information is

```text
I3 = S(A)+S(B)+S(C)
     -S(AB)-S(AC)-S(BC)+S(ABC).
```

Its boundary-length combination vanishes independently, and the exact vacuum
calculation gives

```text
I3 = -ln(p),
gamma_KP = -I3 = ln(p).
```

Consequently the annular signal contains two copies of the independently
normalized topological unit:

```text
Q_annulus = 2s gamma_KP,
S_seam = s gamma_KP.
```

## Robustness audit

The gate checks 120 thickened configurations:

- torus sizes `L=8,10,12`;
- ring thicknesses `1,2`;
- primes `p=2,3,5`;
- four local edge-ownership/factorization conventions;
- annular disconnected-overlap and disk connected-overlap covers.

All plaquette-boundary ranks are exact.  Boundary-local length combinations
vanish in every case.  Annular exponents are always `2`, connected controls
always `0`, and disk tripartite exponents always `-1`.  Maximum entropy and
factorization-convention residuals are zero.

## Scope

This establishes the entropy identity **inside the declared pointed-TV
bridge**.  It upgrades the previous coefficient coincidence to an actual
two-dimensional ground-state subtraction and explains the annular factor of
two.

It does not derive from bare CST:

- that the physical completion is `D(Z3)`;
- the two-dimensional thickening or quantum-double vacuum;
- physical modular/ribbon observables; or
- a continuum scaling limit.

The result therefore closes the entropy normalization problem while leaving
the categorical bridge itself conditional.

Primary conventions: [Kitaev--Preskill](https://arxiv.org/abs/hep-th/0510092)
and [Levin--Wen](https://arxiv.org/abs/cond-mat/0510613).

Reproduction:

```text
python working/support_pointed_tv_thickened_seam_entropy_gate.py
```

