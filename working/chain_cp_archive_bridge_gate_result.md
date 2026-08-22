# Actual-chain CP/M9 archive bridge gate

## Question

Does the existing outcome-resolved qutrit instrument determine the physical
quantum predictive fiber on the one-edge causal separator?

The proposed identification sends the incidence edge decoration
`phi in Z3 x Z3` to the instrument's public outcome with the same label.

## What matches

The public ledgers are genuinely compatible:

```text
label sets                         identical
addition-table comparisons        81
addition failures                  0
```

Thus both systems compose public marks by the same `Z3 x Z3` addition law.
This is necessary, but it does not determine their dynamics.

## Mark-law obstruction

Inside the reachable trivial cokernel sector, the chain states are

```text
(q,q),  q in Z3 x Z3.
```

The existing decorated-CST event weight induces a normalized distribution
over the newborn edge mark `phi`. All nine values of `q` give distinct mark
distributions:

```text
profile classes                         9
maximum pairwise total-variation        0.3363774041
```

Therefore any single fixed outcome distribution has worst-case error at
least half the diameter,

```text
minimax lower bound                     0.1681887021.
```

At the representative CP point `(scale,lambda)=(0.57,0.52)` with the unique
covariant maximally mixed input, the largest distance to a chain mark law is
`0.6238496933`.

The failure is structural, not a poor parameter choice: a fixed leaf state
provides one probability vector, while the actual growth law varies along
the incidence-flow orbit inside a single conserved sector.

## Quantum-read obstruction

The earlier retained-record theorem was applied as the quantum control.
For the physical orthogonal public record,

```text
total measure                    1 to roundoff
maximum history off-diagonal     0.
```

So the coherent `M9` environment does not itself create interference between
recorded growth histories.

Coherently erasing the record gives a maximum off-diagonal `0.0509093`, but
independent Kraus rephasings leave the CP instrument unchanged while changing
unit-normalized coarse measures over a range `3.2587544`. The erased
functional is therefore not a gauge-invariant physical read selected by the
instrument.

## Premortem decision

| Check | Status | Note |
|---|---|---|
| Analytical test first | FLAG | Matching additive alphabets does not provide either the chain's varying mark law or a gauge-invariant coherent read. |
| Remaining checks | NOT RUN | The stop-on-first-flag rule prevents constructing a five-birth or all-stage model from an undefined coupling. |

## Decision

```text
public Z3 x Z3 ledger compatibility              PASS
fixed CP leaf state reproduces chain mark law     FAIL
physical retained-record interference             ZERO
coherent erasure gauge invariant                   FAIL
M9 capacity                                       RETAINED
M9 as selected chain quantum fiber                 NOT ESTABLISHED
```

The previous invariant-sector result remains intact: conservation fixes the
superselection sector, and classical future probabilities require a rank-two
state through two steps. What fails is the claim that the existing `M9`
instrument uniquely upgrades that state to a quantum fiber.

The missing physical datum is explicit:

```text
q -> rho_q
```

a covariant encoding of the incidence-orbit charge into qutrit states,
together with a rule saying whether the Kraus update replaces or modifies the
existing scalar event weight. Neither follows from archive capacity.

The next sharp gate, if we choose to add this bridge hypothesis, is an SDP
feasibility problem:

```text
rho_q >= 0,  Tr rho_q=1,
Tr(E_phi rho_q)=P_CST(phi|q),
rho_(q+g)=U_g rho_q U_g^dagger,
```

followed by compatibility of the conditional post-states with incidence
addition. A fail would rule out this qutrit instrument as the chain bridge; a
pass would produce the missing coupling explicitly rather than assume it.

Reproduction:

```text
python working/chain_cp_archive_bridge_gate.py
```

