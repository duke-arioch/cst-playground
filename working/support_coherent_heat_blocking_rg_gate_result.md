# Coherent finite-heat blocking / RG gate

## Verdict

**Finite heat does approach the coherent Haar junction only in a selected
fibre-fold branch.  The deterministic coarse process approaches classical
Haar and has zero coarse Hesse interference.**  The selected branch becomes
asymptotically perfect while its probability tends to zero, so this is a
postselected power method, not a derivation of the Haar state by physical RG.

Nothing from this exploratory gate is adopted into the programme.

## The three operations must not be conflated

1. The provenance isometry records both the block sum and every microscopic
   label.  Tracing the archive gives the diagonal distribution `mu^{*n}`.
2. That trace-preserving marginal mixes to Haar, but carries no off-diagonal
   sum-label coherence accessible to the existing Hesse reader.
3. The normalized sum-fibre coisometry coherently adds all microscopic words
   with the same sum.  It is one heralded instrument outcome.  Its conditional
   output becomes Haar, but it cannot occur deterministically for finite heat.

The small-fibre census through block size 4 has equal fibres of size
`9^(n-1)`, zero row-norm residual, and disjoint output rows.

## Fourier certificate

For microscopic amplitude `a=sqrt(mu)`, the normalized fold obeys

```text
P_n = ||F_n a^tensor(n)||^2 = sum_chi |a_hat(chi)|^(2n).
```

The zero-mode modulus is `0.928371682629`, the largest nonzero modulus is
`0.182342673998`, and their ratio is `0.196411283767`.
Thus the conditional state converges exponentially to coherent Haar.  But the
largest Fourier modulus is only `0.928371682629 < 1`, proving
`P_n -> 0`.  Direct convolution agrees with the spectral formula to
`3.331e-16`.

| n | classical TV to Haar | conditional DGC trace distance | one-fold P | two-append P | deterministic Hesse interference | conditional Hesse interference |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2.847e-01 | 4.013e-01 | 1.000e+00 | 1.000e+00 | 0.000e+00 | -0.037032 |
| 2 | 1.311e-01 | 1.044e-01 | 7.473e-01 | 5.584e-01 | 0.000e+00 | -0.037037 |
| 3 | 5.527e-02 | 2.126e-02 | 6.404e-01 | 4.101e-01 | 0.000e+00 | -0.037037 |
| 4 | 2.258e-02 | 4.203e-03 | 5.518e-01 | 3.045e-01 | 0.000e+00 | -0.037037 |
| 6 | 3.661e-03 | 1.624e-04 | 4.099e-01 | 1.680e-01 | 0.000e+00 | -0.037037 |
| 8 | 5.882e-04 | 6.264e-06 | 3.045e-01 | 9.270e-02 | 0.000e+00 | -0.037037 |
| 12 | 1.514e-05 | 9.323e-09 | 1.680e-01 | 2.823e-02 | 0.000e+00 | -0.037037 |
| 16 | 3.895e-07 | 1.387e-11 | 9.270e-02 | 8.594e-03 | 0.000e+00 | -0.037037 |
| 24 | 2.578e-10 | 8.777e-17 | 2.823e-02 | 7.967e-04 | 0.000e+00 | -0.037037 |
| 32 | 1.709e-13 | 1.388e-16 | 8.594e-03 | 7.386e-05 | 0.000e+00 | -0.037037 |
| 48 | 3.358e-15 | 1.110e-16 | 7.967e-04 | 6.347e-07 | 0.000e+00 | -0.037037 |
| 64 | 4.149e-15 | 1.777e-16 | 7.386e-05 | 5.455e-09 | 0.000e+00 | -0.037037 |

The conditional closer first reaches sub-percent order-dependence at
n=4, where the two-append heralding probability is 0.304479.  This pairing is the load-bearing audit: improved covariance
cannot be quoted without its selection cost.

## Controls

At block size 8, Haar is fixed with success
`1.000000000000` and distance `1.665e-16`.
A delta law has conditional distance `0.942809` from Haar
and success `2.091e-07` (the exact expected value is
`2.091e-07`).  So attraction requires the
full-support positive heat amplitude; it is not an algebraic consequence of
the fold alone.

## Meaning for the programme

The good news is structural: the coherent Haar junction really is an
attractive ray of the canonical sum-fibre operation, and restoring the full
three-top DGC state follows from the same spectral contraction.  The bad news
is decisive: the only deterministic blocking already supplied by append-only
growth retains which-microhistory provenance.  Its coarse read is a classical
mixture.  Erasing that archive coherently requires choosing the fibre-fold
instrument outcome; repeated success becomes vanishingly rare.

So ordinary composition does **not** select the missing coherent boundary
state.  To turn this conditional fixed ray into dynamics would require an
additional recycling/amplitude-amplification law, a Doob-conditioned ensemble,
or a boundary-state rule.  Each is new structure and must be priced as such.
The clean next question is therefore not a deeper blocking scan.  The
sum-fibre coisometry has a canonical trace-preserving completion obtained by
resolving every relative-character sector of each fibre.  The next gate should
test whether the recorded sector supplies a lawful local byproduct correction
that makes all outcomes equivalent to the coherent sum outcome.  A pass would
turn the heralded flow into deterministic measurement-and-feedforward RG; a
failure would leave the Haar junction as state data.

Reproduce with:

```text
python working/support_coherent_heat_blocking_rg_gate.py
```
