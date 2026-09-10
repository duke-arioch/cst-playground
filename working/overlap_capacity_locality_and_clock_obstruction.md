# Overlapping capacity, locality and clock obstruction

## Verdict and scope: D71

The proposed extension of D70 does not select a growth law. It exposes a
specific obstruction: **positive weights depending only on the ambient
Hasse-cycle increment satisfy precursor-deletion Bell locality on the full
finite-causet append domain only when they are constant.**

The theorem concerns scalar transition weights `w(C,I)=f(k_global(C,I))`,
with `f(k)>0`, one transition for every precursor ideal, and Bell comparison
by deleting old events outside the union of two compared precursors. It does
not classify general state-dependent quantum effects, joint instruments,
restricted-support theories, or theories with a different locality axiom.
It neither assumes nor adopts the numerical CSG transition law.

For the corresponding row-normalized kernel `p(C,I)=f(k_global)/Z(C)`,
the obstruction is stronger: **no member satisfies both the stated Bell
condition and refoliation on this full domain**. Bell forces constant weights;
the constant-weight kernel fails the explicit square in section 6. A
separately supplied covariant baseline multiplied by `f` is a different
ansatz: a constant multiplier would simply recover that baseline. No such
baseline is selected or rejected by this result.

The exact census uses 51 naturally labelled parents through four old events,
2,026 independent-birth squares, and 1,619 precursor-pair Bell comparisons.
All-size claims below follow from explicit families, not extrapolation of
these finite counts. All 19 executable checks pass.

## 1. Two different cycle increments

Let `I` be the newborn's precursor ideal in the old causet `C`. Write:

* `m(I)` for the number of maximal elements of `I`;
* `c(I)` for the number of components of its induced Hasse graph;
* `c_C(I)` for the number of components of the full old Hasse graph touched
  by `I`.

For an empty precursor, all three quantities are zero. The new vertex adds
one incoming Hasse edge per maximal precursor element. Consequently

```text
k_global(C,I) = beta_1(C+I) - beta_1(C) = m(I)-c_C(I),
ell(I)       = beta_1(I+apex) - beta_1(I) = m(I)-c(I),
k_global(C,I)= ell(I) + c(I)-c_C(I).                         (1)
```

The last term records connections between precursor components through the
outside archive. It is an invariant, but it is not necessarily readable from
the newborn's own past. Gauge/relabeling invariance is not causal locality.

The local quantity `ell` is exactly the existing C53 causal-cycle cost. It was
already introduced specifically to avoid outside-connectivity dependence.

## 2. Overlap selects an exponential within the ambient-rank ansatz

Take a parent consisting of one root with `r` incomparable leaves and one
isolated event, with `r>=2`. Append two incomparable events:

* A has every old event in its past;
* B has the root, one leaf, and the isolated event in its past.

Both are legitimate fixed-precursor appends in either order. Their final
named causets agree, and their global cycle increments are

```text
A then B: (r-1, 1),
B then A: (0, r).                                           (2)
```

Raw path equality therefore demands

```text
f(r-1) f(1) = f(0) f(r),
f(r) = f(0) rho^r,  rho=f(1)/f(0)>0.                        (3)
```

This recurrence proves necessity for all ranks. Sufficiency follows because
the global Betti increments telescope: a path with `N` appends has weight
`f(0)^N rho^(beta_final-beta_initial)`.

This is a conditional selection of the *form of raw weights*, not their
normalization or physical admissibility. A connected-parent-only scan misses
the constraint: fixed incomparable appends have unchanged individual global
increments there. The census finds 24 failures of `f(k)=1+k^2` on the full
domain but zero on connected parents alone.

## 3. Bell locality then forces the ambient-rank response to be constant

Take `m>=2` minimal old events and an old common top `s`. Compare:

* P: a new event above all `m` minimal events, but incomparable with `s`;
* Q: a new event above just one of them.

The old top is outside both precursors. In the full parent, its edges connect
all minimal events, so the ambient increments are `(m-1,0)`. After deleting
`s`, the reduced parent is an antichain and both increments are zero.

Any common row normalizer cancels from the odds. Bell equality is therefore

```text
f(m-1)/f(0) = f(0)/f(0) = 1.                                (4)
```

Since `m` is arbitrary, every `f(k)` equals `f(0)`. This proof does not even
need the exponential result (3). For `rho=2`, the smallest witness has odds
`2` in the full parent versus `1` after spectator deletion. The finite census
finds 140 such Bell-ratio failures.

