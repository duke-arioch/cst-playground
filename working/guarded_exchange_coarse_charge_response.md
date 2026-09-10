# Rates change coarse charge outputs, not just event frequency

## Verdict

The actual native test passes. Two laws in the certified positive family,
with the same initial state and the same event maps, give different normalized
core-charge distributions when a specified event record is unread. A complete,
unconditioned first-step charge read also changes, so the result is not limited
to the acceptance frequency or to conditioning on a selected event.

Both statements are certified locally using exact bounds and re-certified
positive laws, not rates varied independently of the square constraints.
The difference between the two nearby witness laws is small by construction;
this establishes nonconstancy, not a macroscopic effect size.

Eliminating the rate variables also yields an exact observable consistency
relation. Thus rate freedom and rate-independent predictions coexist. None
of this selects a unique law or establishes geometry, continuum behavior,
quantum interference between geometries, or a new observer mechanism.

## 1. A legitimate common output space

At the existing prepared boundary, the five supported first actions are:

- Core Ki on A,B, with scalar weight 2b.
- Core F on A,B, with scalar weight b.
- Spectator S on C, with scalar weight s.
- Cross-role Ki on A,C and on B,C, each with scalar weight x.

These are the original orbit weights b=p1, s=p2, x=p3. Normalization imposes
3b+s+2x=1. No new event type, rate choice, or support is introduced.

Accept the coarse event G: **the first action was either core Ki or spectator
S**, but do not read which one. These are two genuine one-event histories,
not two birth-label presentations of the same history. Both leave exactly
the same A,B core factors intact. We read the projector onto q_A=q_B=0 on
that common 81-dimensional charge space.

The full outputs have different spectator/archive sectors. They remain
distinct orthogonal event-record branches. Tracing those sectors into the
same core output space is a legitimate diagnostic channel; it does not
identify geometries, erase records from the full process, or sum amplitudes.
The predicate G and the charge projector are invariant under within-role
carrier permutations. The projector is diagonal in the character-charge
basis and commutes with the corresponding gauge phases.

The other three actions are retained as the rejected branch. The accepted
core read together with a rejection flag is trace-preserving. All 81 core
charge columns satisfy the full operator normalization; spectator factors
are identities in the effects. Native charge, column-orthogonality and record
checks are inherited and rerun through the existing law certificate.

This is a one-birth cylinder relative to the supplied marked boundary, not a
physical-time observable or a boundary-free spacetime construction. The
defined read is not asserted to be accessible to every internal observer.

## 2. Fixed, neutral preparation

Use one preparation throughout the comparison:

    probability 1/2:  (q_A,q_B,q_C)=(0,0,0);
    probability 1/16 each: (q,-q,0), for each of the eight nonzero q.

The old arm records carry the matching q,-q charges, as in the existing
gauge-dressed input-column contract. Each column has zero core total and
zero total live charge. The mixture is invariant under exchanging A and B.
It is supplied test-state data, not a derived cosmological state or a new
preparation operation added to the growth law.

The code applies the actual native maps to all nine mixture columns, keeping
every old record and each fresh edge record. No diagonal-probability shortcut
is used where colliding amplitude paths could interfere: distinct output
keys are checked, and the reported observable is diagonal.

Let D denote charge-basis dephasing on the core. After diagnostic tracing of
records and spectator outputs, the two accepted unnormalized core maps are

    core Ki:      2b D(sqrt(F_K) rho sqrt(F_K)),
    spectator S:   s rho,

where F_K=I+M/4 and rho is the initial reduced core state. The second equality
uses the trace-preserving spectator map. The first uses the orthogonal fresh
records of the consumed core charges. This is the existing fixed-map model,
not a new decoherence postulate.

## 3. The normalized coarse result

For the fixed mixture, the two fine-history outputs separately have:

| Fine history | Trace of unscaled native output | Probability both core charges are zero, conditioned on that history |
|---|---:|---:|
| Core Ki | 577/512 | 320/577 |
| Spectator S | 1 | 1/2 |

Each fine conditional state is independent of the rates, agreeing with
[the operational normal form](guarded_exchange_operational_normal_form.md).
Their normalized mixture need not be.

Write Z=P(G) and Y=P(q_A=q_B=0 given G). The native calculation gives

    Z = 577b/256 + s,
    Y = (320b+128s)/(577b+256s).

The rejection probability is 1-Z, calculated from core F and both exchanges,
not omitted from the process. At the original certified law, Y is approximately
0.52950951. This value is an example for the chosen preparation and law; it is
not a selected prediction for the universe.

If b/s were constant throughout the compatible family, this formula alone
would not demonstrate rate freedom in Y. The next step explicitly checks that
issue rather than varying b and s arbitrarily.

## 4. Sensitivity along an admissible law family

Vary the certified coordinate s=p2, keeping p20, p39, p75 and p132 fixed.
The existence theorem determines b and all the other rates implicitly.
Its rational approximate inverse B and contraction bound q give, throughout
the certified box,

    norm(J^-1 - B) <= q*norm(B)/(1-q).

This follows from J^-1=(I-(I-BJ))^-1 B. The appropriate inverse column encloses
db/ds without finite differences, numerical refitting, or assuming that the
rounded candidate is the exact law. The chain rule gives

    dY/ds = 8064*(s*db/ds-b)/(577b+256s)^2.

Exact interval arithmetic bounds this derivative between approximately
-0.047109474 and -0.046290709 throughout the box. In particular it is strictly
negative, not merely nonzero at a floating-point sample.

