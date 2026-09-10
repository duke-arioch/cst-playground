# Premortem log

One entry per consequential step. Seven checks, verdict, and what changed as a result.

## Step 1: thinning fixed-point calibration (2026-09-03)

Claim under test: manifold-likeness of a growth law is (necessarily) the statement
thin_k(Law_N) = Law_{N/k} on order observables, and the db-play dimension-flow
detector can resolve departures from it at reachable sizes.

| Check | Status | Note |
|---|---|---|
| 1. Analytical first | FLAG | A thinned sprinkling is a sprinkling: stillness is an identity, it only measures the noise floor. Random thinning preserves every pairwise order statistic in expectation for any causet, so ordering fraction and global d_MM are thinning-invariant by identity and cannot be the observables. |
| 2. Observable | CLEAN | Order-only, label-free observables; uniform thinning is covariant. |
| 3. Smuggled | FLAG (acknowledged) | Fixed point is necessary, not sufficient: random k-dimensional orders are fixed points that are not Minkowski-like. A modelling definition, labelled as such. |
| 4. Artifact | CLEAN | Labels never enter; equal-N comparison cancels estimator bias. |
| 5. Effect size | FLAG | Fixed-p percolation drifts by the analytic bound E[r] >= 1 - 2(1-p)/(p^2 (N-1)); it is a control. The tuned family's drift was TV ~0.08 at N=4096 in the repo's gate and may sit inside noise at N=1600. Replicates (10) and a native-vs-native floor are required. |
| 6. Alternative | CLEAN | Identity and noise are isolated by the floor measurement. |
| 7. Falsifiable | CLEAN | Detector fails if thin(TP_fixed, 1600) is not separated from TP_fixed(400) above the floor. |

Changes made: observables restricted to non-pairwise ones (interval-size histogram,
abundances, height, flow bucket populations); flow read as scale-covariance;
noise floor from split replicates; fixed-p percolation kept only as a control.

## Step 2: coarse-sector decoherence functional (2026-09-03)

Claim under test: the geometry note's phase rigidity is a statement about the
partition of histories by fine (poset, all charges) sector summed over charges. The
partition by *coarse sector* = (poset thinned by deleting a uniformly random subset
of vertices, charges of the kept vertices), which traces the deleted vertices out
coherently, has not been tested, and its cross terms are the sector-level coherences
where the programme locates the quantum structure. Question: are the coarse
decoherence matrix and the coarse-order marginal phase-sensitive?

| Check | Status | Note |
|---|---|---|
| 1. Analytical first | CLEAN after doing it | No identity forces triviality: class-level realness came from J-invariance of a class, and a coarse sector with fixed kept charges is not J-invariant. Cross terms vanish at horizon N=n (disjoint sectors), so N>n is required. The n=3->m=2, N=4 case is computed exactly first. |
| 2. Observable | FLAG (acknowledged) | The coarse record is a choice: kept charges retained, deleted vertex traced out. Two variants are run, with and without kept charges, so the definition dependence is measured rather than hidden. |
| 3. Smuggled | CLEAN | No new law. It is the decoherence functional of a coarser partition of the same histories under the same growth and kernel. The S-average makes it a mixed event; stated. |
| 4. Artifact | CLEAN | Averaging over all deletion subsets removes canonical-label bias; J-covariance of the coarse gram is asserted; the stage-n coarse bookkeeping is gated against the zero-shared-code brute-force history enumeration at n=3,4. |
| 5. Effect size | FLAG | The fine-level residuals were 1e-3 (diagonal) and 1.5e-2 (off-diagonal). An exactly nonzero imaginary part is qualitative; a diagonal deviation must be compared to those numbers, not to zero. |
| 6. Alternative | CLEAN by design | If the charged variant is phase-sensitive and the charge-free variant is classical, the effect is the known charge-sector interference exposed by conditioning, not geometry. Both are run. |
| 7. Falsifiable | CLEAN | Both variants classical to the fine tolerances at n=5, N=6 kills the idea at these sizes. |

Decision: build with the brute-force gate and J check, run the small case first, then
n=4,5 at horizons 5,6 within memory (203675 stage-6 sectors x K coarse columns).

### Step 2 amendment: covariance catch (2026-09-03)

The first build averaged, over kept subsets S of canonical labels, the gram of the hard
events "thin_S(h) in sigma". The asserted J-covariance failed at 3e-4 relative even at
n=3 where quantum equals classical exactly. Cause: the canonical labels of two different
sectors are unrelated, so "the same S on both sides of a cross term" is a labeling
convention, not a covariant statement. Check 4 caught it.

