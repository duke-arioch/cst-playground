# CP/qubit endpoint-fiber gate

## Verdict

**The qubit gate fails as genuinely quantum carried memory.  Every tested
endpoint-fiber kernel is separable.**

Across all 55 nontrivial physical endpoint fibers, both perturbation signs,
and all four CSG coupling families—440 instances total—the full kernels are:

- positive;
- positive under partial transpose, with zero negativity;
- invariant under left partial transpose to \(1.55\times10^{-18}\);
- of operator-Schmidt rank at most three; and
- separable by the applicable low-rank theorems.

Consequently a covariant entanglement-breaking, classically mediated
realization exists.  The preceding “one qubit fits” result was a statement
about linear operator-space capacity, not evidence that a quantum bit must be
carried across the causal cut.

## Premortem correction

The proposed Kraus equation used the wrong normalization as the CST cylinder
condition.  A physical read and an unmeasured history coarse graining are
different operations:

\[
\text{coherent cut:}
\qquad
D_2(i,j)=\sum_{\alpha,\beta}D_3(i\alpha,j\beta),
\]

whereas reading and then discarding the action retains only equal outcomes,

\[
\text{physical read:}
\qquad
D_{\rm read}(i,j)=\sum_{\alpha}D_3(i\alpha,j\alpha).
\]

Thus \(\sum_\alpha K_\alpha^\dagger K_\alpha=I\) is not, by itself, the
projective-cylinder equation.  The earlier proposed CP gate was withdrawn
before fitting.

| Premortem check | Status | Resolution |
|---|---|---|
| Analytical test first | FLAG | Ordinary Kraus completeness was separated from coherent cylinder recovery. |
| Observable physical | CLEAN | Full positive past-history/future-action kernels are used. |
| Smuggled assumptions | FLAG | Qubit capacity is not treated as quantum memory without entanglement. |
| Algorithm artifact | CLEAN | All exact endpoint/action quotients and all 440 instances are included. |
| Effect size | CLEAN | Eigenvalue gaps, negativity, and transpose residuals are measured. |
| Simplest alternative | FLAG | A separable classical latent controller explains the response. |
| Falsifiability | CLEAN | An NPT or uncertified fiber would have preserved the quantum-memory interpretation. |

## Separability certificates

For the size-two endpoint fibers, every full kernel has operator-Schmidt rank
at most two in this census.  Positive bipartite states of operator-Schmidt rank
at most two are separable [De las Cuevas, Drescher, and Netzer
(2019)](https://arxiv.org/abs/1903.05373).

All six size-three fibers have operator-Schmidt rank three and are invariant
under left partial transpose.  Such states in
\(\mathcal M_3\otimes\mathcal M_n\) are separable [Cariello
(2021)](https://arxiv.org/abs/2004.04226).  The same source also records the
rank-three separability result for \(\mathcal M_2\otimes\mathcal M_n\).

The certificate census over families and signs is:

| Certificate | Instances |
|---|---:|
| Operator-Schmidt rank \(\le2\) | 392 |
| Rank 3, \(\mathcal M_3\) past, left-PT invariant | 48 |
| Uncertified | **0** |

Because the kernels and the causal constraints are DGC invariant, any
separable ensemble can be symmetrized over the finite refoliation group.  This
gives a covariant entanglement-breaking realization, possibly with a larger
classical latent alphabet.

## Numerical audit

| Check | Result |
|---|---:|
| Family/sign/fiber instances | 440 |
| Maximum operator-Schmidt rank | 3 |
| Minimum kernel eigenvalue | \(1.99\times10^{-7}\) |
| Minimum partial-transpose eigenvalue | \(1.99\times10^{-7}\) |
| Maximum negativity | exactly 0 |
| Maximum left-PT invariance residual | \(1.55\times10^{-18}\) |
| Maximum coherent-cylinder residual | \(6.94\times10^{-18}\) |
| Maximum read/coherent difference | \(4.17\times10^{-10}\) |
| Maximum cross-action coherence | \(3.52\times10^{-10}\) |
| Exact \(D_3\) reconstruction residual | \(6.05\times10^{-13}\) |

The coherent cylinder is exact, while a physical read changes it.  This is the
expected operational distinction between an unmeasured cut and a measurement;
it also confirms that an ordinary unread-instrument channel is not the
projective map used by the whole-history functional.

## Meaning for the programme

The result is negative but clarifying.  Strong positivity, projective
consistency, refoliation covariance, cross-action coherence, and a low bond
dimension can all coexist without temporal entanglement.  None of those
properties alone establishes quantum bulk dynamics.

The non-Markov measure remains a valid nonclassical generalized measure, but
this selected extension does not require quantum information to propagate
between cylinders.  Its predictive response can be mediated by classical
latent state followed by local coherent preparation.  The completed-boundary
quantum functional remains intact; what fails is the claim that the present
bulk extension supplies a quantum memory channel.

## Next gate: is separability forced?

The exact-extension family has at least 2,426 dimensions, so one witness cannot
settle the whole non-Markov route.  The next gate should classify the
left-partial-transpose-odd part of the full invariant nullspace.

For each admissible direction \(H\), compare two thresholds:

1. \(\epsilon_{\rm PSD}\): the largest scale for which
   \(D_{\rm classical}+\epsilon H\ge0\);
2. \(\epsilon_{\rm NPT}\): the first scale at which an endpoint-fiber partial
   transpose acquires a negative eigenvalue.

If some direction has

\[
\epsilon_{\rm NPT}<\epsilon_{\rm PSD},
\]

then a valid DGC- and cylinder-consistent extension with genuine temporal
entanglement exists.  If every invariant direction is left-PT symmetric, or
positivity always fails first, separability is forced at this depth and the
bulk arm remains classically mediated.

## Reproduction

```powershell
python working/nonmarkov_cp_qubit_instrument_gate.py
```

Machine-readable output is in
`working/nonmarkov_cp_qubit_instrument_gate.json`.
