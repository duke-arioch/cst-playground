"""Signed/complex obstruction to classical incidence heat kernels."""

import json
from pathlib import Path

import numpy as np

import joint_geometry_charge_cp as joint
import local_kernel_group_scan as growth


def same_geometry_offdiagonal(states):
    masks = np.asarray([mask for mask, _ in states])
    same = masks[:, None] == masks[None, :]
    return same & ~np.eye(len(states), dtype=bool)


def phase_audit(kernel, states):
    selection = same_geometry_offdiagonal(states)
    values = kernel[selection]
    squared = float(np.sum(abs(values) ** 2))
    imaginary_squared = float(np.sum(values.imag ** 2))
    negative_real_squared = float(np.sum(
        np.minimum(values.real, 0.0) ** 2))
    projected = np.maximum(values.real, 0.0)
    projection_residual = float(
        np.linalg.norm(values - projected) / max(np.linalg.norm(values), 1e-30))
    active = abs(values) > 1e-12 * max(float(np.max(abs(values))), 1e-30)
    return dict(
        entry_count=len(values), active_entry_count=int(np.sum(active)),
        imaginary_frobenius_fraction=(imaginary_squared / squared
                                      if squared else 0.0),
        negative_real_frobenius_fraction=(negative_real_squared / squared
                                          if squared else 0.0),
        nonnegative_real_cone_distance=projection_residual,
        active_negative_real_fraction=(float(np.mean(values.real[active] < 0))
                                       if np.any(active) else 0.0),
        active_nonzero_imaginary_fraction=(
            float(np.mean(abs(values.imag[active]) > 1e-12))
            if np.any(active) else 0.0),
        real_range=[float(np.min(values.real)), float(np.max(values.real))],
        imaginary_range=[float(np.min(values.imag)), float(np.max(values.imag))])


def main():
    states, transfers, _ = growth.build_growth(joint.GROUP, 4)
    rows = {}
    for n in (2, 3):
        exact = transfers[n].conj().T @ transfers[n]
        rows[str(n)] = phase_audit(exact, states[n])
        row = rows[str(n)]
        print("stage %d: nonnegative-real cone distance %.6f; imag %.3f, negative %.3f" %
              (n, row["nonnegative_real_cone_distance"],
               row["imaginary_frobenius_fraction"],
               row["negative_real_frobenius_fraction"]))
    output = dict(
        experiment="classical-heat phase obstruction",
        interpretation=(
            "The distance is the exact Frobenius distance, restricted to "
            "same-geometry off-diagonal entries, from the future Gram to the "
            "full cone of entrywise nonnegative real matrices. Every classical "
            "continuous-time graph heat kernel lies inside that cone."),
        stages=rows)
    path = Path(__file__).with_name("incidence_coherence_phase.json")
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print("saved", path)


if __name__ == "__main__":
    main()
