# A pointed, single-question successor protocol

## Status and purpose

This is an **experimental conditional completion**, not an adopted CST growth
law. It fills the interfaces identified by the
[C64 successor audit](c64_successor_interface_audit.md): a located control,
an updated question state, and a complete CP family on each reachable child.
It keeps C64's fifteen-state memory and its response coefficients. It does
not identify that memory with the full decorated-causet carrier elsewhere in
the programme.

The deliberately modest question is whether those interfaces can be supplied
consistently at all, before trying to select them from principles.

## Declared inputs—not derived conclusions

1. Start with the old eight-event `K_(2,6)` base `B`, and **mark one top `t_j`**
   as boundary data. The six choices transform together under relabeling; no
   canonical choice on an unmarked symmetric base is claimed.
2. Prepare exactly one anchor arm `x` above `{a,b,t_j}` and one observer `o`
   above `B`. Either preparation order is allowed. The mark names the reserved
   arm's base, not information learned from a later spacelike `x`.
3. Apply C64's publication instrument once at `o`, with its chosen hazard `p`.
   Retain the orthogonal record `r` (no publication or support `T`). The live
   quantum memory starts at `o`; the initial question is pending.
4. Give that question a **single successor owner**. While pending, an unlinked
   response keeps it pending at the new owner, and a linked response settles
   it. Once settled, extend the owner chain by identity transport only. No
   fresh question, extra observer, or replacement anchor is automatically
   created.
5. Use either C64's coherent square-root instrument or its record-controlled
   scalar instrument. They are two alternative protocols, not two pieces of
   an unproved merged law.

Preparation readiness and the reserved arm are part of this finite protocol.
They are not a derived local scheduler. Although every quantum control lies
in the response precursor, this does **not** certify arbitrary-parent Bell
causality, refoliation among competing active questions, or autonomous growth
from an empty causet. The initial mark, the single-owner policy, retry policy,
and settled identity channel are additional inputs.

## State and location of its parts

For each retained history the state consists of

```text
(causet C, marked base/context, reserved arm x,
 owner v, pending/settled flag, observer record r, outcome history;
 live quantum memory M_v = C^15).
```

The old support context is retained explicitly even when it is no longer the
whole current parent. The mark is located at `t_j`; it is readable at `o` and
at every response descendant. The observer record is located at `o`, with
read access in its causal future. The quantum memory is **transported**, not
cloned, from owner to successor. There is not a second surviving live copy at
each old owner. The earlier classical/orthogonal outcome records remain in
the archive; a published `T` is not substituted for the later live state.

Different retained histories give orthogonal output summands. Branch maps
below are linear maps `M_v -> M_w` into those summands. Keeping all summands
defines an isometry for a pure input; reading the outcome labels gives a CP
instrument. No interference between distinct final geometries is inferred
merely from this dilation.

## Actual append and context update

Let `D(v)` denote the inclusive causal past of the current owner. It contains
`B`, `o`, and the previous owner chain. In a pending state `x` is not in
`D(v)`; in a settled state it is. Use the following declared outcome support:

| Input flag | Outcome | New event's precursor | Memory map | Output flag |
|---|---|---|---|---|
| pending | defer | `D(v)` | `A_r` | pending |
| pending | join | `D(v) union D(x)` | `B_r` | settled |
| settled | carry | `D(v)` | identity | settled |

The new event becomes the unique owner. The mark, reserved arm, and observer
record are unchanged. Every row uses a down-set. A settled descendant is
necessarily above `x`; no unlinked outcome is offered there. This is a new
context-sensitive support rule, **not** deletion followed by renormalization
of C64's old two-outcome instrument.

For coherent response,

```text
A_r = sqrt(I-E_j),   B_r = sqrt(E_j),
E_j = I/2 + epsilon (|u_in><u_out| + h.c.).
```

For feedback,

```text
A_r = sqrt(1-q_r) I,   B_r = sqrt(q_r) I,
q_r = q_no, q_in, or q_out,
```

using the retained `r` and marked `j`. In particular, the unlinked branch
does not have to inspect a spacelike anchor to discover `j`. The join branch
attaches the predeclared arm; choosing that candidate arm is still part of
the stipulated protocol, not a demonstrated local arm-discovery algorithm.

## Completeness before any computation

On a pending parent, `A_r^* A_r+B_r^* B_r=I`. On a settled parent there is
one branch with effect `I`. Consequently every reachable parent has a
complete instrument, without state-dependent normalization.

After `N` owner appends, the exhaustive histories are: first join at `k`,
`1<=k<=N`, or still pending. Conditional on `r`, their maps are

```text
J_(k,r) = B_r A_r^(k-1) K_r,
J_(pending,r) = A_r^N K_r.
```

The carry operations after a join are identity. Telescoping gives

```text
sum_(k=1..N) (A_r^*)^(k-1) B_r^* B_r A_r^(k-1)
  + (A_r^*)^N A_r^N = I.
```

Summing over every observer record using `sum_r K_r^* K_r=I` proves
finite-cylinder normalization for every `N` and every input state. This
identity requires neither an empirical fit nor a selected state. All previous
history labels are retained, so successor maps do not collapse two distinct
input summands. This also makes their coherent direct-sum dilation isometric.

