# CSG history measure versus boundary-span measure theorem

## Question

C48 identifies the finite common-refinement sectors of two causal boundaries
with their colored endpoint-union boundary spans.  Does the existing CSG law
therefore determine a probability measure on those sectors?

The answer is no without an additional comparison query, and yes after that
query is specified.

## Theorem 1: what CSG actually measures

Fix a positive CSG coupling sequence `t_k`.  For a causet `C` of size `n` and
an order-ideal precursor with cardinality `varpi` and `m` maximal elements,
the transition probability is

```text
Pr(C->C+x)=lambda(varpi,m)/lambda(n,0),

lambda(varpi,m)
  = sum_{k=m}^{varpi} binomial(varpi-m,k-m)t_k.
```

The sum over all precursor ideals is one.  Iteration therefore gives a
normalized projectively consistent cylinder measure `mu_n(C)` on naturally
labelled causal histories.  Discrete general covariance makes the path
weight constant on the natural labelings of each unlabeled causet.

This law selects a causet history.  It does not, by itself, select an
unordered pair of embedded stems inside that history.

## Theorem 2: selector-dependent span pushforward

Let `A(C)` be the set of admissible endpoint-pair occurrences in `C`, and let

```text
s(alpha|C)>=0,
sum_{alpha in A(C)} s(alpha|C)=1
```

be a relabeling-covariant selector.  If `D(alpha)` is the C48 colored boundary
span, then

```text
nu_n(D)
  = sum_C mu_n(C)
      sum_alpha s(alpha|C) 1[D(alpha)=D]
```

is a normalized relabeling-invariant classical probability measure.  This is
the ordinary pushforward of a Markov measure; it is not a new quantum effect.

If the selected span is written into a durable orthogonal record, later CSG
growth tensors with identity on that record.  Summing all later transitions
therefore leaves `nu_n` exactly unchanged.  Applying `s` afresh at a later
cut is a new comparison query and need not reproduce the earlier record.

## Theorem 3: bare CSG does not choose the selector

Relabeling covariance and normalization do not determine `s`.  Two explicit
selectors on the same admissible pair set are

```text
s_uniform(alpha|C) proportional to 1,
s_size(alpha|C) proportional to 2^(|P_alpha|+|P'_alpha|).
```

Both are normalized and relabeling covariant.  Their five-event span
pushforwards are different for every tested positive coupling family.  Their
total-variation distances are

```text
0.360084  for t_k=(1/5)^k,
0.292524  for t_k=(7/10)^k,
0.176671  for t_k=(7/5)^k,
0.331602  for the generic positive sequence.
```

Thus the CSG coupling sequence fixes `mu`, but not `s`.  A unique
boundary-span measure does not follow from bare CSG.

## Theorem 4: retained records versus coherent span interference

For each selected span, C47 supplies a complete positive comparison
instrument.  Weighting those instruments by `nu(D)` and retaining an
orthogonal span record gives a normalized block-diagonal instrument:

```text
rho -> direct_sum_D nu(D) Instrument_D(rho).
```

All relative phases between different spans disappear from the accessible
state.  This is the comparison architecture already licensed by durable
causal records.

A coherent alternative would instead require amplitudes

```text
sqrt(nu(D)) exp(i theta_D)
```

and an operation erasing or complementarily measuring every span record.
The probabilities `nu(D)` determine neither the relative phases `theta_D`
nor that eraser.  In the two-sector control, phases `0,+2pi/3,-2pi/3` all
give the same retained density matrix, while the complete complementary
eraser changes its `+` probability from `1` to `1/4`.

Therefore square-rooting CSG probabilities is not a derivation of coherent
quantum geometry.

## Finite certificate

The exact rational gate exhausts four positive CSG coupling families through
five events:

- 1,628 parent/precursor transition cases;
- 352 coupling-resolved unlabeled isomorphism classes;
- 816 selector/state cases;
- 357 naturally labelled five-event causets;
- 233 five-event colored span sectors.

Parent normalization, global stage normalization, cut marginalization, DGC,
selector covariance and durable-record cut consistency all have exact zero
residual.  All fourteen registered tests pass.

## Consequence for the programme

The remaining freedom has split into two distinct levels:

1. **classical comparison access:** which endpoint pair is queried, encoded
   by `s(alpha|C)`;
2. **coherent evaluation:** relative amplitudes/phases and a global eraser
   across the resulting durable span sectors.

The CSG law supplies neither.  If a future intrinsic construction selects a
complete endpoint-pair read, its classical span weights will then follow
automatically from CSG.  Until then, no unique span measure should be labeled
law-derived.

Machine certificate:

- `support_csg_boundary_span_measure_gate.py`
- `support_csg_boundary_span_measure_gate.json`
- `support_csg_boundary_span_measure_gate_result.md`
