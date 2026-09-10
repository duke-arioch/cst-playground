# Five rate choices, one fixed conditional response

## What we can now say exactly

Near the certified positive law, the entire 165-weight table is determined by
five probabilities of reachable, unfiltered actions. They are genuine
operational rate choices within the toy's retained-record description, not
Kraus normalizations or a change of carrier names.

The corresponding local normal form is:

    law = five context-dependent rate coordinates
          + the fixed event/charge CP maps
          + the fixed support and composition constraints.

This is an exact **local, implicit analytic description**. It is not a closed
rational formula for all weights or a global classification of every positive
solution. The word "five" describes the dimension of this local rate family;
it does not count fundamental event types or particle species.

Two further statements have a wider scope: for every positive law with these
same supplied scalar-times-CP shapes, the normalized output conditional on a
fine event history is rate-independent; and the normalized core Ki/F instrument
has a fixed charge response. Both follow analytically, without a depth scan.

## 1. Five measurable coordinates, not five arbitrary hidden variables

Use the five coordinates from [the existence certificate](guarded_exchange_positive_law.md):

    theta = (p2, p20, p39, p75, p132).

Here p_i indexes a state-action orbit. Every one of these five actions is
unfiltered: its CP effect is exactly p_i times the identity. Its conditional
probability is therefore p_i for every normalized input charge state.

| Coordinate | Action | Example reachable context |
|---|---|---|
| p2 | Spectator split S | Initial prepared boundary |
| p20 | Cross-role exchange Ki | After core Ki and transport of A |
| p39 | Cross-role exchange Ki | After spectator split and one exchange |
| p75 | Cross-role exchange Ki | After spectator split, one spectator transport, and exchange |
| p132 | Spectator fusion F | After core Ki/transport and spectator split/two transports |

The verifier reconstructs the actual native prefix and action for each row,
checks support throughout that prefix, and checks the unfiltered profile on
its full charge domain. The accompanying JSON includes the complete marked
prefixes, so the table is not merely a verbal assignment of meanings.

All these prefixes have positive probability under every normalized input
state in the positive family: each supported action has a uniform positive
effect lower bound. Consequently these are legitimate conditional statistics,
not probabilities conditioned on an impossible history.

Changing any coordinate changes one such statistic. Changing the initial
charge state cannot undo that change at the same conditioned context, because
the corresponding effect is proportional to the identity. This is a
law/state distinction **within the fixed boundary, state space, and read
restrictions of this model**. It is not a theorem ruling out every possible
state-encoded schedule in a different architecture.

The selected coordinates are a convenient chart, not a preferred physical
basis. Another invertible set of five statistics could describe the same
local family. In particular, three exchange coordinates do not imply three
exchange species.

## 2. Why these five determine the nearby law

Let E(p)=0 denote the 160 retained polynomial equations after the proved
normalization redundancy is removed. Let C select the five coordinates above.
The previous exact inverse certificate proves that the Jacobian of

    (E(p), C p - theta)

is nonsingular at its certified root. The implicit function theorem therefore
gives a real-analytic local function W with p=W(theta). The existing
contraction bounds give the constructive version: sufficiently small changes
of theta retain a unique positive root in the same rational box.

For example, the exact certificate's pin-neighborhood bound exceeds 3.83e-13,
so coordinate changes smaller than 1e-13 in infinity norm are safely covered.
This is merely a conservative certified neighborhood, not a physical scale
or an estimate of the actual size of the solution set.

Every compatible positive law sufficiently near this root is described by
these coordinates, and every theta in that certified neighborhood gives such
a law. The construction respects all the omitted equations by the earlier
exact log-span and redundant-row arguments.

This gives a local classification without choosing a rate-selection principle.
It does not assert that these coordinates remain one-to-one globally, that
all positive solutions lie on this component, or that the functions W are
rational.

### What remains unfinished algebraically

An attempt to obtain short rational formulas by symbolic elimination was
stopped after 39 eliminations as expression sizes grew. It produced neither a
closed five-variable formula nor an obstruction to one. The exploratory script
is explicitly marked unfinished and is not part of the proof above. Thus the
operational and implicit analytic normal form is established; a compact
explicit/global rate parameterization remains open.

## 3. The conditional core response is fixed

At an incomparable core pair, write p_F=b and p_Ki=2b. The supplied active
effects are I+M/4 and I-M/2, respectively. Their sum in the instrument is

    2b (I+M/4) + b (I-M/2) = 3b I.

Thus the total probability of taking a core decision at this interface is
3b, independent of the charge state. Conditional on that decision, the two
CP branches have fixed coefficients 2/3 and 1/3 multiplying their respective
active native maps. This fixes the entire normalized binary instrument,
not just one charge-column probability, up to native input/output relabeling.

For a normalized input state rho, let m=Tr(rho M). Then

    P(Ki | core decision, rho) = 2/3 + m/6,
    P(F  | core decision, rho) = 1/3 - m/6.

None of the five rate coordinates appears here. For charge-basis inputs,
M=g(q)g(z), with g(0)=1 and g(nonzero)=-1/8:

