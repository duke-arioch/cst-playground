# Joint side-rejoin matching: positive local family, attachment still open

## Outcome

The previous coefficient obstruction is removed by solving the co-owned
primary synchronization weight together with the rejoin continuation.
For every fusion raw rate 0<j<1/4 there is a positive, normalized local
continuation with exactly the old I/L entry values. No isolated fitted rate
is needed. The earlier reduced matching equations, including equal K/F
potentials, remain satisfied.

This does **not** complete a growth law from original BASE. A separate native
countercontrol rejects the simple proposal to activate this local continuation
when the side becomes incomparable to both primary owners: a disjoint R
transport can enable that switch. One physical ordering then has raw product
zero and the other a positive product. Matching reduced potentials alone does
not certify an actual attachment.

| Claim | Status |
|---|---|
| Exact positive matched local interface, all 0<j<1/4 | Derived for the specified fixed-cut family |
| Earlier reduced harmonic and matching equations retained | Exact algebraic result, conditional on native entry realization |
| Fixed-cut native covariance and eventual fusion | All-depth local argument, with finite implementation checks |
| Activate fusion by the incomparable-side readiness predicate | Rejected by a native disjoint square |
| Original-BASE C_r extension with side rejoining | Open |
| Physical rate selection, full support, quantum or geometry claims | Not established |

Sources: [previous gate](side_rejoin_transfer_gate.md),
[live-branch construction](live_spectator_branch.md),
[composition theorem](native_boundary_composition_theorem.md),
[script](support_joint_rejoin_interface.py),
[certificate](support_joint_rejoin_interface.json).

## 1. Solve the coupled equations, rather than tune the rate

Retain the previous fixed cut, transport-only side carrier, post-fusion
continuation and all raw coefficients except pre-fusion primary Kc.
In particular Lambda=19/4, delta=1/4, beta=3/4, T_L=7/4, T_R=1,
Ki=3/2, T_D=delta-j and F(L,D)=j. D is incomparable to both primary
owners throughout this local pre-fusion component.

Let k denote the now-unknown Kc coefficient and c the possible common
downstream harmonic scale. Require v_I=1 and v_L=1/2, just as at the old
entry. The four harmonic rows in order C,I,L,R give:

```text
L: (2+j)/2 = 1 + j c/2                 => c=1,
I: 1+j = (3/2) v_C + j                => v_C=2/3,
R: (11/4+j) v_R = 7/4+j               => v_R=(7/4+j)/(11/4+j),
C: (15/4+j)(2/3) = k(2/3)+7/8+v_R+j/2.
```

The unique solution with those other coefficients fixed is

```text
v(j) = (2/3, 1, 1/2, (7/4+j)/(11/4+j)),
k(j) = 261/176 + j/4 - (3j)/(2(11/4)(11/4+j)).
```

This is exactly the freedom excluded in the previous test: that test fixed
k=261/176, which forced j=-25/44. There is no contradiction between the
two results. Here the law changes with j, and k is determined by matching.
These are supplied scalar growth laws, not a derived fundamental coupling.

For j>0, (11/4)(11/4+j)>6, hence k(j)-261/176>0. All other supported
raw weights and all components of v are positive for 0<j<1/4.
At j=0 the old closed harmonic component is recovered algebraically;
the positive-source resolvent argument is only used for j>0.

## 2. Positivity, normalization and local centrality

Write A for the previous pre-fusion operator with its C,C entry increased
by k(j)-261/176, and g=(1/2,1,1/2,1). Then

```text
A v + j g = Lambda v.
```

The positive-vector weighted row ratios are

```text
(A v)_i / (Lambda v_i) = 1 - j g_i/(Lambda v_i).
```

Their maximum is 1-3j/19<1: g_C/v_C=3/4 is the smallest ratio,
while the I/L ratios are 1 and g_R/v_R>1. Thus the resolvent converges,
the h-transform normalizes, and fusion occurs almost surely. This holds
for the whole open rate interval, not just the rational controls.

The change to Kc does not break the local raw squares. Kc consumes L and R;
its disjoint supported actions are D and B transport, which leave the
coefficient unchanged. Fusion consumes L and D; its disjoint R and B
transports retain their coefficients. The original fixed-cut support argument
and endpoint telescoping remain valid. No preparation event has been moved
across the fixed cut in this claim.

## 3. What the upstream equations actually establish

The left-advance pullback samples only I and L:

