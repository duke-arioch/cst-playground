# Prepublication coherent tensor-candidate gate

> **D54 correction.** The `M4 tensor M4` carrier in this report is not
> projectively closed under full internal `GL(2,3)` decoration covariance.
> Everything below is valid only relative to a supplied decoration-component
> frame; the carrier and center are not intrinsic full-core objects.

## Decision

**THE SCALAR CONTROL CLASSICALIZES, BUT THE ACTUAL `F3^2` COHERENT CORE DOES
NOT. STRONG REFOLIATION REJECTS THE RAW FULL-CORE ORBIT READ; A FOUR-SECTOR
CENTRAL QUOTIENT PASSES BUT IS NOT YET FORCED.**

The assumption audit matters here. The old global phase frame is a
four-dimensional carrier for one scalar `F3` component. On that control, the
27 outcomes have five `S4` orbits of sizes
`(1, 4, 4, 6, 12)`. Their orbit effects are
exactly

```text
alpha_r P_uniform + beta_r P_standard,
(|O_r|,alpha_r,beta_r) = ((1, '4/27', '0'), (4, '7/27', '1/9'), (4, '7/27', '1/9'), (6, '2/9', '2/9'), (12, '1/9', '5/9')).
```

Thus the scalar invariant algebra is the two-dimensional Abelian polarization
algebra already seen at completed boundaries. Any invariant postprocessing to
the seven append-orbit outcomes has geometry response at most

```text
TV(A,B) <= 4 lambda / 9.
```

This narrows response but does not select a law.

## The frame-relative tensor candidate

After choosing a decomposition of `F3^2`, the direct tensor candidate is
`M4 tensor M4`, dimension 16, with 729 coherent phase outcomes. Under
diagonal `S4`, those outcomes form `55` orbits with size
histogram `{1: 1, 4: 8, 6: 4, 12: 28, 24: 14}`. Their orbit effects are positive, normalized,
invariant, and span a ten-dimensional noncommutative operator system. Under
composition they generate the full invariant commutant.

Representation theory gives

```text
M4 tensor M4 = 2*1 + 3*3 + 1*3' + 1*2,
commutant      = M2 + M3 + C + C,
dimension      = 2^2+3^2+1^2+1^2 = 15.
```

The invariant algebra is therefore non-Abelian. This is the point the scalar
model misses.

For the unsharp family

```text
E_x(lambda)=(1-lambda) I/729 + lambda E_x*,
```

coarse-grained over `S4` phase orbits, the actual strong branch test is:

| lambda | effect commutator | square-root branch commutator | central quotient |
|---:|---:|---:|---:|
| 0.00 | 0 | 0 | 3.996e-32 |
| 0.25 | 0.000255293 | 0.00267435 | 1.721e-17 |
| 0.50 | 0.00102117 | 0.00983316 | 2.950e-17 |
| 0.75 | 0.00229764 | 0.0230933 | 6.462e-17 |
| 1.00 | 0.00408469 | 0.066162 | 5.697e-10 |

At `lambda=0` the read is scalar. One endpoint orbit-effect pair has nonzero
commutator, and its commutator at general sharpness is exactly `lambda^2`
times that endpoint value. Positive operators commute exactly when their
positive square roots commute. Hence the strict outcome-resolved refoliation
square fails for every `lambda>0`; the sampled rows audit its scale. This is a
genuine prepublication obstruction, not the automatic pass of the durable
classical record algebra in C56.

## What does pass

Let `P_r` be the four nonzero `S4` isotypic projectors, of ranks
`{'trivial': 2, 'standard': 9, 'standard_sign': 3, 'two_dimensional': 2}`. The canonical trace conditional expectation

```text
Z(E)=sum_r Tr(P_r E)/rank(P_r) P_r
```

maps the raw orbit POVM onto the four-dimensional center. The centralized
effects remain positive and complete, all positive square roots commute, and
strong refoliation passes for every sampled `lambda`. It is not an empty
repair: the four sector-conditioned outcome distributions have maximum total
variation `197/486` at `lambda=1`, hence `197/486 lambda` throughout
the unsharp family.

Operationally, the coherent archive may retain the noncommutative multiplicity
degrees of freedom, while independently refoliating geometry reads may safely
access the isotypic sector only.

## What this does—and does not—derive

This is the first positive contraction from the prepublication route: the raw
full-core coherent orbit instrument is excluded by strict branch refoliation.
But it does **not** select a unique geometry law or `lambda`. The central
quotient still admits arbitrary classical postprocessings into the seven
append orbits.

More importantly, replacing the commutant by its center amounts to blindness
to basis rotations among equivalent irreducible copies. That is a natural
candidate for an internal-label/gauge principle, but it is not presently a
derived CST axiom. A single collective multi-birth instrument or a nontrivial
quantum interchanger could also evade the strict independent-branch test.

Accordingly this result is recorded as a conditional finite-support
classification, not as new fundamental dynamics. All seven premortem checks
are clean, with the direct-product coherent lift and multiplicity-basis
blindness explicitly priced.

Reproduce with:

```text
python working/support_prepublication_coherent_actual_core_gate.py
```
