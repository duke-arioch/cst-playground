# Newborn conserved-increment martingale gate

## Decision

**PASS (clean nonselection and marginal-preservation theorem).** The newborn increment route does not supply an autonomous geometry selector in its minimal form.

## Compressed state

For accumulated holonomy `H_(n+1)=H_n+X_(n+1)` with Haar `X`, the next `H` is uniform from every current value. The exact `9x9` matrix `I-P` has rank `8`, so its harmonic space has dimension `1`: constants only. More generally this is the finite irreducible-chain maximum principle.

## Full retained archive

The archive does admit nonconstant positive martingales. `GL(2,3)` has the two orbits zero/nonzero, and every normalized invariant one-step likelihood is

`w_epsilon(x)=1+epsilon*S(x)`, with `S(0)=8`, `S(x!=0)=-1`, `-1/8<epsilon<1`.

Then `M_n=product_i w_epsilon(X_i)` obeys the martingale identity exactly. The gate checks `820` conditional histories per witness through depth 4, with zero failures, for two distinct positive epsilon values.

But

`Q_epsilon(x)=Haar(x)w_epsilon(x)`

is another normalized increment law and `M_n=dQ_epsilon^n/dHaar^n`. Thus the martingale is not selected dynamics; it is the Radon--Nikodym derivative of dynamics chosen by `epsilon`. Two histories with the same accumulated holonomy already have different `M_2`, so the nonconstant process also requires the durable increment archive.

## Geometry marginal

For example geometry probabilities `(1/2,1/3,1/6)` and newborn cycle ranks `(0,1,2)`, every conditional increment factor has mean one. Exact summation leaves the geometry distribution unchanged, with TV `0`. This remains true for arbitrary branch probabilities and arbitrary numbers of conditionally normalized independent increments.

A branch-dependent mean can change geometry—the explicit control shifts it by TV `1/10`—but those branch means are precisely new geometry-coupling data. They are not derived from the increment martingale.

## Conclusion

Newborn increments can change the decoration measure and, with coherent phases or retained records, the interference structure. They do not select geometry frequencies unless a geometry-dependent expectation is inserted. The minimal intrinsic-martingale route therefore closes at the same law/state boundary as D46--D48.