Two endpoint laws with s shifted by plus/minus 1e-13 are independently checked
using the full existing contraction verifier and the changed exact rational
pins. All other four pins, the initial state, and the native maps stay fixed.
Integrating the derivative bound proves a difference in Y greater than
9.25e-15. The small separation was chosen to remain within an already proved
neighborhood; it is not an estimate of the maximum possible signal, and the
derivative is not extrapolated to larger rate changes.

## 5. An unconditioned signal as well

Now include all five first-event outcomes, without conditioning on G. Read
whether the **current core's total live charge** is nonzero. This is a common
classical group-charge read across the different output sectors, using the
existing role assignment; it is not the fixed-A,B projector used above.

Ki and F on the core preserve its zero total. Spectator S leaves it unchanged.
An exchange routes one of the opposite nonzero core charges into the spectator
and the spectator's zero charge into the core. For the nontrivial half of the
preparation, either exchange therefore leaves the core with nonzero total.
The spectator carries the opposite total; global live charge remains zero.

Consequently the unconditional probability L is exactly

    L = x = (1-3b-s)/2.

At the base witness, L is approximately 0.05365032. The same admissible s
variation has a certified derivative for L between approximately -0.350209
and -0.339242. Thus the complete output distribution changes too. This is
charge redistribution between supplied roles, not creation of net charge,
transport through an inferred spatial metric, or geometry emergence.

## 6. Eliminate the free rates: an observable identity

The three reads are not independently adjustable. Eliminating b and s from
the expressions for Z, Y and L gives, for this fixed preparation,

    382 Z (Y-1/2) = 63 (1-Z-2L).

This relation holds for every compatible law with these same native shapes,
support and initial preparation, not just the nearby laws used to certify
sensitivity. It is a necessary consistency relation, not a sufficient test
of the entire 58-interface law.

There is a direct analytical generalization. Suppose the core has total charge
zero and C has charge zero, and let u be the initial probability that both core
charges vanish. On this sector,

    F_K = (257 I + 63 Pi_00)/256.

The three reads depend only on u, even if the remaining nonzero neutral charge
populations are unequal or the full input is correlated with old records:

    Z = (257+63u)b/128 + s,
    Y = u*(5b/2+s)/Z,
    L = (1-u)*(1-3b-s).

All these effects are diagonal functions of the relevant neutral-sector charge
projectors, so off-diagonal input terms do not enter these probabilities.
Elimination now yields

    (127-63u) Z (Y-u) = 63u*((1-u)*(1-Z)-L).

The verifier checks this identity symbolically for the whole input-population
family, and checks the u=1/2 specialization against the native column result.
The endpoint preparations u=0 and u=1 have deterministic Y=0 and Y=1,
respectively: the conditional sensitivity is not universal across states.

"Rate-free" does not mean assumption-free. The numbers in these identities
depend on the supplied Z3 x Z3 charge space, g profile, epsilon=1/4, Ki/F
balance, role/routing architecture, and specified input sector. No numerical
rate was fitted to obtain the relation, but those model choices remain.

## Controls, interpretation, and next question

The gate includes these controls:

- Ki followed by spectator S and S followed by Ki give identical full native
  columns and obey the scalar square. A mere reordering does not create the
  coarse charge effect.
- With the all-zero preparation, the two accepted reduced outputs agree, and
  the unconditioned core charge remains zero. The reported signals are not
  asserted for every state.
- Coherently adding the two branch amplitudes would introduce a cross term
  absent from the orthogonal-record CP sum. Such a term is explicitly excluded.
- The rejected outcomes complete the accepted read to a trace-preserving
  instrument; no discarded probability is silently renormalized into a law.

The simplest explanation is the correct one: compatible rates reweight
different fixed native outcomes. Conditioning on an unread branch mixes
different reduced states; including all branches can redistribute charge
through the already supplied exchange routing. This is an explicit positive
example in the model, not discovery of an extra quantum-gravity mechanism.

We can now stop asking whether the surviving rate freedoms are merely an
unobservable normalization choice. They can affect normalized charge reads.
The more useful next question is which such relations survive delivery through
the recurrent process: apply the same effect calculation at a reachable fresh
core decision and determine exactly what input/interface data must be retained.
The initial-boundary identity must not be silently promoted to a stationary
or arbitrary-cut law. Any extension should be an analytical condition on those
data, not another fit or arbitrary growth-depth scan.

## Premortem and reproduction

| Check | Status | Reason |
|---|---|---|
| 1. Analytical first | CLEAN | Native effect identities and exact derivatives settle the question without simulation |
| 2. Observable defined | CLEAN | The accepted read uses the same A,B factors; the unconditioned read explicitly uses current role charge |
| 3. New assumptions | CLEAN | Preparation and diagnostic coarse-graining are supplied test data, not new dynamics or observer access |
| 4. Algorithm artifact | CLEAN | Both perturbed laws are exactly recertified; the commuting-order control has no signal |
| 5. Effect size | CLEAN | A local derivative and tiny certified finite separation are reported without a macroscopic extrapolation |
| 6. Simpler explanation | CLEAN | Ordinary recorded-branch mixing and role exchange explain the result; no interference is asserted |
| 7. Falsifiability | CLEAN | Failed normalization, constant constrained rate ratio, coincident reduced outputs, or failure of the eliminated identity would defeat the respective claim |

The premortem determined the common-output choice and prevented interpreting
record tracing as interference. The documentation skill keeps the conditional
effect, unconditioned effect, and rate-eliminated identity separately scoped.

Run without Python's `-O` option:

    python working/support_guarded_exchange_coarse_event.py

Twenty-seven named checks pass. The run also executes the original 19-check
positive-law verifier on the base law and on each of the two perturbed laws.
The output JSON contains exact derivative enclosures, the two rational pin
sets, proof bounds and source hashes. No optimizer is called and no prior law
certificate or source module is changed.
