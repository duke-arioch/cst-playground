# Causal-S3 scalar cocycle classification

## Question

Does replacing full `GL(2,3)` covariance by the actual causal archive
symmetry reveal a positive scalar bulk law that the earlier classification
removed?

The exact symmetry used here is the affine `S3` character stabilizer together
with charge inversion `J`. The project contains two coordinate conventions for
its invariant line, so both conjugate actions were classified independently.

## Exact answer

The nine labels split into orbits of sizes

```text
1 + 2 + 6.
```

The diagonal action on `(q,phi)` has 13 orbits. Quotienting all 729 fine-sewing
squares by those orbits gives an integer matrix of rank eight and nullity five.
The complete solution is

```text
log f(q,phi)
  = a
  + b_L 1[phi in L\{0}]
  + b_T 1[phi transverse]
  + F(q+phi)-F(q),
```

where an invariant potential `F` has two nonconstant values, one on each
nonzero charge orbit. After imposing `f(q,0)=1`, the solution dimension is
four:

- two genuine edge moduli, `b_L` and `b_T`;
- two terminal-potential coboundaries.

There is no additional parent-charge-dependent bulk direction.

The explicit-action line is `{(1,0),(2,0)}` while the stored coordinate-swapped
convention uses `{(0,1),(0,2)}`. Both calculations give 13 pair orbits,
rank/nullity `8/5`, normalized nullity four, and the same interpreted basis.
Thus the coordinate discrepancy changes representatives, not the
classification.

## Consequence

The weaker symmetry does reopen exactly one scalar freedom relative to the
full-`GL` calculation: line and transverse edge marks may have different
positive amplitudes. It does not reopen a general parent-charge law. This
two-modulus family is the entire causal-symmetric positive scalar bulk branch,
so its stationarity test is decisive.

Reproduce with:

```text
python working/causal_s3_charge_cocycle_classification.py
```

