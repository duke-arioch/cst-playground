# Coupled ownership/stamp support: stationary cutoff audit

## Outcome

Retaining the complete active ownership relation does not rescue the most
natural finite stationary construction. With unit primitive weights and
diagnostic boundaries `C<=M`, for M=1,...,6, the dominant nonnegative profile
has support **exactly on the zero-stamp sector** (at the declared numerical
tolerance). Every retained fusion from its positive support points to a
zero-profile successor. The induced occurrence rule therefore assigns
fusion probability zero.

This rejects a specific regularization strategy; it is not a fusion no-go.
The boundary removes splits that would cross C=M. The dominant profile wins
by maximizing the zero-stamp carrier population at that artificial boundary,
while fusion leaves that sector. This is the simplest explanation of the
result and prevents its promotion to physics.

**Status:** finite stationary diagnostic rejected as a strictly positive
occurrence law. General grade-dependent continuation on the unrestricted
interface remains unresolved. No physical cap, support restriction, stamp,
boundary state or occurrence rule is adopted.

## Construction

Use the diagnostic monotone from
[stamped return capacity](stamped_return_capacity.md):

```text
C(x) = sum over live carriers i of 2^(stamp_i).
```

For each integer M, enumerate the reachable active states with C<=M. A state
retains every carrier stamp, same-owner relation and causal comparison among
live owners. Carrier names and the inactive archive are quotiented out.
The canonicalizer minimizes the stamped relation matrix over all live-carrier
permutations. Transition multiplicities are retained.

Let `A_M(x,y)` count unit-weight T/S/Kc/Ki/F moves from x to y that remain
inside the cutoff. Moves crossing C=M are discarded. The stationary profile
is the dominant right eigenprofile

```text
A_M phi_M = rho_M phi_M.
```

On its positive support the normalized transition is
`p(a|x)=phi_M(a x)/(rho_M phi_M(x))`. A retained enabled action whose
successor has zero profile receives zero probability, despite its positive
primitive weight. Thus strict occurrence positivity must be checked after
solving for phi, not inferred from primitive weights.

The cutoff is explicitly a killed boundary, not a finite universe, resource
law or capacity postulate. Stationarity is also an extra restriction already
known to fail on the unrestricted interface. The purpose is to expose the
support structure of this tempting approximation, not to smuggle either
assumption into the programme.

## Results

| M | Quotient states | Positive-profile states | rho_M | Fusion actions from positive states | Positive fusion successors | Source p(S) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1.000000 | 0 | 0 | 0.000000 |
| 2 | 5 | 4 | 2.695621 | 1 | 0 | 0.629028 |
| 3 | 15 | 10 | 4.960520 | 9 | 0 | 0.798408 |
| 4 | 51 | 28 | 7.937047 | 59 | 0 | 0.874009 |
| 5 | 175 | 82 | 11.643314 | 303 | 0 | 0.914114 |
| 6 | 711 | 293 | 16.138724 | 1,716 | 0 | 0.938037 |

The M=1 row discards the source split itself and is only a boundary sanity
check. The substantive pattern begins at M=2. Power iteration residuals are
below `10^-12`; positive-support row-normalization errors are below
`6*10^-13`. “Zero” means profile value at most `10^-10`; the largest fusion
profile numerator observed is approximately `5.3*10^-14`.

At every cutoff, the numerical positive support equals exactly the set of
enumerated states in which all live stamps are zero. Fusion always outputs a
positive stamp, so it exits this support. The result is not caused by losing
owner relations: all of those relations remain in the state key, and their
transition multiplicities build the profile.

## Why the source runs toward splitting

At the one-carrier, zero-stamp source, unit-weight T is a self-pattern move.
The stationary eigen-equation therefore gives exactly

```text
p_M(T at source) = 1/rho_M,
p_M(S at source) = 1 - 1/rho_M.
```

At the zero-stamp M-carrier antichain there are M transports that preserve
the anonymous active state. Hence `rho_M>=M`, already implying
`p_M(S at source)>=1-1/M`. As M grows, this regularization sends source
splitting toward probability one. The numerical values in the table converge
to the exact finite-M identities; terminal-one horizons 1,2,5,10,20,40,80
were checked separately.

