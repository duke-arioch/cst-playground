# Original-boundary matching with one live side branch and rejoin

## Result

There is a positive normalized central scalar supporting law from the
**unchanged original BASE** that preserves the protected original Ki/F
ratio and supports one side-producing graft, child release, side fusion,
and subsequent primary reconvergence. The graft can precede or follow the
core cross. On the F branch, side fusion can precede or follow its real
delayed split. These are complete histories from BASE, not histories
conditional on a prepared cut.

The essential repair is joint backward matching: the F partner retains the
causal-release information, and the earlier continuation weights are solved
again. The old pair-only entry weights are not reused. This closes the
restricted one-side-rejoin attachment problem posed by the preceding gates.

This is an existence result within a supplied scalar law family. It does
not preserve the entire old measure, recover its arbitrary unary side forest,
select fundamental coefficients, establish full support, or supply a CP/
quantum-gravity theory.

| Claim | Status and certificate |
|---|---|
| Original protected ratio for every supported undecided-core history | Derived from equal K/F potentials; checked on all 20 reachable undecided interface types |
| Live side birth and rejoin in both core branches | Native positive complete fixtures, with both graft placements |
| Normalization and arbitrary-depth continuation | Positive harmonic equations and strict finite-block resolvent certificates |
| Independence of disjoint event presentation | Complete live-owner quotient and raw/normalized native squares, including zeros |
| Side forest or repeated grafts | Not included; legal zeros remain |
| Unique dynamics, physical decoration selection, geometry or QG | Not established |

Sources: [twelve-state interface](three_carrier_rejoin_interface.md),
[older asymmetric matching](asymmetric_boundary_matching.md),
[composition theorem](native_boundary_composition_theorem.md),
[implementation](support_rejoin_original_boundary.py),
[exact certificate](support_rejoin_original_boundary.json).

## 1. Fixed boundary and the actual support

BASE is still the four-node state with original carriers A,B,C. A,B are
the original incomparable input versions protected by C_r. The first
spectator split is S_C. A single additional S_L may create primary child
S0(L) and side child S1(L); the latter only transports until its eventual
fusion with the primary child. All old events and decorations remain in
the marked archive.

The phase names have their previous meanings:

- D: the original A/B choice has not occurred;
- K: original Ki occurred, leaving separately usable core carriers;
- F: original F occurred, leaving its fused core carrier;
- X: K's core/primary cross has occurred, or Y's delayed split has occurred;
- Y: F's core/primary cross occurred, but its delayed split has not.

Each phase additionally distinguishes no graft yet, side present, and
graft already used with side fused away. These statuses are recoverable
from the native marked history; disjoint presentations do not select a
different status. A new graft is not permitted after the first has been
used. Y's S_L has the unambiguous role of the delayed core split, not a
second possible hidden interpretation as a side graft.

Main supplied values are r=2, j=1/8, graft raw rate sigma=1/4,
delta=1/4, core transport shares gamma=1/4 and beta=3/4, Lambda=19/4.
The side transport raw weight is d=delta-j=1/8 in **every** phase where
the side exists. Keeping it the same across the core cross and Y split
is essential: those events are disjoint from a side transport.

The side can fuse only in X or Y, and only when its actual input owners
are incomparable. No disjoint-carrier readiness switch is used. Before
the core cross, side fusion remains a legal zero where natively available.
This restriction is compatible with the cross because the cross and the
future side fusion both consume the primary lineage.

## 2. The release-aware F partner

The prior X-with-side law is retained. In its both-advanced sector let

```text
v = (2/3, 1, 1/2, (7/4+j)/(11/4+j)),
```

in primary order C,I,L,R, and let z be its L-only-advanced potential from
the preceding resolvent. Its other release sectors remain part of the
complete twelve-state interface, including the neither-advanced output
of an actual new graft.

For Y with side present, use raw T_L=3/2, T_R=1, T_D=d,
delayed S_L=1 and side F=j when legal. After Y's side fusion the previous
no-side Y continuation is used; its delayed S is still a real event.
After Y's delayed S with the side present, the result is the X-with-side
continuation. Therefore both orders have native realizations.

The remaining two synchronization coefficients must match the active and
L-only entry fibers simultaneously. Put

```text
rho = (5/2+j)/(7/2+j),
zeta = ((5/2) z_I + d rho)/(Lambda-1),
c = [(5/2)z_L + zeta - (3/2)z_C((5/2+j)/2 + rho)]
    / [d((3/2)z_C - 1)],
Ki_Yg = 1/c,
Kc_Yg = Lambda-d - ((5/2+j)/2 + rho)/c.
```

