"""Selection after T6: does consistency force the half-density split?

General growing consistency is abundant, so this experiment restricts to the
local Barrett--Westbury shell family and varies two exponents:

  p : d(label)^p on each boundary edge in the state vector and on every
      interface edge consumed by an event;
  q : D2^(-q) per interface vertex buried by an event.

The E1 half-density law is (p,q)=(1/2,1/2).  For the two independent shell
types used in E1, rank-one consistency requires T^T w_after to be proportional
to w_before.  The result is not uniqueness of p: consistency forces the event
and boundary-state exponents to match.  The common exponent remains free in
this family.  The vertex exponent q is a shell-wide scalar and is fixed only
after the raw normalization rate lambda is prescribed.

This is a uniqueness result only inside the stated two-exponent local family,
not among all coherent kernels.
"""

import itertools
import runpy
from pathlib import Path

import numpy as np


e1 = runpy.run_path(str(Path(__file__).with_name("fusion_e1_fib_tv.py")))
FIB, Z2, KLEIN = e1["FIB"], e1["Z2"], e1["KLEIN"]
boundary_interface = e1["boundary_interface"]
adm_labelings = e1["adm_labelings"]
z_vector = e1["z_vector"]
log_c_stage1, log_c = e1["log_c_stage1"], e1["log_c"]
log_pillow_stage1, log_pillow = e1["log_pillow_stage1"], e1["log_pillow"]
base_tet = e1["base_tet"]


def log_b_stage2():
    """The 1->3 then 2->2 prefix of E1's log_b."""
    cx = base_tet()
    cx.add_tet((0, 1, 2, 4), glue_faces=[(0, 1, 2)])
    cx.add_tet((0, 1, 3, 4), glue_faces=[(0, 1, 3), (0, 1, 4)])
    return cx


def transfer_with_exponents(cx_b, cx_a, cat, p, q):
    b_before = boundary_interface(cx_b)
    b_after = boundary_interface(cx_a)
    after_set = set(b_after)
    after_root = {root: cx_a.efind(root) for root in b_before}
    retained = {root: after_root[root] for root in b_before if after_root[root] in after_set}
    consumed = [root for root in b_before if after_root[root] not in after_set]
    buried = cx_a.n_internal_vertices() - cx_b.n_internal_vertices()
    shell = range(len(cx_b.tets), len(cx_a.tets))
    shell_roots = [cx_a.tet_edge_roots(tet) for tet in shell]
    states_before = adm_labelings(cx_b, cat)
    states_after = adm_labelings(cx_a, cat)
    matrix = np.zeros((len(states_after), len(states_before)))
    for jb, state_before in enumerate(states_before):
        labels_before = dict(zip(b_before, state_before))
        internal_labels = {after_root[root]: labels_before[root] for root in consumed}
        consumed_weight = np.prod([cat.d[labels_before[root]] ** p for root in consumed])
        consumed_weight *= cat.D2 ** (-q * buried)
        for ja, state_after in enumerate(states_after):
            labels_after = dict(zip(b_after, state_after))
            if not all(labels_after[target] == labels_before[source]
                       for source, target in retained.items()):
                continue
            labels = dict(labels_after)
            labels.update(internal_labels)
            weight = consumed_weight
            for roots in shell_roots:
                weight *= cat.sixj(tuple(labels[root] for root in roots))
                if weight == 0:
                    break
            matrix[ja, jb] = weight
    return matrix, states_before, states_after


def boundary_density_state(cx, cat, p):
    states = adm_labelings(cx, cat)
    amplitudes = z_vector(cx, cat)
    return np.array([
        amplitudes[state] * np.prod([cat.d[label] ** p for label in state])
        for state in states
    ])


def shell_measure(build_before, build_after, cat, state_p, event_p, q):
    before, after = build_before(), build_after()
    transfer, states_before, states_after = transfer_with_exponents(before, after, cat, event_p, q)
    w_before = boundary_density_state(before, cat, state_p)
    w_after = boundary_density_state(after, cat, state_p)
    pulled = transfer.T @ w_after
    alpha = float((w_before @ pulled) / (w_before @ w_before))
    scale = max(float(np.max(np.abs(pulled))), 1e-300)
    shape_residual = float(np.max(np.abs(pulled - alpha * w_before)) / scale)
    return shape_residual, alpha * alpha


BURYING_SHELLS = (
    ("vertex swap", log_c_stage1, lambda: log_c(log_c_stage1())),
    ("pillow return", log_pillow_stage1, lambda: log_pillow(log_pillow_stage1())),
)
ALL_MOVE_TYPES = (
    ("1->3", base_tet, log_pillow_stage1),
    ("2->2", log_pillow_stage1, log_b_stage2),
) + BURYING_SHELLS