For the displayed coefficients, remaining-pending probability is bounded by
`0.9^N` for coherent response and `0.8^N` for feedback. Thus unlimited retries
eventually join with probability one **in these strictly positive examples**.
At a permitted endpoint where `E_j` has a zero eigenvalue, a dark input can
remain pending indefinitely. Eventual joining is not a consequence of causal
transitivity or conservation alone.

Attempt number `N` indexes this protocol's owner chain. It is not a derived
physical clock. The process's long chain and absorbing join are consequences
of the stated rules, not emergent dimension, geometry selection, or gravity.

## Premortem before implementation

| Check | Status | Reason |
|---|---|---|
| Analytical test first | CLEAN | The telescoping identity and down-set argument above precede the finite tests |
| Observable well-defined | CLEAN | Join positions distinguish causal relations at fixed owner-chain length; no metric is inferred |
| Smuggled assumptions | CLEAN | The mark, readiness, single owner, retry and carry policies are named experimental inputs |
| Physical vs algorithmic | CLEAN | Only preparation-order and inert-spectator covariance are claimed for this scheduled protocol |
| Effect size | CLEAN | Finite branch weights and positivity bounds are testable; no macroscopic claim is planned |
| Simplest alternative | CLEAN | This is a monitored absorbing process on a prescribed causal support, not a newly derived physical mechanism |
| Falsifiability | CLEAN | A non-down-set output, unavailable control, incomplete parent map, lost record, or failed declared square rejects the construction |

All seven checks are clean for this limited interpretation.

## Executed results

Run `python working/support_c64_pending_context_process.py`.
The [certificate](support_c64_pending_context_process.json) passes **18/18
checks**. Actual successor trees were enumerated through four response
events for both mechanisms and all five original C64 hazards, retaining all
16 observer outcomes even when some have zero weight. The fourth cylinder
has 80 record-resolved branches: 16 records times four possible first-join
positions plus the still-pending outcome.

The worst cylinder-completeness residual is `3.553e-15`. The old first-step
geometries and response are recovered. All 720 marked top permutations were
checked for the local operators (all record labels and both mechanisms),
with explicit two-step coherent path/geometry comparisons. The largest
covariance residual is `1.887e-15`. Both observer/anchor preparation orders
and inert-spectator insertion squares close. These checks do not compare
two competing nontrivial question owners; the specified protocol has only
one.

At the original uniform input and hazard `p=1/2`:

| Response | Join on first attempt | Joined by fourth attempt | Still pending after fourth |
|---|---:|---:|---:|
| Coherent | 0.688561808 | 0.941614016 | 0.058385984 |
| Published-record feedback | 0.500000000 | 0.866400000 | 0.133600000 |

The five possible first-join/pending histories at fixed depth have distinct
relation counts, hence distinct unlabeled causal orders. The numerical
difference is an example under the chosen rules, not a prediction selected
by the programme. The two local validation controls reject an erased mark
and an attempted reset of a settled question. Separately, the permitted
coherent endpoint `epsilon=1/2` has a zero-effect eigenstate with survival
`0.9999999999999953` after 16 retries. That independently checks the caveat on
any universal eventual-joining claim.

## What is now closed, and what is not

There is a useful additional limitation. For this fixed-effect retry
protocol, let `E_j=sum_lambda lambda P_lambda` and
`w_lambda=Tr(P_lambda Phi_p(rho))`. Then its geometry-only distribution is

```text
Pr(first join at k) = sum_lambda w_lambda lambda (1-lambda)^(k-1),
Pr(pending after N) = sum_lambda w_lambda (1-lambda)^N.
```

Feedback has the same form with rates `q_r` and weights
`Tr(K_r rho K_r^*)`. Thus the observed geometry law has a classical mixture
of geometric waiting times. The executable checks this formula against all
enumerated outcome weights. This does not make the full retained quantum
memory classical, or establish a common hidden-variable description for
other incompatible instruments. It does prevent this fixed-question test
from being sold as irreducibly quantum geometry dynamics.

The **single prepared question** now has an explicit input/output carrier,
located pointer, retained observer record, legal successor menu, unique live
memory owner, and normalized maps for every subsequent owner step. That is
a constructive conditional assembly result, not merely a statement that
positive effects exist. The arbitrary-depth normalization follows from the
telescoping argument; the machine census is only depth four.

However, the geometry is a prescribed owner chain with a possible join to one
prepared arm. The protocol does not generate its own inventory of candidate
questions or decide how new independent activity begins. Its consuming and
retaining event roles have precise meanings here, but those meanings are
stipulated. No question-replacement mechanism, multiple-owner memory split,
general eligibility kernel, CSG law, or all-causet decoration transport has
been imported implicitly.

The next assembly issue is therefore **creation and allocation of questions
and their quantum memory**, not another optimization of the old response
weights. Any next construction must say whether it uses a supplied finite
inventory or generates new questions, and must not duplicate a live quantum
memory when it creates independent owners. Existing conservation/carrier
results should constrain that interface before interpreting its geometry.

This experimental completion is linked from the programme ledger but adds
no theorem identifier or prediction count and is not adopted as fundamental
dynamics.

The subsequent [resource audit](fresh_question_resource_audit.md) finds an
existing supply of new edge factors and relative holonomy alternatives, but
not an automatic allocation of independent C64 payloads. Its two-spacelike-
birth control locates a joint cycle outside either newborn's causal past.
The proposed next interface stays on the native edge carrier and delays its
declared read to a common future.
