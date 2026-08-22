# Two-birth sewing selects causal orientation

## Question

Can the nonzero stage-four compensated-cycle feedback be extended through all
two-birth cylinders while preserving completeness, causal read locality,
marked-causet covariance and equality of the two natural orders of spacelike
births?

## Physical linearization

For a strictly positive scalar CSG transition law, write

```text
F_e = p_e I + epsilon g_e A.
```

The additive first-order response along a cylinder is `r_e=g_e/p_e`. Two
incomparable births have the same undecorated CSG cylinder weight in either
natural order, so sewing requires

```text
r_first + r_second = r'_first + r'_second.
```

Second-step coefficients were allowed on every causally readable support. The
system then imposed conditional completeness, exact child and parent
automorphisms, zero coefficients on unread supports, and all 77 spacelike
exchange diamonds.

## Exact rank result

The system contains 71 readable marked two-birth coefficients over 20 first
histories. Before exchange sewing, the homogeneous constraints have rank 44.
After exchange sewing, every tested positive baseline gives

```text
coefficient rank = 59
augmented rank   = 60.
```

The identical gap occurs for:

- a uniform-support diagnostic;
- transitive percolation with `t=1/2,1,2`;
- two unrelated positive CSG coupling vectors.

The parent split localizes the result:

| cyclic parent | variables | rank | augmented rank | nonzero extension |
|---|---:|---:|---:|---|
| two-level `K2,2` | 52 | 45 | 45 | yes; affine dimension 7 |
| `1-2-1` diamond | 19 | 14 | 15 | no |

Thus the combined rank gap is entirely the diamond obstruction. The `K2,2`
direction survives two-birth sewing but remains highly unselected.

## Baseline-independent diamond certificate

Take the diamond completion event `c=3` and two incomparable births with old
precursors 7 and 3. The automorphism-equivalent pair 7 and 5 gives the same
certificate.

```text
order A: support 7 is born first
         -> it reads A and has first response 1/p_7
         -> the later support-3 birth cannot read A

order B: support 3 is born first
         -> its first response is zero
         -> the later support-7 birth can no longer reconstruct the old cycle
```

Register locality forces both second responses to zero. Exchange sewing would
therefore require

```text
1/p_7 = 0,
```

which is impossible for every strictly positive baseline. This is the exact
certificate behind the one-rank numerical inconsistency.

## Corrected conclusion

The previous one-step instrument remains a valid positive local effect, but
its diamond component cannot be a fundamental covariant growth law. Read
availability changes when a spacelike support is inserted first, and no local
second event can compensate.

The `K2,2` component is different. Its old cycle is not reconstructible from
the event charges, and its nonzero direction does possess globally sewn
extensions. Causal orientation therefore selects distinct feedback laws even
for the same undirected square Hasse graph:

```text
charge-readable diamond cycle        feedback forced to zero
archive-irreducible K2,2 cycle       feedback allowed but not selected.
```

This narrows rather than destroys the decorated-CST escape from the S&S no-go.
The candidate backreaction source is no longer any locally readable conserved
decoration; it is a retained observable whose accessibility is stable under
spacelike causal extension.

## Premortem outcome

| check | status | note |
|---|---|---|
| analytical first | clean | finite affine system plus explicit certificate |
| observable | clean | sewn quantity is the relative response `g/p` |
| baseline assumption | clean | five positive CSG laws plus uniform control; certificate is baseline independent |
| labeling artifact | clean | every spacelike order and exact marked automorphism included |
| numerical scale | clean | exact rank gap over two prime fields |
| simplest alternative | clean | zero feedback is the homogeneous control |
| falsifier | decisive | equal ranks would have supplied a nonzero extension |

## Next gate

Classify **persistent causal reads**: retained observables whose accessibility
is unchanged by every spacelike spectator extension. Intersect that condition
with the seven-dimensional sewn `K2,2` extension space. If it produces one ray,
the causal/archive structure has selected the form of feedback, though an
overall scale may remain. If it remains multidimensional, a continuum or state
principle is still required.

Machine-readable system:
`completion_location_two_birth_sewing_gate.json`.