The L-only I equation fixes its C value to (3/2)c z_C; the L-only C
equation then fixes c as displayed. At the main point these give

```text
c = 67639/106720,
Ki_Yg = 106720/67639,
Kc_Yg = 763843/541112.
```

They are positive. The full triple-owner Y potential is solved with both
native exit maps: delayed S into X-with-side and fusion into no-side Y.
The code verifies that its core-cross pullback equals X's on every actual
pre-cross side-owner type. X and Y need not have identical potentials on
states the cross does not sample, or identical future operations.

This check is not tautologically forced by assigning a shared upstream
potential. As a countercontrol, keeping c=2/3 still admits a positive Y
continuation and matches active I/L entries, but its L-only entries fail.
Solving its F predecessor gives nonconstant K/F potential ratios. That
positive unmatched partner is explicitly rejected.

## 3. Recompute the no-graft entries as well

Let J map an old primary-pair state to the actual three-carrier output
of a new S_L: the children are co-owned, and the primary pair is L or I.
Let h_Xg be the complete side-present potential. The X continuation before
any graft is now

```text
h_Xu = [Lambda I - M_Xu]^(-1) sigma J h_Xg,
```

where M_Xu uses T_L=2-sigma, T_R=1, synchronization 3/2 and B transport
beta. The old X potential is not substituted here; its two old entry values
were precisely what failed in the preceding gate.

Writing a=(h_Xu)_I and b=(h_Xu)_L, choose the no-graft Y C normalization
c_u=(2/3)a. This is a supplied convenient choice, not a selected physical
constant. With delayed split raw weight one, solve

```text
total = Lambda-a/b,
T_L_Yu = total-1,
(h_Yu)_R = total*a/(Lambda-1),
Ki_Yu = (a/b-1)*a/c_u,
Kc_Yu = Lambda-(total*b+(h_Yu)_R)/c_u.
```

Then h_Yu=(c_u,a,b,(h_Yu)_R), its native rows normalize, and its
left-advance pullback equals h_Xu's. This handles an F history whose side
graft is created only after the delayed split has entered X.

Both the side-present and no-graft cross sources now match. The earlier
graft entries are actual co-owned-child entries, not the previously
over-compressed pair-only substitute.

## 4. Backward completion and the protected equation

Before the cross, K and F have identical spectator raw operators. The
actual core transport actions differ, but their raw totals are both one:
gamma+beta for K, one for F. Their cross weights are both one. Therefore
equal cross sources give the same side-present predecessor potential:

```text
h_Kg = h_Fg = [Lambda I - (M_g + I)]^(-1) E h_Xg.
```

Here M_g contains primary transports 1-delta,1, synchronization 3/2,
and side transport d. E is the actual core/primary cross map. Using Yg
on the F side gives the same source on the closed reachable domain.
The undecided side-present potential is

```text
h_Dg = [Lambda I-M_g]^(-1) (1+r) h_Kg.
```

Before a side graft, the analogous pair operator M_u includes the original
unbranched C state and its S_C. On split pair states it has T_L=1-sigma,
T_R=1 and synchronization 3/2. Cross and actual side-graft sources give

```text
h_Ku = h_Fu = [Lambda I-(M_u+I)]^(-1)
             (E h_Xu + sigma J h_Kg),
h_Du = [Lambda I-M_u]^(-1)
       ((1+r)h_Ku + sigma J h_Dg).
```

The split/graft terms vanish at the unbranched input where their native
operations are unavailable. Its original S_C supplies the route into the
split states. The implementation retains that original state explicitly.

At any supported history x that has not consumed the original A/B versions,
the normalized next-event weights are

```text
p(Ki | x) = r h_K(x_Ki)/(Lambda h_D(x)),
p(F  | x) =   h_F(x_F) /(Lambda h_D(x)).
```

The corresponding K/F potentials are equal, including every side-release
context. Consequently H(x Ki)=r H(x F). Unsupported outside histories
have zero cylinder mass on both sides. The original protected equation
has not been weakened, moved to a new prepared boundary, or replaced by
an approximate ratio.

The parameter r is arbitrary positive: K/F potentials do not depend on r,
while the undecided potentials scale by 1+r. Other raw rates remain supplied.
Exact certificates are given at (r,j)=(2,1/8),(1,1/16),(7/3,1/5), with
sigma=1/4. Strict positivity, nonsingular finite resolvents and the exact
matching formulas also imply a positive open neighborhood in the supplied
(j,sigma) parameters, with the remaining coefficients tied by those formulas.
The maximal admissible parameter region is not classified;
this is not an isolated rate fit or a derivation of fundamental constants.

