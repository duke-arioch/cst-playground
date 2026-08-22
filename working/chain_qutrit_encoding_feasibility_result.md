# Charge-to-qutrit encoding feasibility

## Proposed bridge

For the nine charge states `q` in the reachable one-edge incidence sector,
seek qutrit density matrices satisfying

```text
rho_q >= 0,  Tr rho_q=1,
Tr(E_phi rho_q)=P_CST(phi|q),
rho_(q+g)=U_g rho_q U_g^dagger.
```

Here `E_phi` is the existing nine-outcome qutrit POVM and `U_g` is its
canonical collective-qutrit action.

## Linear feasibility comes first

At the representative instrument point `(scale,lambda)=(0.57,0.52)`, the POVM
is complete to `8.12e-17`, but its map from Hermitian qutrit operators to nine
probabilities has rank seven, not nine.

Projecting the exact CST mark laws onto that linear measurement range gives

```text
largest probability residual          0.0435804
smallest least-squares eigenvalue     -0.717367.
```

Thus at least one target probability vector is outside the POVM's linear
range. No Hermitian operator—hence no positive density matrix—can reproduce
all nine laws at this point. An SDP optimizer cannot repair a failed linear
equality, so no numerical SDP was needed.

A 30-point diagnostic scan of the existing `(scale,lambda)` family also finds
no feasible point:

```text
best maximum probability residual      0.0435804
best minimum reconstructed eigenvalue -0.137308.
```

This grid is evidence, not a continuous-parameter no-go.

## Covariance obstruction

The instrument does not in fact carry the full `Z3 x Z3` translation as a
POVM symmetry. Its exact translation subgroup is

```text
(0,0), (1,1), (2,2).
```

Even for the two nontrivial subgroup shifts, where

```text
E_(phi+g)=U_g E_phi U_g^dagger
```

holds to roundoff, the CST target probabilities violate the necessary
identity

```text
P(phi+g|q+g)=P(phi|q)
```

by `0.817600`. Therefore no encoding with the proposed unitary covariance can
exist, independently of the instrument parameters or state positivity.

## Important correction

This is not a no-go for every dynamical quantum encoding. The covariance
postulate was too strong: the earlier incidence audit already showed that
same-sign shifts are legal kinematic motions but **not** symmetries of growth
weights on overlapping supports. Requiring `rho_(q+g)` to be a unitary image
of `rho_q` silently promoted reachability into dynamical symmetry.

The correct decision is therefore

```text
existing qutrit POVM at representative point       INFEASIBLE
30-point noncovariant family scan                   NO PASS
unitary incidence-translation bridge               RULED OUT
all dynamical CP encodings                          NOT RULED OUT
conditional post-state gate                        NOT REACHED.
```

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Linear range and necessary covariance were checked before optimization. |
| Observable well-defined | CLEAN | Exact one-edge CST mark probabilities and the existing POVM effects were used. |
| Smuggled assumption | FLAG | Legal incidence flow was incorrectly promoted to a unitary symmetry of the mark dynamics. |
| Remaining checks | NOT RUN | The proposed bridge is already excluded and its symmetry premise corrected. |

## Better construction

The qutrit archive and CST mark kernel were developed independently. The next
model should not force them together. Instead derive a CP instrument directly
from the exact stochastic kernel:

```text
K_phi |q> = sqrt(P_CST(phi|q)) |q+phi>.
```

Then

```text
sum_phi K_phi^dagger K_phi = I
```

by construction, the public mark is correct, and the conditional state update
implements incidence addition without pretending it is a symmetry. The
canonical carrier is `C^9`; its minimal compressible dimension and coherent
extensions become concrete questions rather than an archive-to-rate guess.

Reproduction:

```text
python working/chain_qutrit_encoding_feasibility.py
```

