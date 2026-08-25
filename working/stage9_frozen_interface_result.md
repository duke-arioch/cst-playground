# The minimal frozen interface fails its stage-9 sewing gate

## Decision

The four-field mod-6 transducer that closed the complete stage-8 update does
not extend projectively to stage 9.  The failure is already present in the
first logarithmic potential coordinate `L1`, before the quadratic `g/L2`
channel is considered.

This rejects the stationary claim for the specific interface

```text
state: (L1,L2)
input: mod-6 histogram of
       (joint reader, Hasse-in parity, Hasse-out parity,
        boundary incidence mod 3).
```

It does not reject durable memory, the exact stage-8 coboundary, or the wider
decorated-CST architecture.  It says that this local input quotient is too
coarse to compose at the next horizon.

## Boundary census

The test covered every canonical joint stage-9 parent without constructing
the much larger stage-10 quotient:

```text
stage-9 parent states                    27,862
stage-9 outcome occurrences          1,249,904
frozen stage-8 rows                         268
frozen rows reused at stage 9               268
occurrences using frozen rows         1,005,742
genuinely new rows                         1,249
occurrences using new rows              244,162.
```

Thus about 80.5% of stage-9 occurrences were real predictions from the old
table.  The extension was neither a trivial replay nor an unconstrained refit.
The raw label-invariant histogram was also cross-checked exactly against the
canonical stage-8 implementation before extrapolation.

## Necessary locality gate passes

With the 268 old rows fixed and the 1,249 new rows variable, all stage-9 unread
locality and normalized `L1` update equations are consistent:

```text
new first-order/L1 variables               2,498
raw locality equations                   215,580
raw L1-update equations                  299,961
distinct exact equations                 124,698
rank over both control primes              1,863
free dimension                               635
exact rational residuals                       0.
```

This matters diagnostically.  The failure is not ordinary Bell locality or an
inability to assign values to new rows.  It appears only when sequential
composition is imposed.

## Diamond sewing gives an immutable contradiction

Every two-birth diamond rooted at a canonical stage-8 state was then tested:

```text
stage-8 parents                             2,315
ordered first-birth arms                   74,992
unordered birth-pair comparisons        1,331,117
distinct L1 diamond equations                 887
free-zero extension violations              4,303
fixed-row conflict occurrences                233
distinct impossible constant equations          4.
```

The decisive 233 conflicts involve only rows already fixed at stage 8.  No
choice of the 635 free first-order directions or of any new stage-9 row can
repair them.  For every sampled witness, independently constructing both raw
two-birth histories and exchanging the two newborn labels gives exactly the
same final causet.  The contradiction is therefore physical within the model,
not a quotient or bookkeeping artifact.

The quadratic extension was not attempted.  Once `L1` confluence fails, a
choice of `g` cannot restore equality of the first-order coefficient.

## Interpretation

The stage-8 result was a genuine finite-horizon factorization, but its minimal
input alphabet was not a stationary causal sufficient statistic.  In database
language, the state machine had enough information to process every observed
transaction but not enough to guarantee serializable composition at the next
horizon.

The narrow location of the failure is useful.  Only four distinct fixed-row
equalities cause all 233 immutable contradictions.  This looks like a small
aliasing defect in the intrinsic input register, not a wholesale breakdown of
durable memory.  A richer input could separate the stage-9 occurrences from
the stage-8 rows they currently alias, but adding fields post hoc without
diagnosis would merely move the overfitting problem.

## Next gate

The next justified step is a **conflict-separator census**, not another broad
feature search.  For each of the 233 witnesses:

1. collect every stage-8 occurrence of the two aliased frozen keys;
2. compare the richer bounded intrinsic fields already computed—boundary
   parity/magnitude sectors, old-archive access, colored Hasse edges and short
   paths;
3. find the smallest preregisterable field set that separates all conflicting
   stage-9 occurrences from their stage-8 aliases;
4. rerun the frozen diamond gate with that field set, rejecting any candidate
   that needs a stage label, exact read-class identifier or unbounded count.

If no small bounded separator exists, the finite-alphabet stationary route
should be abandoned in favor of a growing but structured memory object.  If a
small separator exists, it receives one final independent extension test.

## Separator outcome

The separator census has now been run.  All 1,023 nonempty combinations of ten
bounded read-core refinements fail; even their union leaves 232 of 233 fixed
conflicts.  The exact intrinsic read-class control still leaves 60 diamonds
fixed on both arms.  Adding `L3`, `L4`, all higher coefficients, or the full
root-normalized coboundary polynomial leaves exactly the same 60.

The missing information therefore lies outside both the present Bell-local
read and the complete response potential.  Any further repair must be an
explicit, causally supported durable register.  Generic ambient-state features
are inadmissible because they would reintroduce spectator dependence.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | The stage-10 quotient was reduced to exact local diamond identities. |
| Observable well-defined | CLEAN | Both orders were checked to give the same raw final causet under newborn exchange. |
| Smuggled assumptions | CLEAN | The selected stage-8 table and frozen vocabulary were explicit hypotheses. |
| Algorithm artifact | CLEAN | Raw and canonical histograms agree; worker scheduling changed no equations. |
| Effect size | CLEAN | The obstruction is 233 exact contradictions, not a statistical deviation. |
| Simplest alternative | CLEAN | Free-coordinate failure was separated from immutable fixed-row conflict. |
| Falsifiability | TRIGGERED | Four fixed constant equations reject the stationary four-field interface. |