## 5. Arbitrary-depth consistency and native verification

For every nonterminal phase block A the certificate constructs a positive
w satisfying A w=Lambda w-1. Hence

```text
max_i (A w)_i/(Lambda w_i) < 1.
```

The positive resolvent and normalized h-transform are therefore justified
without a finite future horizon. This includes Y after side fusion but
before its delayed split. The final X-with-graft-used/no-side phase has
the old positive harmonic transport/synchronization continuation; it is
not a terminal history. The phase graph has no cycle returning to an
unused graft or an earlier core decision. These properties also make the
side-graft/rejoin completion almost sure in this chosen law, despite the
graft being only one option at an individual eligible step. That eventual
completion belongs to the supplied construction, not a physical necessity.

The verification closes the finite interface under every supported action
from BASE. It retains **all live-owner relations**, including core A/B
relations and B's relations after the cross, even though the harmonic
potential needs a smaller summary. Native append updates depend only on
those relations and the finite logical names/status. This gives 369
reachable interface states, not a history-depth cutoff.

At each representative, the code checks row normalization and all native
disjoint squares, including legal zero alternatives. Weights across side
transport/core cross, side transport/Y split, graft/core decision and
fusion/R-or-B transport agree in both orders. Metadata agrees at the
marked endpoint. Raw products and endpoint h telescoping establish
presentation independence; the archive itself is not replaced by its
finite summary. This is the named scalar centrality/protected-ratio
contract, not a general Bell-causality or quantum no-steering result.

Main certificate counts, reproduced at each of the two additional controls:

- 369 reachable normalized interface rows;
- 20 original undecided-core interface types, including 15 with side present;
- 24,103 native disjoint squares, including 21,121 zero-weight squares.

Complete marked fixtures from original BASE check every linear extension:

| Fixture | New births | Complete presentations |
|---|---|---|
| Ki, graft before core cross, side rejoin and reconvergence | 10 | 297 |
| Ki, graft after core cross, both child releases and rejoin | 11 | 244 |
| F, side rejoin before its delayed split | 11 | 148 |
| F, side rejoin after its delayed split | 11 | 311 |

All 1,000 presentations have the correct equal mass within their respective
marked endpoint. This does not assert equal mass between arbitrary endpoints.
The JSON retains the exact rational masses and source hashes.

## 6. Assumptions, premortem and programme consequence

| Check | Status | Resolution |
|---|---|---|
| 1. Analytical test first | CLEAN | Release-aware Y matching and backward resolvents precede the history fixtures |
| 2. Observable well-defined | CLEAN | Exact protected cylinder ratio and full marked presentation weights |
| 3. Smuggled assumptions | CLEAN for existence claim | Restricted support, supplied rates and Y normalization choice are explicit; no fundamental selection claimed |
| 4. Physical vs artifact | CLEAN for scoped contract | Full live-owner quotient, native zero squares and original-boundary fixture replay |
| 5. Effect size | CLEAN | Exact existence/equality statement, not a claimed macroscopic correction |
| 6. Simplest alternative | CLEAN | A matched supplied scalar law explains the result; it is not evidence of emergent quantum gravity |
| 7. Falsifiability | CLEAN | Positive unmatched partner fails; each row, square or protected-ratio defect would refute the construction |

All seven checks are clean for the scoped supporting-law claim. The
premortem expanded the audit beyond the minimal spectator summary to every
live-owner relation and retained a genuinely positive unmatched-partner
control. The documentation pass separates the completed attachment from
the unproved physical interpretation.

The construction does not retain every earlier branch: side splitting,
repeated grafts and pre-cross side fusion remain legal zeros. At most five
carriers are live, and the eventual no-side continuation has three. The
archive grows indefinitely, but this is not a demonstrated large-scale
geometry or continuum limit. The earlier conserved physical decorations,
amplitudes and quantum channels have not been derived from these scalar
support coefficients.

This is a useful stopping point for this subproblem: a single coherent
construction now combines the original protected boundary, the native side
birth, causal release, rejoin and future reconvergence. The next priority is
to consolidate the existence theorem and its assumption ledger before
expanding the menu or interpreting its coefficients as fundamental dynamics.

Reproduce from the project root:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_rejoin_original_boundary.py
```

Eleven checks pass. Nine source SHA-256 hashes are recorded in the certificate.
