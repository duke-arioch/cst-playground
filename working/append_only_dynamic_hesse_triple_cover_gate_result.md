# Dynamic Hesse effects on the closed triple cover

## Decision

The three-region gate separates the surviving architecture cleanly:

\[
\boxed{
\text{associative append-only memory + terminal collective Hesse read: allowed}
}
\]

\[
\boxed{
\text{repeated regional Hesse reads on the closed cover: rejected.}
}
\]

The durable chain ledger remains exactly independent of all six birth orders
and both binary parenthesizations.  The established terminal alternating Hesse
quotient remains positive, \(S_3\)-natural, and chart-independent when the new
diamond fibers are added as spectators.

By contrast, the regional diamond Hesse effect does not preserve the closed
zero-boundary sector.  Making it physical requires choosing another region to
absorb its boundary change.  The two choices are inequivalent.  Averaging them
restores permutation symmetry and positivity, but the resulting regional
effects do not commute.

This is the sought three-region associativity result: associativity belongs to
the durable ledger, not to a family of repeated local quantum measurements.

## Closed decorated cover

The public region records are

\[
 (s_0,s_1,s_2)\in K^3,
 \qquad s_0+s_1+s_2=0,
 \qquad K=\mathbb F_3^2.
\]

Each region also carries its diamond difference fiber \(d_i\in K\).  A basis
state is therefore

\[
 |s_0,s_1,s_2;d_0,d_1,d_2\rangle,
\]

with dimension

\[
 9^2\times9^3=59{,}049.
\]

This combines the previously certified triple-cover chain ledger with the new
sum/difference diamond memory.  The present scope is this closed three-region
cover; it is not a classification of arbitrary overlapping causets.

## Why the regional effect leaves the physical sector

The positive one-diamond effect \(E_{sd}\) has matrix elements that change the
public displacement \(s_i\).  Acting on region \(i\) alone therefore changes

\[
 s_0+s_1+s_2
\]

unless its transition is diagonal in \(s_i\).  Projection to the closed sector
retains only those diagonal blocks.

The loss is large:

| closure diagnostic | value |
|---|---:|
| largest leaking matrix element | \(1/12\) |
| leaking Frobenius fraction | \(1/\sqrt2\) |
| operator-norm gap from closure compression | \(2/3\) |

Thus closure removes exactly the coherent public-sum transitions that made the
regional Hesse observable joint in \((s,d)\).  This is not a roundoff defect or
a small infrared correction.

## Dressed regional effects require a partner

A closure-preserving lift can be constructed by choosing a compensator region:

\[
 D_{i|j}:quad
 \Delta s_i\ne0,
 \qquad \Delta s_j=-\Delta s_i.
\]

The third region is a spectator.  Each \(D_{i|j}\) is permutation-conjugate to
\(E_{sd}\otimes I\), so it remains a positive effect with spectrum in
\([0,1]\).

But region \(i\) has two possible compensators.  They are physically different:

\[
 \max_i\|(D_{i|j}-D_{i|k})\psi\|_2=0.474
\]

on normalized probes.  This is the operator version of gluing-tree dependence:
one must decide through which neighboring region the boundary change is routed.
The closed causet supplies no preferred partner.

The complete marked family is covariant under \(S_3\): relabeling regions sends
\(D_{i|j}\) to \(D_{\pi(i)|\pi(j)}\) with zero residual.  Covariance therefore
organizes the choices but does not identify them.

## Symmetry averaging does not repair compatibility

The unmarked choice

\[
 A_i=\frac12\left(D_{i|j}+D_{i|k}\right)
\]

is positive and the family \(\{A_i\}\) is exactly \(S_3\)-covariant.  However,
different regional reads cease to commute:

\[
 \max_{i<j}\|[A_i,A_j]\psi\|_2=0.0664,
\]

with maximum sampled component \(1.05\times10^{-3}\).  All symmetry residuals
are zero, so this failure is structural.

