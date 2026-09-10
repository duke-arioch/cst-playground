# Joint descendant activation: valid terminal laws, incompatible earlier graft

Date: 2026-09-09. Exact finite obstruction for a stated continuation family;
no change to the runnable atomic baseline.

## Result

Allowing joint choices over all descendants does **not** produce a positive
two-decision activation law under the tested cross-matching and ordinary-
release contract. This strengthens the
[previous one-selected-child obstruction](activation_preparation_and_inheritance_gate.md):
we no longer assume that only one child can inherit the opportunity.

All four terminal outcome configurations admit valid
[pending-contact continuations](joint_pending_contact_completion.md).
The difficulty is attaching them consistently to the two earlier independent
Ki/F events. Single-release comparisons constrain their endpoint marginals;
two-release comparisons then exclude the extra two-contact correlations.
The remaining priors force incompatible pre-completion activity responses.

This is not a universal obstruction to joint activation. The new theorem
retains cross-only pending matchings, the old native profiles and routing,
and immediate ordinary continuation for released contexts. Altering these
is outside the theorem. Searching additional priors inside this same family
will not repair the failure.

## 1. The complete test contract

Begin with two paired contexts A=(A0,A1), C=(C0,C1), budgets a,b>0,
whose four input owners are mutually incomparable. Other contexts, if any,
are ordinary spectators with total budget 1-a-b.

Require:

1. An undecided context offers its native active Ki/F pair, with arbitrary
   positive scalar coefficients subject to operator normalization. Its Ki
   makes two singleton contexts of half budget; F makes one singleton of
   the full budget. No other operation is added to that undecided context.
2. Descendants waiting for the other context's decision offer S. Before
   both decisions have occurred there are no additional sibling pending
   contacts. A released descendant's outputs immediately use the ordinary
   instrument with their inherited nominal budget.
3. After both decisions, use the existing pending-matching process, with a
   common supplied 0<p<1 and an arbitrary prior on **cross-family** matchings.
   Empty matchings and two-edge matchings are permitted where possible.
   No symmetry or preferred child is imposed.
4. All independent native event orders must have matching full continuations,
   including histories that release descendants before the other decision.
   Merely specifying an order-independent terminal prior is insufficient.

The four terminal native outcomes are:

| A outcome | C outcome | Singleton descendants | Possible cross pairs | Maximum pending cross edges |
| --- | --- | --- | ---: | ---: |
| F | F | 1 + 1 | 1 | 1 |
| F | Ki | 1 + 2 | 2 | 1 |
| Ki | F | 2 + 1 | 2 | 1 |
| Ki | Ki | 2 + 2 | 4 | 2 |

The last row is the genuinely new joint possibility: two pending contacts
can coexist without sharing an endpoint. We test it rather than exclude it
by assumption.

## 2. What a balanced native decision requires of later release histories

The active effects on an undecided pair are I+G/4 and I-G/2, with G=g tensor g.
No other offered local branch cancels G, so its scalar coefficients must
have ratio 2:1, both before and after a disjoint release history.

For one disjoint event, write the decision coefficients as 2f,f at the
source and 2g,g after the event. Let the event have source coefficient c
and coefficients u,v after the two decision outcomes. The two squares give

    2f*u = c*2g,
     f*v = c*g,
    hence u=v for f>0.

The same argument applies to a positive word of disjoint releases: commute
the decision across that word, retaining the native records. Its scalar
history probability must be equal after Ki and F. This does not equate the
quantum probabilities of Ki and F themselves; each comparison retains the
same event's native map in both orders.

## 3. Single releases constrain marginals but do not settle joint consistency

In a terminal pending matching, let r_i be the probability that waiting
endpoint i is matched. Its S coefficient is m_i(1-p*r_i). Thus the previous
identity requires r_i to be unchanged when the *other family's* outcome
changes from F to Ki.

Let R be the FF prior's probability of its sole cross edge. The unchanged
single-endpoint marginals imply that the expected number of cross edges is
R in all four outcome priors. In particular, if A split, its two endpoint
marginals r_0,r_1 sum to R, irrespective of C's outcome. This permits
asymmetric child probabilities.

It does not yet rule out a KK prior with some probability on two edges and
compensating probability on the empty matching. Such a prior can have the
same endpoint marginals, and even the same individual edge marginals, as a
prior containing exactly one edge. The next comparison distinguishes them.

## 4. Two releases expose the joint obstruction

Suppose A split into two waiting children of budgets m_0,m_1. Let t be the
probability that both children are matched. Because edges are cross-family,
releasing A0 never deletes A1's edge. The exact consecutive-release weight is

    P(S_A0 then S_A1)
      = m_0*m_1 [1-p(r_0+r_1)+p^2*t].

After C chose F, at most one A child can be matched, so t=0. The C decision
must also commute across the entire two-release word. Its two outcomes have
already been forced to share r_0,r_1. Equality therefore requires

    m_0*m_1*p^2*t_KK = 0.

All three prefactors are positive: t_KK=0. Every two-edge cross matching in
KK matches both A children, so all its probability must vanish. The same
conclusion follows by exchanging A and C.

This restriction is derived from full continuation compatibility. The
two-edge terminal law itself is perfectly valid at its supplied boundary.

### Exact correlated countercontrol

For equal family budgets 1/2, give KK probability 1/2 on the empty matching
and 1/4 on each of its two perfect cross matchings. Every child is matched
with probability 1/2; every cross edge has marginal probability 1/4. These
are also the marginals of the uniform prior on four single cross edges.

