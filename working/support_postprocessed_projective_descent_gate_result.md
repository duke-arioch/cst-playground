# Postprocessed observer family and projective-descent gate

## Question

After the canonical pair-law family proved re-entrant in `eta`, can observer
resolution instead be defined constructively by classical postprocessing of
one positive fine parent?  If so, does that family descend not only among
contexts of one carrier, but also between the native `n+1`- and `n`-cap
carriers?

The two questions are deliberately separated.  The first is an exact
fixed-carrier construction.  The second requires additional comparison data
between different Hilbert carriers and is the genuinely new bridge.

## Exact fixed-carrier construction

Start with the certified positive ten-cap parent at `eta=0.9`.  For every
outcome bit apply the classical channel

\[
  \mathbb E[y\mid x]=r x,
\]

with `r=eta_coarse/eta_fine`.  This defines the lower-resolution parent rather
than re-maximizing the canonical pair coefficient at each `eta`.

The complete 1,024-effect parent was reconstructed and transformed, not merely
its moments.  The resulting family passes:

- positivity at `eta=0.8` and `0.6` (minimum effect eigenvalues
  `4.9884e-6` and `5.2742e-6`);
- completeness to `3.11e-15`;
- the intended single and smeared-pair laws to `7.33e-15` and `6.77e-15`;
- the stochastic semigroup square, `0.9 -> 0.8 -> 0.6` versus
  `0.9 -> 0.6`, to `1.11e-16`;
- postprocess-then-restrict versus restrict-then-postprocess on a retained
  seven-cap context to `3.33e-16`.

The postprocessed `eta=0.8` pair differs from the rejected pointwise canonical
`eta=0.8` pair by `0.0791002`.  This is the intended repair: the impossible
canonical middle law is not being smuggled back in.  A positive middle parent
exists because its pair correlations are inherited from the fine parent.

Thus there is now an exact monotone/projective observer-resolution family on
every fixed carrier once one positive fine parent is chosen.

## Minimal native-carrier comparison

For the restriction from the native `n+1` carrier to the native `n` carrier,
the minimal symmetry-compatible quantum comparison is

\[
  \Phi_n(A)=Q_n A Q_n^T,
\]

where `Q_n Q_n^T=I_n` and `Q_n` intertwines the retained `S_n` action.  It maps
the first `n` source rays to scaled native target rays with

\[
  Q_n r_i^{(n+1)}=\alpha_n r_i^{(n)},\qquad
  \alpha_n^2=1-\frac{1}{(n+3)^2}.
\]

The formula and intertwining/coisometry identities hold numerically below
`2.0e-15`.  Compression introduces a small common bias.  The unique affine
binary channel that restores the desired single sharpness,

\[
  \mathbb E[y\mid x]=a x+b,
\]

is stochastic and repairs every one-cap marginal.

For the actual positive ten-cap `eta=0.9` parent and positive nine-cap
`eta=0.8672` parent, both coarsened to single sharpness `0.6`:

- both descended parents remain positive;
- completeness holds below `6.5e-15`;
- all singles agree below `7.22e-15`;
- the pair square misses by `0.0104100` in maximum matrix entry;
- even optimizing the native parent calibration gives `eta=0.892925507` and
  leaves Frobenius residual `0.00723215`.

So the minimal comparison map does **not** give exact finite native-carrier
descent.  This is not a no-go theorem for all carrier functors: a more general
equivariant channel or correlated postprocessing has not been excluded.

## Asymptotic signal

The same invariant pair square was scanned for `n=3,...,20` and selected sizes
through `n=220`, using common source/native resolution `0.8` and coarse
resolution `0.6`.  Its Frobenius defect is strictly decreasing throughout.
On the tail `n=60,...,220`, a log-log fit gives

\[
  \|\Delta C_n\|_F \sim n^{-1.942484}.
\]

At `n=220`, the defect is `2.76218e-5` and
`n^2 ||Delta C_n||_F = 1.33689`.  Together with the exact
`alpha_n^2=1-1/(n+3)^2`, this is strong numerical evidence for an
inverse-square native-carrier defect.  It is not yet an analytic scaling
theorem.

## Verdict

All 17 gates pass.

The rejected pointwise-`eta` interpretation has been replaced by an explicit,
positive, postprocessing-closed family.  Exact projectivity is solved within
each finite carrier.  Across native carriers the simplest covariant bridge is
not exact at finite `n`, but its failure tends rapidly to zero.  The next
well-posed target is therefore an asymptotic projective-limit theorem—or a
finite correlated correction whose strength vanishes as `O(n^-2)`—rather than
another search for independently optimal finite-context sharpnesses.

## Scope and falsifiers

- Exact theorem by construction: stochastic semigroup and context descent on
  the certified ten-cap parent and its retained contexts.
- Exact finite diagnosis: the stated minimal `S_n`-equivariant coisometry plus
  independent binary repair does not descend the pair law at `10 -> 9`.
- Numerical evidence only: inverse-square decay through `n=220`.
- Not tested: all equivariant CP comparison maps, correlated multi-bit repair,
  an analytic `n -> infinity` limit, or compatibility with the full CST growth
  2-functor.

The artifact is
`support_postprocessed_projective_descent_gate.json`; the executable gate is
`support_postprocessed_projective_descent_gate.py`.