Fix: the coarse event is fuzzy. P(sigma|s) is the probability that a uniformly random
deletion of the fine sector s lands in sigma; the coarse column is sum_s P(sigma|s)
A_past[s] e_s, and the gram is the quantum measure of the fuzzy events. P is
automorphism-invariant and J-equivariant, so the gram is exactly J-covariant (asserted
at 1e-10). Consequence to keep in mind when reading results: the fuzzy diagonal
includes cross terms between different fine sectors with independent deletions on the
two sides, weighted P(sigma|s)P(sigma|s').

### Step 2 interpretive note: the fine sector gram is exactly real (2026-09-03)

Computed the full fine sector-level gram G[s,s'] = conj(A_s) A_s' <A e_s, A e_s'> at
(n,N) = (3,4), (3,5), (4,5), (4,6). Max |Im G| is 1e-18 in every case: realness is an
identity of the instance, not a size effect, so "max |Im|" cannot discriminate anything
and only real deviations from the phase-stripped comparator count. The fine gram is NOT
entrywise classical: |G_q - G_c| reaches 1e-4 to 7e-4 of the trace, and normalized
off-diagonals differ by up to 0.44 (n=4,N=5) and 0.68 (n=4,N=6) on light sectors. The
class-level sum washes this out to the note's 1.5e-2. The coarse-sector question is
therefore well-posed: which partitions keep the sector-level sign structure, and does
any of it survive into the coarse order marginal.

## Step 3: "the ledger must be coordinates in disguise" (2026-09-03)

Claim as stated: if manifold-likeness is a thinning fixed point and a Bell-causal law
cannot read order shape, then the holonomy sector of a precursor must be a read-local
proxy for its interval profile, quantifiable as a mutual information the fixed point needs.

| Check | Status | Note |
|---|---|---|
| 1. Analytical first | FLAG | The premise has an analytic gap. Rideout-Sorkin laws read only precursor size and its number of maximal elements; the decorated instance adds charges. Whether "cannot read shape" plus "fixed point" forces any information in the ledger is a theorem to state and prove first, not a number to measure. Step 1 already shows the tested Bell-causal families are not fixed points at all, so the antecedent has no instance yet. |
| 2. Observable | FLAG | "Mutual information between holonomy sector and interval profile" is defined only once a joint distribution over (holonomy, precursor geometry) is chosen; in the Z4 instance the charges are derived from the links, so the joint law is the growth law itself and the MI is a property of that law, not a requirement on it. |
| 3. Smuggled | FLAG | "How many bits a fixed point needs" presupposes that a fixed point exists in the family and that information is the bottleneck. Neither is established. |
| 4. Artifact | n/a | |
| 5. Effect size | n/a | |
| 6. Alternative | n/a | |
| 7. Falsifiable | FLAG | As stated there is no measurement that refutes it. |

Verdict: not ready. Reformulate as a theorem attempt before any computation: for a
Bell-causal decorated law, does thin_k(Law_N) = Law_{N/k} on order observables imply a
lower bound on the dependence of the birth law on the ledger? Stop here and discuss.

## Step 4: merge (spacelike) scaling estimator (2026-09-03)

Claim: for unrelated x, y the smallest Alexandrov interval containing both (p below both,
q above both, minimizing |I(p,q)|) has volume ~ height^d in flat space; the exponent is a
spacelike dimension estimator and a manifold test that Myrheim-Meyer never sees.

| Check | Status | Note |
|---|---|---|
| 1. Analytical first | CLEAN | In Minkowski the minimal containing diamond of two points at spacelike separation s has height s and volume proportional to s^d; volume ~ height^d follows. This is the Rideout-Wallden spacelike distance construction. |
| 2. Observable | CLEAN | Order-only; the minimum over p in the common past and q in the common future is attained on maximal/minimal elements of those sets. Label-free. |
| 3. Smuggled | CLEAN | A new estimator, no new law. Note it shares the exponent with chain scaling in flat space, so agreement is a consistency check, disagreement is the signal. |
| 4. Artifact | FLAG | Boundary: pairs near the causet boundary have no common future or a truncated one. Restrict to pairs whose minimal diamond does not touch the boundary (both p and q have nonempty past/future). |
| 5. Effect size | CLEAN if planted | Calibrate on sprinklings d=2,3 (must return 2, 3) and on random_refs (must fail to fit) before use. |
| 6. Alternative | CLEAN | The trivial explanation (volume grows with height for any order) is excluded by the exponent value and fit quality, not by existence of a fit. |
| 7. Falsifiable | CLEAN | Sprinkling exponents off by more than 0.3 kills the estimator. |

Decision: build after step 2 is closed, with the boundary restriction, calibrate first.

### Step 2 verdict (2026-09-03)

Null at the fine tolerances at every reachable (n, N, m): the coarse causal order's
distribution is classical to 0.25% (charges kept) and 0.9% (order only) at n=5, N=6,
and 1.5% per class with one vertex deleted from five. Phase sensitivity lives in
sectors carrying 3% of the mass and no coarse-graining with natural weights amplifies
it. Every gram is exactly real by identity. One live thread: the deviation grows
monotonically with horizon, x2 to x3.6 per step over N=5..7; N=8 at (n=4,m=3) decides
geometric versus saturating. Interpretation premortem, check 5/6: three points, small
horizons, the trend can be a transient; no extrapolation claimed.