```text
U_L v(j) = (v_L,v_I,v_L,v_I) = (1/2,1,1/2,1).
```

It is the old X pullback and the Y pullback. Consequently the reduced
K/F cross sources stay equal; the old K and F potentials still agree;
the D source (1+r)h_K and the Y delayed-split source stay unchanged.
The ungrafted X entry also sees the same I/L pair. The script independently
checks all 16 reduced D/K/F/Y harmonic rows for each of four rate controls.

These are transfer-data statements, not a certificate that the local
interface accepts every native output of the old entries. The preceding
model also has different side support (an arbitrary unary T/S forest),
whereas this local component has one transport-only side carrier. Its
activity rates are not automatically compatible across an attachment.
No old full-prefix C_r certificate is re-counted as a certificate of the
new model. The composition theorem requires native realization in addition
to these algebraic equations.

## 4. A concrete failure of the naive attachment switch

From BASE take the six native births

```text
S_C, S_(S0(C)), T_(S0(S0(C))), T_(S1(S0(C))),
Ki(A,B), F(A,S0(S0(C))).
```

Write the resulting primary and side names as L and D, and R=S1(C).
L and D have incomparable owners, so F(L,D) is already legal. Both are
above R's owner, so D is not incomparable to R. A transport T_R makes
D and R incomparable. It consumes no input of F(L,D).

Suppose a proposed rule gives fusion raw weight j only when D is
incomparable to both primary owners, and zero otherwise, with R transport
raw weight 1 on either side. The disjoint square has products

```text
F(L,D) then T_R: 0,
T_R then F(L,D): j.
```

Both physical orderings exist. Positive endpoint harmonic factors cannot
repair a raw zero-versus-positive discrepancy. This refutes that specific
readiness attachment, not the fixed-cut continuation and not all possible
attachments. It is why this round stops before a full growth implementation.

## 5. Exact checks and scale

Eight checks pass, including 64 upstream reduced harmonic rows, 224 native
fixed-cut rows, 12,246 disjoint squares (10,483 zero-weight), and 56 equal
presentations of the seven-birth fusion/reconvergence fixture after the cut.
At j=1/8 each fixture history has conditional mass 504/893871739.
The earlier unadjusted-Kc row is retained as a failing control.

For j=1/8, k=1097/736 and v_R=15/23. The change in the conditional Kc
probability at a co-owned primary state is 61/38456, approximately 0.001586
(0.159 percentage points). It is a change of the supplied law, not a large
physical-effect claim. Four rational rates validate the implementation;
the general interval and uniqueness within the named ansatz follow from
the displayed equations.

Reproduce from the project root:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_joint_rejoin_interface.py
```

The JSON certificate hashes the script and six imported source modules.

## 6. Premortem and decision

| Check | Status | Note |
|---|---|---|
| 1. Analytical test first | CLEAN | Four equations solved before a native census |
| 2. Observable well-defined | CLEAN | Scalar harmonic entries and marked native history weights, not an emergent spacetime observable |
| 3. Smuggled assumptions | CLEAN for local result | Fixed-cut incidence type, transport-only side and supplied raw-rate family are explicit |
| 4. Physical vs artifact | FLAG for naive attachment | A disjoint event enables the proposed readiness switch; do not implement that global rule |
| 5. Effect size | CLEAN | Exact probability change stated without a macroscopic interpretation |
| 6. Simplest alternative | CLEAN | Solving a free coefficient explains the repair; no unique-physics interpretation |
| 7. Falsifiability | CLEAN | Wrong-row and native zero-square countercontrols are explicit |

The premortem's flag stops promotion to a global growth model. The
documentation pass keeps that limitation alongside the positive algebraic
result, rather than burying it behind passing checks.

The next distinct problem is native attachment: classify the reachable
three-carrier owner relations at the post-cross interface, including those
outside this prepared cut, and solve their transitions and entry pullbacks
jointly. Do not activate a restricted component using a predicate that a
disjoint event can change. This is a causal-interface problem, not another
fusion-rate scan. The original protected boundary condition remains the
target; it has not been weakened or proved for this new continuation.

Follow-up: [the complete three-carrier interface](three_carrier_rejoin_interface.md)
removes the readiness switch and closes both graft placements. Fifteen
reachable owner types reduce exactly to twelve causal-release states; the
eight-state post-cross sector is only a subcase. A block argument gives a
positive all-rate continuation, but actual cross and graft entries disprove
unchanged pair-only matching. No original-BASE C_r extension follows yet.