This behavior is a boundary-selection mechanism. The profile favors paths
that create as many zero-stamp carriers as the artificial cutoff permits.
Fusion trades those carriers for positive stamps and can never return to the
zero-stamp sector because the candidate stamp never decreases. It is thereby
discarded by the asymptotic profile.

The calculation clarifies why a finite-cap Perron solution would have been a
false positive: it normalizes perfectly on its surviving support while
silently changing the full-support question into a no-fusion theory.

## What is and is not established

| Statement | Status |
|---|---|
| Full ownership information was retained | Yes, on the anonymous active interface |
| The finite quotient rows are representation-independent | Checked on 5,633 repeated representatives through six births |
| The dominant unit-weight profiles normalize | Yes, on their positive support |
| They define a strictly positive T/S/K/F law | No; every fusion successor has zero profile |
| Increasing M suggests a nondegenerate stationary limit | No; source p(S) tends toward one and fusion remains absent |
| Fusion is impossible in all all-depth laws | Not established |
| Arbitrary grade-dependent H_n was tested | No |
| Spectator consistency was tested for a successful law | No successful law exists here to test |

The zero-support finding does not conflict with the earlier finite two-carrier
positive control. That control imposed a different live cap and transition
matrix as an explicit model. Nor does it contradict finite-horizon terminal
normalization: those probabilities depend on the chosen terminal horizon and
cutoff and do not define one projective unrestricted family.

## Premortem

| Check, in order | Status | Note |
|---|---|---|
| 1. Analytic first | CLEAN | The C grading predicts which boundary sector can dominate; matrices test the coupled owner details. |
| 2. Observable | CLEAN | Profile support and occurrence probabilities are explicit; no geometric quantity is inferred. |
| 3. Assumptions | FLAG for adoption | Finite C killing, unit weights and stationarity are supplied diagnostic choices. |
| 4. Algorithm artifact | FLAG for physical interpretation | The no-fusion selection is explained by the artificial upper boundary. |
| 5. Scale | CLEAN for rejection | All tested cutoffs exhibit the same support loss; no continuum extrapolation is claimed. |
| 6. Alternative explanation | CLEAN | Boundary-seeking zero-stamp proliferation explains the result without new physics. |
| 7. Falsifier | CLEAN | A positive fusion successor or support outside the zero-stamp sector would falsify the observed profile claim. |

The two flags block adoption and physical interpretation. They do not block
using the calculation to reject this regularization strategy.

## Consequence for the research path

We should not continue increasing M or tune primitive weights in this
stationary construction. Its failure is structural: the cutoff creates an
upper sector, and the dominant profile selects growth toward it. A larger
matrix would sharpen a boundary artifact rather than answer the unrestricted
question.

The next honest fork is conceptual and mathematical:

1. Construct a genuinely grade-dependent projective family using an explicit
   boundary/entrance state, then test cut and spectator consistency; or
2. Strengthen locality/support requirements enough to determine whether such
   a boundary state is allowed, recognizing that this may force some
   operations to have zero support.

Either move introduces or tests a boundary-state principle. That is consistent
with the programme's repeated law/state split, but it is not derived by this
round. Another stationary eigenvector scan or another provenance decoration
is not the next move.

## Reproduction

Run `python working/support_stamped_coupled_spectral_gate.py`.
[Script](support_stamped_coupled_spectral_gate.py),
[certificate](support_stamped_coupled_spectral_gate.json): 10 checks pass.

The script enumerates 35,709 ordered histories at depth six for quotient-row
controls, constructs cutoffs through 711 anonymous states, and hashes the
upstream capacity and occurrence certificates. Numerical eigensupport is not
a formal proof about arbitrary M or arbitrary positive weights.

## Follow-up: entrance cone corrects the extrapolation

[Entrance-law classification](stamped_entrance_boundary_classification.md)
constructs a different projective tail: explicit fusion followed by a
stamp-one split comb. Every finite endpoint measure assigns the two allowed
ordered fusion prefixes probability 1/2 each, and compactness supplies an
infinite central measure in which fusion occurs. Thus the zero-fusion Perron
profiles diagnose their cutoff boundary, not a universal obstruction.
Full support and spectator consistency remain open.