The witness does not require a hidden decoration mismatch: assign zero to all
old edges. The shared precursor decoration and incidence values agree before
and after deletion. The scalar ansatz ignores those values in any case.

This rules out an ambient-cycle-increment-only response under the stated
contracts. It does **not** rule out a response to cycles entirely in the
precursor, to inherited local quantum state, or to an explicitly declared
common-future read. Nor does it falsify D69's invariant type accounting: it
limits how that accounting can be used as an immediate local control.

## 4. The local repair is old, and still does not select dynamics

For the precursor-local `ell(I)`, an incomparable append does not alter `I`
or its induced order. Thus every positive function `f(ell)` commutes as a raw
weight on fixed-precursor squares. It also obeys precursor-deletion Bell
ratios. Its full raw path weight is the intrinsic endpoint product

```text
W(C)=product_(v in C) f(ell(past(v))).                        (5)
```

No exponential is selected. The census's non-exponential `f(k)=1+k^2` has
zero raw-square and zero Bell-ratio failures, but 1,435 normalized-square
failures after division by the total outgoing weight. The global geometric
ansatz likewise has 1,326 normalized-square failures despite raw flatness.

This is not a new candidate to scan:

* C53 already supplies `ell` and its covariant resource-budget support.
* D52 already proves that every such nonnegative budget retains both chains
  and antichains at all sizes; capacity alone does not select geometry.
* D48 already identifies the positive path-consistent normalization problem
  with a harmonic/Doob condition relative to a supplied reference kernel.

The new contribution here is the explicit ambient-rank obstruction and its
connection to overlap, not rediscovery of a selected local-capacity dynamics.

## 5. Eligibility is not a scheduler choice

D70 used a fixed V-shaped comparison cell. It did not establish that “parents
must be current maximal events” can be iterated as a full growth rule.

Under that literal rule, two initially available births with overlapping old
parent sets can both become unavailable after the other occurs. On a rooted
three-leaf star, take parents `{left,middle}` and `{middle,right}`. Ordinary
CST permits the same incomparable two-birth endpoint in either order. The
strict current-maxima rule removes both paths because the shared middle
event ceases to be maximal. This is a restriction of support, not a one-sided
refoliation failure.

There is an even simpler reachability check. A nonempty append consuming `m`
current maxima changes the frontier width by

```text
K_new=K_old-m+1 <= K_old.                                    (6)
```

Starting from one seed and disallowing empty-past births, `K=1` forever and
only a chain is produced. Thus the V-shaped comparison parent cannot even be
generated from that seed by this eligibility rule. Repair would require
declared support changes, such as allowing old nonmaximal parents or new
components. No such change is adopted here.

## 6. A continuous-time clock does not repair jump probabilities

For positive rates `r(C,I)`, let `Lambda(C)=sum_I r(C,I)`. If a scalar clock
factor `a(C)>0` multiplies every outgoing rate, the embedded jump probability
is unchanged:

```text
p(C,I)=a(C)r(C,I) / sum_J a(C)r(C,J)=r(C,I)/Lambda(C).        (7)
```

Therefore adding waiting times cannot repair an existing refoliation defect
of the jump chain while leaving its rates' relative weights unchanged.

For a two-event antichain and unit rates on all ideals, there are four
initial choices. An empty-past birth leaves eight choices; a full-past birth
leaves five. Opposite orders leading to the same four-event endpoint have
probabilities `1/32` and `1/20`. Independent state-dependent clock rescalings
leave both probabilities unchanged. A process retaining physical timing or
schedule records could ask a different question, but that is a change of
observable/semantics, not a proof of the present refoliation identity.

## 7. Programme decision

Keep D70/C70 as fixed-cell conditional constructions, with the above
eligibility and locality caveats. Do not promote them to an overlapping-front
growth law. Do not adopt a global scalar capacity tilt, and do not launch a
continuous-time or local-capacity scan as its presumed repair.

The next useful regroup is at the already established geometry-effect level:
which existing, genuinely state-dependent local effects can be assembled into
one outcome-complete process across different appends? That investigation
should begin from `sum_D E_D=I` and the CP composition equations together,
not from raw scores followed by normalization. Such an assembly remains a
conditional model until its effect and state choices are justified; it must
not be advertised as a new first-principles selection merely for existing.

The premortem skill changed the work materially: it paused construction and
redirected the round to exact support, causal-locality and clock diagnostics.

## Reproduction

`python working/support_overlap_capacity_locality_gate.py`

See its JSON and result report for the exact census and individual checks.
