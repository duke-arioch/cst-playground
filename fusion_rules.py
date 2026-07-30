"""Finite fusion-rule data used by the fusion-growth experiments.

This module intentionally stops at the Grothendieck/fusion-ring layer.  It
does not pretend that fusion multiplicities determine a fusion category:
associators (F-symbols), pivotal data, and gauge choices enter at the next
experiment.  Keeping that boundary explicit is part of the E0 anchor test.
"""

from dataclasses import dataclass
from typing import Dict, Hashable, Iterable, Tuple

import numpy as np


Label = Hashable


@dataclass(frozen=True)
class FusionRing:
    """A small, based fusion ring with chosen duals and quantum dimensions."""

    labels: Tuple[Label, ...]
    unit: Label
    duals: Dict[Label, Label]
    multiplicities: np.ndarray
    quantum_dimensions: np.ndarray
    name: str = "unnamed"

    def __post_init__(self):
        n = len(self.labels)
        if self.multiplicities.shape != (n, n, n):
            raise ValueError("multiplicities must have shape (n,n,n)")
        if self.quantum_dimensions.shape != (n,):
            raise ValueError("quantum_dimensions must have shape (n,)")
        if len(set(self.labels)) != n or self.unit not in self.labels:
            raise ValueError("labels must be distinct and contain the unit")

    @property
    def index(self) -> Dict[Label, int]:
        return {label: i for i, label in enumerate(self.labels)}

    def coefficient(self, a: Label, b: Label, c: Label) -> int:
        i = self.index
        return int(self.multiplicities[i[a], i[b], i[c]])

    def outcomes(self, a: Label, b: Label) -> Dict[Label, int]:
        return {
            c: self.coefficient(a, b, c)
            for c in self.labels
            if self.coefficient(a, b, c)
        }

    def word_distribution(self, word: Iterable[Label]) -> Dict[Label, int]:
        """Multiplicity distribution of a left-associated tensor word."""
        distribution = {self.unit: 1}
        for a in word:
            nxt: Dict[Label, int] = {}
            for b, old_mult in distribution.items():
                for c, fusion_mult in self.outcomes(b, a).items():
                    nxt[c] = nxt.get(c, 0) + old_mult * fusion_mult
            distribution = nxt
        return distribution

    def word_multiplicity(self, word: Iterable[Label], target: Label) -> int:
        return self.word_distribution(word).get(target, 0)

    def deterministic_product(self, word: Iterable[Label]) -> Label:
        distribution = self.word_distribution(word)
        if len(distribution) != 1 or next(iter(distribution.values())) != 1:
            raise ValueError(f"{self.name} fusion is not deterministic on this word")
        return next(iter(distribution))

    def validate(self, tol: float = 1e-12) -> None:
        """Check unit, associativity, duality, integrality, and dimension laws."""
        n = len(self.labels)
        N = self.multiplicities
        if not np.issubdtype(N.dtype, np.integer) or np.any(N < 0):
            raise AssertionError("fusion multiplicities must be nonnegative integers")
        u = self.index[self.unit]
        identity = np.eye(n, dtype=int)
        if not np.array_equal(N[u, :, :], identity):
            raise AssertionError("left unit law fails")
        if not np.array_equal(N[:, u, :], identity):
            raise AssertionError("right unit law fails")
        for a in range(n):
            for b in range(n):
                for c in range(n):
                    for d in range(n):
                        lhs = sum(N[a, b, x] * N[x, c, d] for x in range(n))
                        rhs = sum(N[b, c, x] * N[a, x, d] for x in range(n))
                        if lhs != rhs:
                            raise AssertionError("fusion associativity fails")
        for a in self.labels:
            if self.coefficient(a, self.duals[a], self.unit) != 1:
                raise AssertionError(f"chosen dual fails for {a!r}")
        d = self.quantum_dimensions
        if np.any(d <= 0):
            raise AssertionError("quantum dimensions must be positive")
        for a in range(n):
            for b in range(n):
                rhs = float(N[a, b, :] @ d)
                if abs(d[a] * d[b] - rhs) > tol:
                    raise AssertionError("quantum-dimension fusion law fails")


def klein_four_ring() -> FusionRing:
    """The untwisted pointed fusion rules of Vec_(Z2 x Z2)."""
    labels = (0, 1, 2, 3)
    N = np.zeros((4, 4, 4), dtype=int)
    for a in labels:
        for b in labels:
            N[a, b, a ^ b] = 1
    return FusionRing(
        labels=labels,
        unit=0,
        duals={a: a for a in labels},
        multiplicities=N,
        quantum_dimensions=np.ones(4),
        name="Vec_(Z2 x Z2) fusion ring",
    )


def fibonacci_ring() -> FusionRing:
    """Fusion rules 1 x a = a and tau x tau = 1 + tau."""
    labels = ("1", "tau")
    N = np.zeros((2, 2, 2), dtype=int)
    N[0, 0, 0] = 1
    N[0, 1, 1] = 1
    N[1, 0, 1] = 1
    N[1, 1, 0] = 1
    N[1, 1, 1] = 1
    phi = (1.0 + np.sqrt(5.0)) / 2.0
    return FusionRing(
        labels=labels,
        unit="1",
        duals={"1": "1", "tau": "tau"},
        multiplicities=N,
        quantum_dimensions=np.array([1.0, phi]),
        name="Fibonacci fusion ring",
    )