| Core input charges | Conditional Ki probability | Conditional F probability |
|---|---:|---:|
| Both zero | 5/6 | 1/6 |
| Exactly one zero | 31/48 | 17/48 |
| Both nonzero | 257/384 | 127/384 |

All 81 charge inputs are checked exactly. A control changes the scalar Ki/F
ratio to 3:1 while retaining the profiles; the decision effect becomes
4b I+(b/4)M and loses state independence. The invariant relies on the existing
balance and profile assumptions; it is not a parameter-free prediction of
undecorated CST.

The state can still change m and hence the Ki/F outcome. "Fixed response"
means a fixed function of the delivered state, not the same outcome
probabilities for all states. The rates also affect which contexts and states
are delivered to later decisions.

## 4. General history factorization

For a supported action a at structural interface x, the model already has

    I_a(theta) = W_a(theta) K_a,

where K_a is the supplied CP map with its native profile, charge operation,
and records. The scalar W_a is independent of the quantum input. For a fixed
fine, marked event history h=(a1,...,an), its structural interfaces are fixed
by the history. Linearity of CP composition gives, for any length n,

    I_h(theta) = w_h(theta) K_h,
    w_h(theta) = product of the scalar weights along h,
    K_h = K_an composed with ... composed with K_a1.

This is an induction/composition identity, not an inference from short runs.
It does not assume that successive maps commute. The verifier includes a
noncommuting linear-map control for precisely that algebraic point; that
control is not itself a new CP construction.

With fixed initial rho, wherever the conditioning probability is nonzero,

    rho_(h,theta) = K_h(rho) / Tr(K_h(rho)).

The normalized fine-history output is independent of theta. For two laws
theta and theta', the ratio of probabilities of that same history is
w_h(theta)/w_h(theta'), independent of rho. The underlying K_h and the initial
state still determine its quantum response and its charge/record correlations.

This result is a consequence of the scalar-times-fixed-map ansatz, not newly
emergent physics. Allowing the map shape itself to depend on theta would
invalidate the separation; the control and scope statement explicitly retain
that possibility outside this family.

### Coarse-graining does not preserve rate independence

For a coarse event G containing several fine histories, its unnormalized
output is a sum of terms w_h(theta) K_h(rho). Those weights need not cancel
after normalization. Therefore the rates can change the coarse conditional
state, decoherence statistics, and the distribution of causal structures.

This uses the current mutually exclusive retained-record history branches.
It does not introduce a coherent sum of different geometries or settle an
observer's access to the entire archive. No geometry observable or continuum
limit has been derived here.

## 5. Where this leaves the programme

We now know more precisely where the unresolved dynamics lives. Within this
family, it is not in the charge response to a specified event or in the
normalized quantum transformation along a specified fine log. It is in the
relative occurrence weights of different allowed logs. Those weights are
constrained enough to form a locally five-dimensional family, but not enough
to select a unique law.

This separation does not mean "only bookkeeping remains": reweighting
histories can change observable frequencies and coarse states. Nor does it
mean all decoherence is adjustable: the fixed maps determine what happens
conditional on a particular history. Unconditioned predictions require both
pieces and the initial state.

The next useful bounded test is a coarse retained-record event with two
distinct fine histories: calculate whether rate dependence survives in a
normalized charge/record statistic, and distinguish that from a change only
in event frequency. Use the existing native maps and certify normalization;
do not import a geometric propagator or tune the five rates to a desired
answer. A generic mixing argument alone would not establish the effect in
the actual causet construction.

## Premortem and reproducibility

| Check | Status | Reason |
|---|---|---|
| 1. Analytical first | CLEAN | Scalar composition, effect cancellation and the certified Jacobian settle the stated claims without simulation |
| 2. Observable defined | CLEAN | The five probabilities have explicit reachable native prefixes; fine and coarse conditioning are distinguished |
| 3. New assumptions | CLEAN | No new law is introduced; support, roles, fixed CP profiles, scalar interface and initial-state scope remain explicit |
| 4. Algorithm artifact | CLEAN | The stalled rational elimination is not a theorem; the local chart rests on exact existing bounds |
| 5. Effect size | CLEAN | Exact conditional response values are given; no size is asserted for an uncomputed coarse effect |
| 6. Simpler explanation | CLEAN | History factorization is identified as an ansatz consequence, not a new quantum-gravity mechanism |
| 7. Falsifiability | CLEAN | A state-dependent coordinate effect, failed prefix, broken balance, or rate-dependent map shape would invalidate the relevant claim |

The premortem kept an implicit local classification separate from an unfinished
explicit/global solution. The documentation skill keeps the operational
meaning, theorem, and remaining open test distinct.

Reproduce, without `-O`:

    python working/support_guarded_exchange_interval.py
    python working/support_guarded_exchange_response_invariants.py

The first reruns the 19-check positive-law certificate. The second passes eight
named checks, verifies all charge-basis responses and all five native context
witnesses, and writes `support_guarded_exchange_response_invariants.json`.
The arbitrary-length history identity and local implicit-function argument
are analytical proofs above, not claims of a proof-assistant formalization.
