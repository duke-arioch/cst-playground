# Full-archive projective evaluation-cone gate

## Verdict

The constant stage-3 responsive ray is
`STRICTLY EXTENDABLE`
through the first cycle-bearing full archive.  Its full-archive extension
residual is 4.441e-16
with positivity margin
5.366e-01.

This is a positive/Born-weight state result, not a quantum-state construction,
and no extension is admitted into the programme.

## Exact first-cycle archive

The explicit Hasse-edge census contains:

| stage | full archive states | GL(2,3) invariant sectors |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 10 | 3 |
| 3 | 181 | 19 |
| 4 | 9304 | 354 |

The charge-only stage-4 representation has 4912 states.
There are 630 charge states with more than one explicit
archive and maximum fiber size 9.  Aggregating
the explicit archive transfers reproduces the earlier charge-coarse transfer
to residual 0.000e+00; the new census therefore adds
the missing cycle memory without changing its coarse marginal.

## Named-ray extension problem

After `GL(2,3)` reduction, the full projective map is

```text
Q_3^T : R_+^354 -> R_+^19
```

with rank 19.  The charge-coarse subcone has
226 variables and rank 19.  Their nullities are
335 and
207, respectively, so extension is highly
nonunique even when it exists.

### Constant responsive ray

Full archive:

```text
feasible          = True
strictly positive = True
minimum cap value = 0.5365726030488805
maximum cap value = 89.1430513698147
residual          = 4.440892098500626e-16
```

Charge-coarse subcone:

```text
feasible          = True
strictly positive = True
residual          = 2.220446049250313e-16
```

Cycle memory is therefore
`NOT NECESSARY`
for a positive one-step extension of this ray.

The literal constant stage-4 cap misses the constant stage-3 ray by a
projective max/min spread
1.70414098843.
The least-nonuniform full-archive extension found by a separate linear program
has minimum range
0.377822763074
and max/min ratio
1.7041409884273662.
These are the relevant uniformity diagnostics; the maximin witness above is
used only to certify strict positivity.

### Inverse-potential control

The factorized inverse-potential ray has full-archive feasibility
`True`, strict positivity
`True`, and residual
1.5631940186722204e-13.

## Same terminal rule versus projective extension

Using the literal constant rule `Omega_N=1` independently at each horizon gives
geometry-response TV

```text
N=3: 0.122641473179
N=4: 0.114138887869
```

The constant **rule** is therefore
`not horizon-independent`.
This is distinct from extendability of the stage-3 ray: a projective extension
may require a nonconstant stage-4 cap.  Such a cap is a tuned boundary state,
not a law selected by the present dynamics.

All completed rows normalize to residual 2.998e-15.  DGC is
analytic because the Doob factors telescope and both the raw archive history
weight and terminal cap are functions of the final decorated causet.

## Interpretation

If the constant ray extends, the finite stage-3 response is not killed by the
first causal cycle: a covariant positive cosmological state can carry it one
horizon farther.  If only the full archive extension works, cycle memory is
already essential.  If the charge-coarse extension also works, cycle memory is
available but not yet forced.

Either way, extension is not selection.  The remaining question would be
whether repeated projective extension converges to or uniquely determines a
ray.  Without uniqueness or an independent state principle, this remains a
discrete boundary condition.

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | Named-ray nonnegative feasibility problem. |
| Observable | CLEAN | Full Hasse-edge archive retained through first cycle. |
| New assumption | CLEAN | Extension caps explicitly classified as states. |
| Algorithm artifact | CLEAN | Exhaustive census and deterministic LP. |
| Effect size | CLEAN | Positivity, residual, rank and geometry TV reported. |
| Simplest alternative | CLEAN | Successful extension means boundary tuning. |
| Falsifiability | CLEAN | Infeasibility or coarse-only factorization would reject claims. |