Consequently the symmetric repair reintroduces measurement order and
backreaction.  It is incompatible with the append-only principle that quantum
comparison should not repeatedly rewrite or select the growth history.

This gate tests the canonical single-compensator lifts and their unique equal
average.  It is not a universal theorem excluding every imaginable global
effect.  It is sufficient to reject the natural regional continuation of the
diamond Hesse observable.

## What still passes

### Chain-ledger associativity

All 81 closed public records and all six region orders give

\[
 (s_i+s_j)+s_k=s_i+(s_j+s_k)=0
\]

with exactly zero order and parenthesization residual.  The diamond fibers are
event-indexed spectators under this merge.

This agrees with the earlier triple-cover theorem: relative chains plus their
public boundaries form the associative cosheaf-like memory; closed homology is
derived only after gluing.

### Terminal alternating Hesse quotient

On the closed public ledger, the characteristic-three quotient

\[
 q=s_0-s_1=s_1-s_2=s_2-s_0
\]

is invariant under even region permutations and changes sign under odd ones.
The Hesse parity intertwiner therefore gives an unlabeled terminal effect.

With all three \(d_i\) fibers retained as spectators:

| terminal diagnostic | residual |
|---|---:|
| \(S_3\) effect invariance | \(2.48\times10^{-17}\) |
| quotient parity law | 0 |
| 48-chart transport | 0 |

Its spectrum remains within \([0,1]\).  The terminal quantum read is unaffected
by the failure of repeated regional reads.

## Architectural convergence

The emerging model is now considerably narrower:

```text
growth:
    append immutable relative chains, public incidence, sums, and cycle fibers

local coarse dynamics:
    causal diamonds drive non-copying visible kernels to a classical uniform law

merge:
    strict chain addition; associative and order independent

closed physical sector:
    total public boundary equals zero

quantum observation:
    one collective terminal quotient of the completed relational ledger

forbidden continuation:
    repeated regional Hesse measurements or Hesse-driven growth backreaction
```

This explains why the earlier attempts to make cycle/Hesse information drive
individual births repeatedly encountered Bell, sharpness, or consistency
obstructions.  Quantum structure survives, but as a collective comparison of
the completed history—not as another local force.

It also refines the database analogy.  Transactions merge associatively at the
log level.  A global consistency query can be well-defined after closure, while
running partially dressed consistency queries during every append introduces
coordination choices and order dependence.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Closure preservation is decided by whether one regional effect changes an uncompensated public boundary. |
| Observable well-defined | CLEAN | Positive effects, closed-sector preservation, partner dependence, commutators, and covariance are separated. |
| Smuggled assumptions | CLEAN WITH SCOPE | Only the canonical one-partner dressings and their symmetric average are rejected; no universal global-operator no-go is claimed. |
| Physical vs algorithmic | CLEAN | All six top actions are exhausted; order-one defects are compared with exact-zero symmetry controls. |
| Effect size | CLEAN | Leakage is \(1/\sqrt2\), partner defect \(0.474\), and commutator defect \(0.0664\). |
| Simplest alternative | CLEAN | This is the standard constrained-system fact that physical off-diagonal operators require nonlocal dressing. |
| Falsifiability | CLEAN | Partner-independent commuting lifts would retain regional reads; terminal symmetry failure would damage the surviving architecture. |

## Best next step

This is a good point to stop adding mechanisms and promote the repeated pattern
to a theorem:

> On a zero-boundary append ledger, any operator that changes one public cut
> record must either leave the physical sector, choose a nonlocal compensator,
> or be replaced by a collective quotient observable.

The next work should formalize that closed-sector regional-read obstruction for
general \(m\)-region covers, then state the surviving CST-to-quantum toy model in
one consolidated architecture document.  That will tell us which ingredients
are derived, which remain choices, and what continuum question is genuinely
left—without reopening the rejected local-backreaction directions.

