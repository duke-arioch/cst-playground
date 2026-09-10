# Stratified typed-growth normalization theorem

## Scope

**Follow-up limit (D71):** this remains a fixed-cell construction. The
overlapping-front audit in `overlap_capacity_locality_and_clock_obstruction.md`
shows that a nonconstant ambient-cycle-increment-only response fails
precursor-deletion Bell locality, and literal nonempty current-maxima-only
eligibility cannot generate this V-shaped parent from a singleton seed.
Continuous-time clock rescaling does not repair the normalized jump kernel.
No general growth law is inferred from the construction below.

This theorem asks whether the D69 intrinsic event-type ledger can itself be
used as a stochastic growth law.  The answer is qualified.  It supplies
invariant coordinates for a law, but its primitive operations live at three
different levels and cannot consistently be normalized as one flat set of
competing species.

The finite witness is a declared bounded-active-front cell, not the full CSG
precursor family.  Its parent is a V-shaped causet with two maximal events.  A
new event is required to meet a nonempty subset of that maximal front.  The
three allowed children are two symmetry-related one-parent transports and one
two-parent cycle closure.

## D70A: local causal-geometry kernel

Let the common transport weight be `t>0` and the cycle-closure weight be
`c>0`.  Automorphism covariance exchanges the two transports and normalization
then gives the unique kernel at fixed `t,c`,

```text
P(T_left)=P(T_right)=t/(2t+c),
P(C)=c/(2t+c).                                      (1)
```

Only the ratio `rho=c/t` is observable.  Neither covariance, incidence
conservation, nor the D69 type signature fixes it.  Explicit positive
witnesses with `rho=1/2,1,2,9^(1/12)` all satisfy (1).

Conditional on C69, one may choose the Hartley-exponential response

```text
c/t = 2^(delta Delta K_cycle)=9^delta.              (2)
```

At `delta=1/12`, (2) gives

```text
P(C)=0.375182945492.                                (3)
```

Equation (2) is a valid response map, not one derived by the established
contracts.  In particular, D69 supplies `Delta K`; it does not supply the
exponential, its sign, or `delta`.

## D70B: categorical stratification is forced by cylinder consistency

The five D69 operational roles do not form one set of mutually exclusive
growth moves.  They stratify as follows.

```text
level 0: causal-geometry proposals
         transport, cycle closure, common-future append;

level 1: conditional instrument outcomes
         publication values inside a selected closure cylinder;

level 2: conditional comparison/gluing fibers
         Mayer--Vietoris seam values inside a selected glued cylinder. (4)
```

For the `F3^2` closure-publication instrument, there are nine pointer values.
If the closure cylinder has probability `p_C`, completeness requires

```text
P(C,h)=p_C/9,       sum_h P(C,h)=p_C.                (5)
```

Treating the nine values as separate geometry moves of full weight instead
gives total mass `9p_C`.  In the witness (3), renormalizing this flat menu
changes the closure marginal to

```text
9c/(2t+9c)=0.843852869200,                           (6)
```

an artificial bias of `0.468669923708`.  This contradicts the C51 cylinder
identity that publication leaves the already assigned geometry marginal
unchanged.

The nine-state `F3^2` Mayer--Vietoris seam obeys the same identity at the
gluing level.  If a fixed glued cylinder has mass `p_G`, each uniformly
normalized seam value carries `p_G/9`, and their sum is `p_G`.  Giving every
seam value the full cylinder mass overcounts it by nine and contradicts the
C35 endpoint audit.  Thus equality of the three scalar capacities

```text
K_cycle=K_public=K_seam=log2(9)                     (7)
```

does not permit their exchange as dynamical weights.  Their operational level
is part of their physical type.

## D70C: normalization does not select the scheduler

Consider two disjoint active-front cells with local partition functions

```text
Z_A=2t_A+c_A,       Z_B=2t_B+c_B.                   (8)
```

Their locally normalized kernels tensor and commute.  For endpoint branches
`i,j`,

```text
P_A(i)P_B(j)=P_B(j)P_A(i).                          (9)
```

A sequential global softmax over every presently available move is different.
If A is resolved first and then B, while the reverse history resolves B then
A, its path weights obey

```text
P(A_i then B_j) / P(B_j then A_i) = Z_A/Z_B.        (10)
```

Hence the refoliation square fails whenever `Z_A != Z_B`.  In the exact
witness `rho_A=1`, `rho_B=9^(1/12)`, the probability defect is
`0.004052512238`.  The closure-to-transport odds inside A are nevertheless
unchanged by the presence of B.  Bell-local transition ratios therefore do
not determine a refoliation-covariant scheduler.

A separately normalized symmetric schedule assigns half of the tensor
endpoint probability to each recorded order.  The two orders then agree and
their coarse sum is (9).  This proves existence, not selection: other biased
schedulers remain valid if their schedule records are retained, and the
current contracts do not select holding rates or the symmetric choice.

## The classification

### D70: derived stratified normal form and obstruction

Under the existing cylinder, publication, seam, and refoliation contracts:

1. causal geometry alternatives may be normalized together within a declared
   proposal cell;
2. publication outcomes and seam values must instead be normalized as
   conditional fibers of already selected cylinders;
3. flattening these levels creates register-multiplicity forces that are not
   physical consequences of the decoration;
4. a global one-move softmax is not generally refoliation covariant; and
5. covariance and Bell locality leave both the local response ratio and the
   scheduler unselected.

### C70: conditional finite typed-growth process

A consistent finite construction is obtained after supplying four named
pieces of law data:

```text
declared active-front proposal domain,
positive response map such as 2^(delta K),
normalized publication/seam conditional fibers,
covariant scheduler or holding-rate prescription.                  (11)
```

The C51 and C35 mechanisms supply the two conditional fibers.  Equation (1)
supplies the local causal kernel once the response is chosen.  A symmetric
scheduler supplies the displayed two-cell refoliation completion.  This is a
genuine typed finite process, but not an all-causet growth functor and not a
derivation of the dynamics from CST alone.

## Consequence for the programme

The new decoration has not failed to affect geometry.  Rather, the gate shows
exactly where a geometry effect may enter without confusing accessible record
multiplicity with causal propensity.  The viable sequence is

```text
causal proposal -> typed local propensity -> choose geometry child
                -> conditional publication channel
                -> conditional seam/comparison completion
                -> covariant scheduling across disjoint proposal cells.     (12)
```

The next unresolved object is therefore smaller than a general amplitude
ansatz: it is a covariant rule jointly selecting the local response and the
scheduler on overlapping active-front cells.

## Certificate

The exact finite calculations and 21 checks are in
`support_stratified_typed_growth_normalization_gate.py` and its JSON/result
artifacts.