print("\n=== separate state/event edge exponents at Fibonacci ===")
sample_pairs = (
    (0.0, 0.0),
    (0.0, 0.5),
    (0.5, 0.0),
    (0.5, 0.5),
    (0.5, 1.0),
    (1.0, 0.5),
    (1.0, 1.0),
)
for state_p, event_p in sample_pairs:
    combined_residual = max(
        shell_measure(before, after, FIB, state_p, event_p, 0.5)[0]
        for _name, before, after in ALL_MOVE_TYPES
    )
    print("  state p=%4.1f event p=%4.1f -> residual %.3e" %
          (state_p, event_p, combined_residual))

exponent_grid = (-1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0)
diagonal_residuals = []
off_diagonal_residuals = []
for state_p, event_p in itertools.product(exponent_grid, repeat=2):
    measures = [
        shell_measure(before, after, FIB, state_p, event_p, 0.5)
        for _name, before, after in ALL_MOVE_TYPES
    ]
    residual = max(measure[0] for measure in measures)
    if state_p == event_p:
        diagonal_residuals.append(residual)
    else:
        off_diagonal_residuals.append(residual)
grid_zeros = []
for state_p, event_p in itertools.product(exponent_grid, repeat=2):
    residual = max(
        shell_measure(before, after, FIB, state_p, event_p, 0.5)[0]
        for _name, before, after in ALL_MOVE_TYPES
    )
    if residual < 1e-12:
        grid_zeros.append((state_p, event_p))
print("  7x7 grid: max matched residual %.3e; min mismatched residual %.3e" %
      (max(diagonal_residuals), min(off_diagonal_residuals)))
print("  exact grid zeros across all move types: %s" % (grid_zeros,))
if grid_zeros != [(1.0, 1.0)]:
    raise AssertionError("full move set did not select the unique grid point (1,1)")
for name, before, after in ALL_MOVE_TYPES:
    at_half, lam_half = shell_measure(before, after, FIB, 0.5, 0.5, 0.5)
    paired_full, lam_full = shell_measure(before, after, FIB, 1.0, 1.0, 0.5)
    event_full_only, _ = shell_measure(before, after, FIB, 0.5, 1.0, 1.0)
    print("  %-14s paired half %.3e; paired full %.3e (lambda %.12f); "
          "event-full/kernel-half %.3e" %
          (name, at_half, paired_full, lam_full, event_full_only))
    if paired_full > 1e-12:
        raise AssertionError("full-density edge gate failed for %s" % name)
    if name == "1->3":
        expected_lam = FIB.D2 ** 2
    elif name == "2->2":
        expected_lam = 1.0
    else:
        expected_lam = 1.0 / FIB.D2
    if abs(lam_full - expected_lam) > 1e-12:
        raise AssertionError("full-edge-density lambda mismatch for %s" % name)
    if name in ("vertex swap", "pillow return"):
        if at_half > 1e-12:
            raise AssertionError("half density should pass the checked 3->1 shell %s" % name)
    elif at_half < 1e-3:
        raise AssertionError("half density unexpectedly passed %s" % name)


print("\n=== vertex exponent controls rate, not kernel shape ===")
for name, before, after in BURYING_SHELLS:
    rates = []
    shapes = []
    for q in (0.0, 0.5, 1.0):
        shape, rate = shell_measure(before, after, FIB, 0.5, 0.5, q)
        shapes.append(shape)
        rates.append(rate)
        expected = FIB.D2 ** (-2.0 * q)
        if abs(rate - expected) > 1e-12:
            raise AssertionError("lambda(q) != D2^(-2q) for %s" % name)
    print("  %-14s lambda(q=0,.5,1) = %s" %
          (name, " / ".join("%.12f" % rate for rate in rates)))
    if max(shapes) > 1e-12:
        raise AssertionError("q unexpectedly changes the consistency shape")


print("\n=== pointed anchors cannot identify the edge exponent ===")
for cat in (Z2, KLEIN):
    worst_difference = 0.0
    for _name, before, after in ALL_MOVE_TYPES:
        r0, _ = shell_measure(before, after, cat, -1.0, -1.0, 0.5)
        r1, _ = shell_measure(before, after, cat, 2.0, 2.0, 0.5)
        worst_difference = max(worst_difference, abs(r0 - r1))
    print("  %-10s residual change p=-1 to p=2: %.3e" % (cat.name, worst_difference))
    if worst_difference > 1e-14:
        raise AssertionError("dimension-one pointed data should be blind to p")


print("\nALL CHECKS PASSED")
print("  On the two E1 3->1 shells, consistency only matches state/event exponents.")
print("  Across 1->3, 2->2, and 3->1, the 7x7 scan selects p_state=p_event=1.")
print("  The rate lambda=1/D2 per buried interface vertex selects q=1/2.")
