# Theta-incidence modular nonsplitting classification

## Verdict

**The obstruction is completely classified, and it is exactly the earlier
automorphic-top augmentation-module resonance in an edge-incidence
presentation.  It is not a new independent primitive.**

For the theta causet `K_(1,m,1)` over `F_p`, write the lower and upper edge
marks as `(x,y)`.  The public-incidence kernel is

```text
K_m = {(x,-x): sum_i x_i=0} ~= A_m,
```

where `A_m` is the zero-sum/augmentation module already used for the
automorphic-top archive.

The exact theorem is:

```text
p odd, p does not divide m:
    path differences see all m-1 closed modes;
    an S_m-equivariant retraction exists.

p odd, p divides m:
    the diagonal line <(1,...,1)> lies in A_m;
    path differences lose exactly that one mode;
    the visible image is A_m/<1> of dimension m-2;
    no S_m-equivariant retraction exists.

p=2:
    orientation reversal collapses;
    path differences vanish on the whole incidence kernel.
```

All `32` cases for `p=2,3,5,7` and `2<=m<=9` match these formulas
exactly.

| field | resonant valences in the census |
|---|---|
| F2 | 2, 4, 6, 8 |
| F3 | 3, 6, 9 |
| F5 | 5 |
| F7 | 7 |

## Proof in one line of algebra

Inside the kernel, `y=-x` and `sum x=0`.  The path read restricts to

```text
D_i(x,-x)=2(x_i-x_ref).
```

For odd characteristic its kernel consists of constant vectors.  Such a
constant belongs to `A_m` exactly when `m t=0`, i.e. `p` divides `m`.  In
characteristic two the factor `2` kills the complete read.

An equivariant retraction has centralizer form

```text
R(x,y)=(a I+b J)x+(c I+d J)y.
```

Landing in `A_m` and satisfying `R(x,-x)=x` reduces to

```text
m(d-b)=1.
```

It therefore exists exactly when `m` is invertible in `F_p`; the exhaustive
matrix search finds `p` retractions off the modular locus and zero on it.

## Exact reunion with the earlier Hesse arm

The cross-certificate against all 12 cases of the earlier automorphic-top
module census has zero mismatches.  At `(m,p)=(3,3)`:

```text
theta closed kernel                 A3, scalar dimension 2
invisible uniform alternating mode <1>, scalar dimension 1
visible path quotient               A3/<1>, scalar dimension 1.
```

For the actual two-component decoration `F3^2`, this becomes

```text
full closed archive       3^(2*2) = 81 states
Hesse-compatible quotient 3^(2*1) = 9 labels
provenance fibre          3^(2*1) = 9 states.
```

Those are exactly the earlier `81 -> 9` fold with nine histories per quotient
label.  The theta mode we just found is the old diagonal common-mode/provenance
register viewed as uniform alternating edge flow.

The same agreement holds at the larger modular controls, including `m=5,p=5`.
Characteristic two is deliberately different: the abstract augmentation
quotient still exists, but the unoriented path-difference observable cannot
realize it because orientation has collapsed.

## Consequences for the heat result

The correlated path-difference heat process remains a valid coarse stochastic
shadow.  On the odd modular locus, its restriction to closed incidence sectors
has image `A_m/<1>`.  But closure is a conditioning operation, not strong
lumping of the joint charge process.  Therefore this does **not** derive an
autonomous Hesse heat dynamics.

Nor does the passive probability channel prepare the off-diagonal coherence
needed by the Hesse comparison.  That question was already answered by the
separate coherent growth-state gate: coherent control can preserve the fibre,
while history-complete publication destroys its interference.  The present
classification explains exactly which provenance fibre that result concerned.

## Honest status

This round provides a new cross-arm identification, not a new degree of
freedom:

```text
theta edge incidence kernel  = automorphic-top augmentation archive
uniform alternating flow     = diagonal common-mode provenance
closed path-difference image  = modular/Hesse quotient.
```

It strongly validates the archive-first/read-second architecture.  Choosing a
flux complement at `m=p=3` would erase a real nine-state provenance fibre in
the full decoration and violate top covariance.

Nothing has been adopted automatically.  The best next test is now concrete:
construct the coherent append-at-birth version of the theta-three edge ledger
and verify that, after the exact module identification above, its publication
and Hesse-interference table agrees with the already-certified three-top
growth-state table.  That would connect the new heat/incidence arm to the
existing quantum arm without importing a new mechanism.

Reproduce with:

```text
python working/support_theta_incidence_modular_nonsplitting_classification_gate.py
```
