# Side rejoining: positive local continuation, failed unchanged entry matching

## Result and scope

A side carrier can fuse back into the primary pair in a positive, normalized,
central scalar continuation from a fixed prepared cut. Subsequent primary Ki
and Kc remain supported. However, the particular proposal of converting part
of the side's transport budget into fusion **cannot preserve the old two
entry weights**, for any positive fusion rate, with the other specified raw
weights and post-fusion continuation held fixed. Even a common rescaling of
the downstream harmonic potential cannot repair it.

This is not a general obstruction to rejoining, nor an original-boundary
C_r extension. It separates local existence from compatibility with an
already matched surrounding construction. The proof covers the entire
candidate rate family; the finite census checks its native realization.

Sources: [preceding live branch](live_spectator_branch.md),
[composition theorem](native_boundary_composition_theorem.md),
[exact script](support_side_rejoin_transfer.py), and
[certificate](support_side_rejoin_transfer.json).

## 1. Fixed cut and candidate law

Starting from the original four-node BASE, fix these seven preparation births
pointwise: S_C; S_(S0(C)); T_(S0(S0(C))); T_(S1(C)); T_(S1(S0(C)));
Ki(A,B); F(A,S0(S0(C))). At this cut the carriers are:

- primary L = F(A,S0(S0(C)));
- primary R = S1(C);
- side D = S1(S0(C));
- remaining core carrier B.

D's owner is incomparable to both primary owners. This stays true under
primary transports and synchronization and side transport until D fuses.
The candidate side is transport-only: it does not retain the preceding
law's arbitrary unary T/S forest. This is a replacement continuation, not
conditioning that forest on never splitting.

Use relation order (C,I,L,R): co-owned, incomparable, L later than R,
R later than L. Hold fixed Lambda=19/4, delta=1/4, beta=3/4 and pre-fusion
primary raw weights T_L=7/4, T_R=1, Kc=261/176, Ki=3/2. The primary operator is

```text
M = [261/176,    0,  7/4, 1]
    [    3/2, 11/4,    0, 0]
    [      0,    1,  7/4, 0]
    [      0,  7/4,    0, 1].
```

The old side and B contribute (delta+beta)I=I. Thus A_0=M+I has
positive harmonic vector h_old=(2/3,1,1/2,7/11) at Lambda.

For 0<j<delta, replace side T's raw weight delta by delta-j and add
native F(L,D) with raw weight j. B transport keeps raw weight beta.
After fusion, the output is the new L, D disappears, and restore the
ungrafted X continuation: T_L=2, T_R=1, primary synchronization=3/2,
B transport=beta, with h_after=(2/3,1,1/2,2/3) and the same Lambda.

Fusion advances L. Its pullback is U_L f=(f_L,f_I,f_L,f_I), so

```text
g = U_L h_after = (1/2,1,1/2,1),
A_j = A_0 - j I,
v_j = (Lambda I - A_j)^(-1) j g.
```

## 2. All-depth local existence

A_j h_old=(Lambda-j)h_old. Since A_j is nonnegative and h_old is
strictly positive, its h_old-weighted norm divided by Lambda is
(Lambda-j)/Lambda<1. The resolvent converges; jg>0 implies v_j>0.
The h-transform therefore gives normalized positive supported rows.
The probability of remaining in the pre-fusion component tends to zero:
the finite positive vectors v_j and h_old bound one another and the
remaining mass decays geometrically. Fusion occurs almost surely.

Native disjoint raw squares commute. Fusion consumes L and D; the only
supported disjoint actions are R and B transport, whose weights do not
change. Primary synchronization shares L with fusion. Other supported
disjoint pairs have constant raw weights. Unsupported S and other joins
do not acquire support across an independent event. The fused token and
archive identify the continuation phase without choosing a presentation.
Endpoint h factors telescope, giving equal weights on disjoint swaps and
hence on presentations of the same marked endpoint after the fixed cut.

These arguments establish an all-depth local continuation. They do not
permit moving any of the seven preparation births across that cut under
this new law, or assert the old protected Ki/F ratio from BASE.

