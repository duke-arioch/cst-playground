# Coarse-sector decoherence functional: results

Question: does tracing out vertices of the fine causet coherently expose phase
sensitivity that the fine class-level measure hides? Instance: the Z4-decorated
Rideout-Sorkin process at (beta, gamma) = (1.1, 0.7), the engine of `fastdp.py`.
Construction and premortems: `fixedpoint/PREMORTEMS.md`. Code: `coarse_gram.py`.
Gram matrices for every case: `results/gram_*.npz`. Summary numbers: `results/coarse_gram.json`.

## The object

Fine sector s = (canonical poset, charge vector) at stage n, past amplitude A_s.
Coarse key sigma = (canonical poset of the kept vertices, and in the charged variant
their charges). P(sigma | s) = probability that deleting n-m uniformly random vertices of s
gives sigma. Coarse column u_sigma = sum_s P(sigma|s) A_s e_s, propagated to horizon N.
G[sigma, sigma'] = <A u_sigma, A u_sigma'> is the quantum measure of the fuzzy events.
Classical comparator: the same construction with every face phase stripped.

Gates: stage-n coarse diagonal matches an independent enumeration of every decorated
history to 1e-16 at n = 3, 4; J-covariance of the coarse gram holds to 1e-17.

## Numbers

Normalized to unit trace. "heavy" = coarse sectors with classical mass >= 1e-3.
Diag TV = total variation between quantum and classical coarse diagonals.
Off-diag dev = max |D_q - D_c| over normalized off-diagonals, restricted to heavy sectors.
Order marginal = coarse diagonal summed over kept charges (charged variant only).

| n | N | m | variant | K | heavy | diag TV | max ratio dev (heavy) | off-diag dev (heavy) | HS rel dev | order-marginal max ratio dev |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 4 | 2 | charges | 26 | 10 | 2e-19 | 1e-16 | 2e-16 | 2e-18 | 0 |
| 3 | 4 | 2 | order | 2 | 2 | 1e-16 | 3e-16 | 1e-16 | 3e-16 | - |
| 4 | 5 | 3 | charges | 228 | 26 | 9.4e-6 | 3.7e-4 | 7.0e-3 | 2.1e-4 | 6.2e-5 |
| 4 | 5 | 3 | order | 5 | 5 | 3.1e-4 | 2.7e-3 | 9.1e-4 | 8.3e-4 | - |
| 4 | 5 | 2 | charges | 26 | 10 | 1.1e-4 | 4.0e-3 | 3.7e-3 | 2.5e-4 | 3.9e-4 |
| 4 | 5 | 2 | order | 2 | 2 | 4.0e-4 | 1.4e-3 | 9.7e-5 | 6.3e-4 | - |
| 4 | 6 | 3 | charges | 228 | 22 | 1.3e-4 | 8.5e-3 | 3.5e-2 | 1.5e-3 | 6.1e-4 |
| 4 | 6 | 3 | order | 5 | 5 | 9.8e-4 | 4.9e-3 | 2.6e-3 | 2.3e-3 | - |
| 5 | 6 | 3 | charges | 228 | 27 | 4.7e-4 | 1.0e-2 | 9.6e-3 | 8.6e-4 | 2.5e-3 |
| 5 | 6 | 3 | order | 5 | 5 | 1.5e-3 | 8.6e-3 | 2.4e-3 | 2.9e-3 | - |
| 5 | 6 | 4 | charges | 2671 | 53 | 3.6e-4 | 1.4e-3 | 5.8e-3 | 8.2e-4 | 3.8e-3 |
| 5 | 6 | 4 | order | 16 | 16 | 2.4e-3 | 1.5e-2 | 9.6e-3 | 5.2e-3 | - |

Every gram, fine or coarse, quantum or classical, is exactly real (max |Im| below 1e-16).

## The fine sector gram, for reference

The full sector-level gram G[s,s'] = conj(A_s) A_s' <A e_s, A e_s'> at n = 4:

| N | sectors with mass >= 1e-3 (mass) | max off-diag dev on them | sign flips on them | sectors with mass >= 1e-4 (mass) | max off-diag dev | sign flips |
|---|---|---|---|---|---|---|
| 5 | 44 (0.971) | 1e-16 | 0 of 1936 | 101 (0.995) | 0.19 | 26 of 10201 |
| 6 | 39 (0.974) | 0.053 | 0 of 1521 | 103 (0.995) | 0.34 | 208 of 10609 |

## Reading

1. **Null at the fine tolerances.** The coarse-order marginal (the thinned causal order's
   distribution) agrees with its classical counterpart to 0.25% per class with charges kept
   and 0.9% without, at n = 5, N = 6. The geometry note's fine class result was 0.1%
   absolute and up to 10% per-class ratio on light classes. Coarse-graining does not
   amplify phase sensitivity.
2. **Where the phases live.** At the fine sector level the quantum and classical grams
   differ, with sign flips of cross terms, but only among sectors carrying under 0.1% of
   the mass each (3% of the total). Sectors carrying 97% of the mass are entrywise
   classical at N = 5 and within 5% normalized at N = 6. Any coarse-graining that sums
   over sectors with their natural weights inherits this.
3. **Variant dependence is small.** Keeping the kept vertices' charges as records or not
   changes the numbers by a factor of a few, in both directions, never by an order of
   magnitude. The definition dependence flagged in the premortem is real but does not
   change the verdict.
4. **Growth with horizon.** Every deviation grows from N = 5 to N = 6 (order variant at
   n = 4: TV 3.1e-4 to 9.8e-4). See the horizon scan below.

## Horizon scan (charge-free variant)

Coarse order only. Diag TV between the quantum and classical coarse-order distributions,
max per-class ratio deviation, and max normalized off-diagonal deviation, as the horizon
N grows at fixed (n, m). Numbers in `results/horizon_scan.json`.

| n | m | N=4 | N=5 | N=6 | N=7 |
|---|---|---|---|---|---|
| 3 | 2 | TV 1e-16, ratio 3e-16 | TV 2.1e-4, ratio 9.3e-4, off 1.1e-4 | TV 5.7e-4, ratio 3.3e-3, off 1.6e-4 | TV 1.0e-3, ratio 7.4e-3, off 1.3e-3 |
| 4 | 3 | - | TV 3.1e-4, ratio 2.7e-3, off 9.1e-4 | TV 9.8e-4, ratio 4.9e-3, off 2.6e-3 | TV 3.6e-3, ratio 1.3e-2, off 6.8e-3 |
| 4 | 2 | - | TV 4.0e-4, ratio 1.4e-3, off 9.7e-5 | TV 9.5e-4, ratio 4.3e-3, off 1.3e-4 | TV 1.8e-3, ratio 9.8e-3, off 8.1e-4 |

Every deviation grows monotonically with horizon, by a factor of 2 to 3.6 per step over
N = 5, 6, 7. Three points do not justify an extrapolation; if the factor held, the
coarse-order distribution at (n=4, m=3) would be off by about 1% TV at N = 8 and 10% by
N = 10. The falsifier is one more horizon: N = 8 at (n=4, m=3) costs about an hour with
5 columns and decides whether the growth is geometric or saturating. This is the
geometry note's open problem "at what rate do the residuals grow" measured on the
coarse order.