Compare against KF's uniform prior on its two single cross edges. At p=1/2,
each A child has budget 1/4, and:

    either single A release: 3/16 in both outcome continuations,
    both A releases in KK:  5/128,
    both A releases in KF:  1/32 = 4/128.

The exact defect is 1/128. Within each terminal law the two releases commute
correctly. The failure is their incompatibility with the balanced earlier
C decision, not an internal defect of either terminal process.

## 5. All remaining priors still force incompatible responses

The priors now contain only zero or one cross edge, with common total edge
probability R. Retain arbitrary asymmetric child marginals; do not reduce
them to a chosen-child ansatz.

### One waiting endpoint

After F_A, A is a waiting singleton of budget a. Let y_F be C's combined
Ki/F coefficient and x be A's release coefficient. Ordinary restoration
after release gives

    x+y_F=a+b,
    y_F*a(1-p*R)=x*b.

Thus

    y_F=H(a,b,p*R),
    H(x,b,z)=(x+b)*b/(x+b-x*z).

### Two waiting endpoints

After Ki_A, write m=a/2 and r_0+r_1=R. Let y_K be C's combined coefficient.
After releasing A0, the remaining A1 edge probability is
r_1/(1-p*r_0), by the required terminal pending posterior. The analogous
statement holds with 0 and 1 exchanged. Ordinary restoration of the released
context and the one-waiter equations consequently fix

    y_0=H(m,b,p*r_1/(1-p*r_0)),
    y_1=H(m,b,p*r_0/(1-p*r_1)).

The two release/C squares and normalization at the two-waiter boundary give

    y_K=(a+b)/[1+m(1-p*r_0)/y_0+m(1-p*r_1)/y_1]
       =H(a/2,b,p*R).

The last equality is checked symbolically for independent r_0,r_1. No
endpoint symmetry, rate fit, or latent selected-child construction is used.

### Contradiction at the original two-pair boundary

The balanced A decision must commute with either C decision, requiring
y_F=y_K by section 2. Instead,

    y_F-y_K
      = a*b^2*p*R / [(a+b-a*p*R)(a+2*b-a*p*R)] > 0

whenever contact has positive weight R>0. Every denominator is positive
for the stated domain. There is therefore no positive-contact graft in this
family. Arbitrary positive source coefficients cannot remove the mismatch.
At R=0, the ordinary noncontacting continuation is the consistent control.

This is a finite obstruction at two decisions and their release descendants,
not an argument requiring indefinitely many fissions or a simulation limit.

## 6. What must change, and what the theorem does not say

Joint terminal correlations were not enough. Two-release histories constrain
them, and immediate ordinary restoration then fixes incompatible intermediate
activities. At least one load-bearing part of that contract must change.

Possible changes outside this theorem include:

- A released branch retaining a coupled continuation rule instead of
  immediately returning to its ordinary instrument and activity allocation.
- Additional compatible events while the other family is still undecided,
  such as sibling reunion opportunities. Their own support-zero and history
  comparisons must be included; they cannot simply be added at the end.
- Different routing or native instruments, with their assumptions explicit.

The first option is the next focused diagnostic: release is already a real
recorded event, but the tested rule made the released context's subsequent
activity independent immediately. Retaining the event log does not by itself
retain a coupled *continuation law*. Test whether that immediate-restoration
requirement can be relaxed in a complete construction, with unchanged physical
charge maps and no deletion of records.

This is a research direction, not an accepted fix. A locally repaired rate
or a normalized successor row is not sufficient; the full future joins must
still pass. No self-renewing network or emergent geometry is established.

## 7. Verification and interpretation safeguards

[Verifier](support_joint_descendant_activation_gate.py) and
[exact certificate](support_joint_descendant_activation_gate.json).

Fifteen diagnostic checks pass, including expected rejection of the proposed
graft. This is not a passing certificate for a new activation dynamics.

Thirty-three valid terminal-law fixtures cover all four outcomes, unequal
budgets, positive contact controls, and the correlated two-edge countercontrol.
They check 1,041 disjoint native squares: 326 positive and 715 zero, including
eight positive two-cross-contact squares, and 76 balanced active pairs.
These are positive controls for the terminal laws only.

All four native Ki/F birth-order classes are checked on 26,244 input columns
with old records retained. These map controls use the ordinary source's
scalar weights; they demonstrate that native map commutation is not the
cause of failure. They do not supply coefficients for the excluded graft.

The symbolic argument checks the two-release occupancy term, the general
asymmetric two-waiter response, and the final positive gap. Prior certificates
and their directly listed source hashes are verified; the native charge and
positive-root audit is rerun. Previous full censuses are not rerun.

| Premortem check | Status | Reason |
| --- | --- | --- |
| Analytical first | CLEAN | Release identities and the response gap precede any population simulation |
| Defined observable | CLEAN | Exact native release cylinders and full continuation comparisons |
| Declared assumptions | CLEAN | Cross-only priors, common p, early menus and ordinary restoration are explicit |
| Order artifact | FLAG for proposed graft; stopped | Valid terminal laws fail the required earlier balanced-decision comparisons |
| Effect size | CLEAN | Exact 1/128 countercontrol and a strictly positive symbolic gap |
| Simpler explanation | CLEAN | The old restoration contract explains the obstruction without geometric claims |
| Falsifiability | CLEAN | A positive graft satisfying every stated row, release and profile condition would contradict the explicit certificate |

The premortem prevents valid terminal correlations from being mistaken for
a complete activation process. The documentation skill separates the
positive terminal checks from the rejected earlier graft.

Run from the repository root, without Python -O:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_joint_descendant_activation_gate.py
```
