# Multiplicity-sensitive refinement inside T4

## Verdict

The exact identity `J(P+_I x)=J(P)+u_P(I)` passed **47418** individual T4 births with **0** mismatches. Here `J(P)` is the number of order ideals and `u_P(I)` is the number of ideals containing precursor `I`.

Consequently, the smallest exact one-step statistic for the next ideal-count distribution is the **upper-volume spectrum** `H_P(u)=#{I:u_P(I)=u}`. The general analytic refinement sufficient for the joint newborn-shape/next-count law is `H_P(shape,u)`; over stages 4--7 the unrefined `H_P(u)` already induces exactly the same minimal joint partition.

## Candidate gates

| candidate | predicts next J | self-closes | stage-7 classes / states |
|---|---:|---:|---:|
| `ideal_count` | False | False | 51 / 1721 |
| `shape_counts` | False | False | 133 / 1721 |
| `rank_polynomial` | False | False | 661 / 1721 |
| `upper_spectrum` | True | False | 1705 / 1721 |
| `shape_upper_spectrum` | True | False | 1705 / 1721 |
| `size_shape_upper_profile` | True | False | 1705 / 1721 |

Predicting one observable is weaker than being a Markov state: `self-closes` asks whether equal candidate values induce exactly equal distributions of the candidate at the next stage.

The strongest collision occurs at stage 6: canonical masks `537038640` and `537071400` have the same joint size/shape/upper-volume profile but successor laws separated by exact total variation `5/13` (`0.38461538`). Thus the missing data are correlations among ideals, not another one-ideal statistic.

## Finite-horizon minimal refinement of J

Starting only from `J`, backward probabilistic refinement gives the smallest state that predicts all future `J` values through a chosen horizon.

| horizon | stage | classes | T4 states | compression | fully separated |
|---:|---:|---:|---:|---:|---:|
| 5 | 4 | 8 | 8 | 1.000000 | True |
| 5 | 5 | 12 | 43 | 0.279070 | False |
| 6 | 4 | 8 | 8 | 1.000000 | True |
| 6 | 5 | 43 | 43 | 1.000000 | True |
| 6 | 6 | 26 | 250 | 0.104000 | False |
| 7 | 4 | 8 | 8 | 1.000000 | True |
| 7 | 5 | 43 | 43 | 1.000000 | True |
| 7 | 6 | 249 | 250 | 0.996000 | False |
| 7 | 7 | 51 | 1721 | 0.029634 | False |
| 8 | 4 | 8 | 8 | 1.000000 | True |
| 8 | 5 | 43 | 43 | 1.000000 | True |
| 8 | 6 | 250 | 250 | 1.000000 | True |
| 8 | 7 | 1705 | 1721 | 0.990703 | False |
| 8 | 8 | 95 | 14947 | 0.006356 | False |

## Interpretation

The upper-volume spectrum is a genuine new intermediate object: it is intrinsic, multiplicity-sensitive, and exactly sufficient for one-step evolution of the ideal count. It is not assumed or fitted; it follows from the ideal-lattice identity.

Whether it is a compact autonomous state is a separate gate. Failure of self-closure means that its successor law depends on higher correlations in the ideal lattice. Repeated refinement then quantifies how much of the original causet those correlations reconstruct.

Because a finite poset is recoverable from its full distributive ideal lattice (Birkhoff representation), expansion all the way to the complete lattice would be no compression at all. The useful question is therefore whether the refinement stabilizes well before that point.