## 3. Exact unchanged-interface obstruction

The old entry maps sample I and L. Keeping their pullbacks unchanged requires
v_I=1 and v_L=1/2. Allow h_after to be multiplied by any positive scalar c.
The L row reads

```text
(2+j) v_L = v_I + j c/2.
```

The required entries force c=1 whenever j>0. Then the I row gives v_C=2/3,
and the R row gives v_R=(7/4+j)/(11/4+j). Comparing the C row with the old
harmonic equation requires

```text
v_R - 7/11 = j/6.
```

But the R solution gives exactly

```text
v_R - 7/11 = j / [(11/4)(11/4+j)].
```

For j>0 these imply (11/4)(11/4+j)=6, or **j=-25/44**.
This contradicts positivity. No positive rate in the candidate family
preserves both old entry weights, even with downstream scalar alignment.

At j=0, A_0 retains its closed harmonic component: the resolvent is singular
and there is no positive fusion source. This is not a missing positive-rate
solution, nor a justification for identifying a chosen zero-rate harmonic
normalization with the fixed-terminal-scale limit as j approaches zero.

## 4. Exact finite controls

The script uses rational arithmetic, not fitted tolerances. Four rate
controls give the following residual after aligning the I entry to 1:

| Fusion raw rate | L entry minus 1/2 | Weighted contraction |
|---|---|---|
| 1/100 | 2650/85911237 | 474/475 |
| 1/16 | 37/185097 | 75/76 |
| 1/8 | 122/294631 | 37/38 |
| 1/5 | 845/1234222 | 91/95 |

At j=1/8 the defect is approximately 0.000414. Exact failure of the contract
is not evidence of a large observable effect. These rates are controls,
not a tuning scan or selected physical constants.

Eight certificate checks pass: 896 normalized native rows and 48,984 disjoint
squares, including 41,932 zero-weight squares. The seven-birth fixture
T_D,T_L,F(L,D),T_R,Ki(merged,R),Kc(merged,R),T_B has 56 presentations
after the fixed preparation. Each has conditional history mass
150584616/263362324333309. These finite checks validate the implementation;
the all-rate obstruction and all-depth continuation follow from the algebra.
The certificate records SHA-256 hashes for its six source modules.

Reproduce from the project root:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_side_rejoin_transfer.py
```

## 5. Premortem and next decision

| Risk | Resolution or retained limitation |
|---|---|
| Treat interacting D as an independent delta I contribution | Removed: fusion is an explicit exit with pullback U_L |
| Infer global consistency from normalized local rows | Rejected: old entry matching is tested separately and fails |
| Hide assumptions in a no-go statement | Fixed primary rates, transport-budget conversion, fixed post-fusion law and old entry values are essential hypotheses |
| Mistake finite depth for a theorem | Contraction and disjoint-square argument are separate from the finite census |
| Repair an exact failure by a rate fit | Algebra excludes every positive rate in this family |
| Overstate a small residual | Exact defect reported; no macroscopic interpretation |
| Confuse auxiliary raw weights with physical charges | All quantities here specify scalar probability laws, not decoration-charge dynamics |

The premortem kept the unchanged-interface test separate from local existence.
The documentation pass keeps both conclusions beside their assumptions.

Do not extend this rate scan. The next useful question is joint interface
feasibility: which primary continuation weights and earlier entry maps can
change together while preserving the original protected boundary contract?
First formulate that finite algebraic problem and its native-square constraints;
only implement a larger growth family if it passes. A more general side
history may require extra causal interface data, but this cut's invariant
already permits a four-state local reduction, so larger state space is not
itself a proved necessity. No full-support, physical law selection, CP lift,
geometry or QG conclusion follows from this gate.

Follow-up: [joint interface matching](joint_rejoin_interface_gate.md) removes
this fixed-coefficient obstruction by solving primary Kc together with the
continuation. It yields a positive interval with unchanged I/L entry data,
but does not certify native attachment to the original growth law. A simple
readiness switch fails a disjoint raw square. The present negative theorem
retains its fixed-Kc hypothesis and is not contradicted by that repair.
