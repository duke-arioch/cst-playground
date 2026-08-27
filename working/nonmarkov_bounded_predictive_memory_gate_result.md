# Bounded predictive-memory precheck

## Verdict

**A nontrivial latent memory is required, and one qubit is linearly sufficient
at the tested cut.  Complete positivity and depth stability remain open.**

After quotienting by the exact current unlabeled causet, the
refoliation-invariant \(D_3\) witness has at most three independent predictive
response modes.  The corresponding full kernels also have operator-Schmidt
rank at most three for both signs and all four CSG families.  Since a qubit has
a four-dimensional operator space, these responses admit a qubit-sized linear
factorization.

This is not yet a qubit growth dynamics.  Operator-Schmidt rank bounds linear
memory; it does not prove that the factors can be chosen as a completely
positive, trace-preserving, DGC-covariant quantum instrument, nor that the same
bound survives additional births.

> **Subsequent correction.**  The CP gate found that every one of the 440 full
> endpoint-fiber kernels is separable.  The qubit-sized operator space is
> therefore only linear capacity; a classical entanglement-breaking
> realization exists and no carried quantum bit is required.  It also corrected
> the cylinder equation below: coherent forgetting sums both action indices,
> whereas a physical read retains only equal indices.

## Premortem correction

The obvious test—rank of the full decoherence matrix—was rejected.  A purely
classical diagonal kernel already has one orthogonal history record per path,
so its rank grows with the history census even when its dynamics is Markovian.
That rank measures archived alternatives, not latent predictive memory.

The corrected observable first fixes the public durable state.  Among the 175
two-birth histories there are 114 exact unlabeled endpoints.  Fifty-five
endpoint fibers contain multiple histories that have merged to the same
physical causet:

| Fiber size | Number of fibers |
|---:|---:|
| 1 | 59 |
| 2 | 49 |
| 3 | 6 |

Within one nontrivial fiber, any difference in response to the third birth
cannot be attributed to the visible causet.  It requires a latent predictive
state or a genuinely global history law.

| Premortem check | Status | Resolution |
|---|---|---|
| Analytical test first | FLAG | Full-kernel rank was rejected; endpoint-fiber response rank replaces it. |
| Observable physical | CLEAN | Endpoints and birth actions are quotiented exactly by isomorphisms and automorphisms. |
| Smuggled assumptions | FLAG | Linear rank is explicitly not treated as a CP realization. |
| Algorithm artifact | CLEAN | Exact orbit quotients and reconstruction residuals are audited. |
| Effect size | CLEAN | Rank is scale independent and the singular-value gap is reported. |
| Simplest alternative | FLAG | The result is witness-specific, not a rank minimum over the full extension family. |
| Falsifiability | CLEAN | Rank above four or failure of the next CP gate rejects the qubit reading. |

## Gauge-invariant memory observable

For each endpoint fiber, the third-birth kernel was realigned as

\[
T_E[(i,j),(\alpha,\beta)],
\]

where \(i,j\) are histories ending at the same unlabeled causet and
\(\alpha,\beta\) are physical third-birth actions.  Actions were classified
exactly: each seven-event endpoint was canonically labeled, precursor ideals
were then quotiented by its full automorphism group.  No enumeration-dependent
child index remains.

If the current causet alone controls the future, the coherent part of \(T_E\)
has rank one.  If a \(d\)-dimensional quantum memory carries the predictive
state, its operator space has dimension \(d^2\), so

\[
\operatorname{rank}T_E\le d^2.
\]

This rank is a necessary linear-memory bound.  It is not a sufficient
condition for a physical CP realization.

## Controls and result

The automatic prefix-tree lift has coherent response rank one in every
nontrivial fiber, as predicted analytically.  It is the low-memory control, but
it does not implement the full refoliation solution.

The exact refoliation-invariant extension gives:

| Fiber | Coherent rank | Count |
|---|---:|---:|
| size 2 | 1 | 30 |
| size 2 | 2 | 19 |
| size 3 | 3 | 6 |

Thus the public endpoint alone is insufficient: 25 fibers require more than
one coherent response mode.  Yet the response is compressed rather than
history-sized.  The maximum coherent and full operator-Schmidt ranks are both
three, implying

\[
d_{\rm memory}\ge\lceil\sqrt{3}\rceil=2,
\]

while \(d=2\) already has capacity four.  At this depth, the linear memory is
therefore exactly qubit-sized.

## Numerical audit

| Check | Result |
|---|---:|
| Exact \(D_3\) reconstruction residual | \(6.05\times10^{-13}\) |
| Maximum automatic-prefix coherent rank | 1 |
| Maximum refoliation-invariant coherent rank | 3 |
| Maximum full operator-Schmidt rank | 3 |
| Linear Hilbert-memory dimension | **2** |
| Smallest retained relative singular value | \(1.14\times10^{-8}\) |
| Largest discarded relative singular value | \(2.44\times10^{-15}\) |
| Minimum coarse response-kernel eigenvalue | \(1.99\times10^{-7}\) |

The seven-order-of-magnitude singular-value gap separates the weakest retained
mode from numerical zero.  All coarse response kernels remain positive for
both signs and all four CSG families.

## Interpretation

This is the first evidence that the whole-history construction might admit a
small internal generator rather than requiring one latent state per history.
Refoliation covariance costs predictive memory—the rank-one prefix lift grows
to rank two or three—but the cost fits inside one qubit at this cut.

This does not revive the earlier rejected read-local qubit carrier.  That
carrier was required to be generated by the Markov-local durable growth state.
The present qubit is a possible compression of explicitly non-Markov
whole-history distinctions.  It lies outside the local stopping theorem and
still has to earn a causal operational meaning through the CP gate.

Two caveats are load-bearing:

1. The calculation characterizes the minimum-norm exact witness produced by
   the sparse extension solve.  It does not minimize memory rank over the full
   2,426-plus-dimensional extension family.
2. A linear Pauli-basis factorization can always represent three modes, but
   its factors need not form a CP instrument.  Calling this a quantum growth
   rule before that test would be an overclaim.

## Superseded proposal: CP qubit instrument

The initial proposal sought a common qubit memory satisfying

\[
D_3(i\alpha,j\beta)
=\operatorname{Tr}\!\left(
K_{\alpha}\,\Sigma_{ij}\,K_{\beta}^{\dagger}
\right),
\qquad
\sum_{\alpha}K_{\alpha}^{\dagger}K_{\alpha}=I.
\]

This normalization is appropriate to a physical read channel, but it is not
the whole-history cylinder condition.  The latter requires the coherent double
sum over \(\alpha,\beta\).  The proposal was therefore corrected before a
Kraus fit; the subsequent separability audit made such a fit unnecessary as a
test for genuinely quantum carried memory.

The outcomes are decisive:

- exact CP qubit realization: the first actual finite-memory quantum
  sequential-growth candidate;
- linear rank fit but no CP realization: the qubit interpretation was only
  algebraic compression;
- CP realization only with larger memory: bounded memory may survive, but the
  qubit is excluded;
- required dimension growing at the next depth: the whole-history ledger is
  not a bounded local generator.

## Reproduction

```powershell
python working/nonmarkov_bounded_predictive_memory_gate.py
```

Machine-readable output is in
`working/nonmarkov_bounded_predictive_memory_gate.json`.
