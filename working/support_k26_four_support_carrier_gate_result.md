# K_(2,6) four-support carrier gate result

## Verdict

**SUPPORT PASS; PHASE/REFOLIATION FAIL**

The pre-registered support-natural formula predicts

```text
C_n = direct_sum_(|T|=4) C_T,
dim C_n = 24 binom(n,4).
```

At `n=6` this is **360**, not 720.  The six 120-state `K_(2,5)` face
sectors are not independent: every four-branch atom belongs to exactly two
faces.

## Exact finite census

All 59,049 characters of `F3^2 tensor F3^5` were classified under
`GL(2,3) x S6`.  The registered `(n0,n1,n2)=(2,2,2)` branch-charge family is
one exact 360-state joint orbit.  It partitions into fifteen disjoint literal
D55 cells of size 24, one for each four-branch subset.

Each of the six five-branch faces contains 120 states and projects literally
to D57's `K_(2,5)` carrier.  Every pair of faces intersects in the literal
24-state D55 carrier on their common four branches; every triple intersection
is zero.  Each global state lies in exactly two faces.  Thus the previous
unique-parent reading was a special feature of `n=5`, not a general law.

For all branch subsets `R,S subseteq {0,...,5}`, the exhaustive support
ledger verifies

```text
dim C(R) = 24 binom(|R|,4),
C(R) intersect C(S) = C(R intersect S).
```

All 720 branch permutations preserve the fifteen cells and six faces with
zero failures.

## Invariant observable algebra

The 360-state permutation commutant has dimension 21; its
center has dimension 15, and the maximum orbital commutator is
`2.782e+03`.  Semisimplicity therefore fixes its multiplicity
algebra exactly as

```text
C^13 direct-sum M2 direct-sum M2.
```

This is the first rank where four-support cells overlap in more than one
parent face, and it is also the first rank where two genuine multiplicity
qubits appear.  The obstruction is not merely latent in unused invariant
operators: the 23 uniform phase-orbit effects normalize to
residual `2.220e-16`, span 13
dimensions, generate an algebra of dimension
21, and have maximum commutator
`4.452e-02`.  Thus C61's straightforward extension of the
C58/C60 phase read is falsified at n=6.

## Scope

This certifies the all-n **literal four-support construction and its
minimality under that named support requirement**, with an exhaustive n=6
falsification.  It simultaneously rejects the claim that the uniform phase
instrument remains strictly refoliating.  It does not claim absolute
projective minimality.  In particular, characteristic three divides six, so
the causal standard module has proper invariant structure and smaller joint
carriers remain honestly present in the census.
