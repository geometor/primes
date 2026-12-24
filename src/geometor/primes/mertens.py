"""Mertens–Ford–One Ring center of mass, Redheffer matrix, and Stern–Brocot / Poincaré Disk.

Unites three fundamental rational-analytic constructions with ``geometor.primes``:

1. **Mertens–Ford–One Ring Identity (P.16)**: Wrapping every distinct Farey/Ford
   base point ``r = p/q`` in ``F_Q`` (``0 < p/q <= 1``) onto the Euler phase ring
   ``e^{2*pi*i*r}`` yields the exact vector sum ``(M(Q), 0)``, where
   ``M(Q) = sum_{k=1}^{Q} mu(k) = det(R_Q)`` is the Mertens function and ``R_Q``
   is the Redheffer divisibility matrix. By Littlewood's theorem, the Riemann
   Hypothesis is strictly equivalent to ``M(Q) = O(Q^{1/2 + eps})``.
2. **Stern–Brocot Mediant Tree & Poincaré Disk (P.15)**: Every Ford circle
   ``C(p/q)`` is a horocycle at cusp ``p/q`` of the upper half-plane ``H^2``,
   and its Cayley transform maps the Ford skyline and Farey geodesics into the
   conformal Poincaré disk mandala ``D``.
"""

from __future__ import annotations

import cmath
import math
from typing import TYPE_CHECKING

import sympy as sp

from .ford import farey_sequence

if TYPE_CHECKING:
    from geometor.model import Model

__all__ = [
    "build_stern_brocot_model",
    "farey_exponential_sum",
    "mertens_M",
    "mobius_mu",
    "poincare_disk_map",
    "redheffer_matrix",
    "stern_brocot_tree",
]


def mobius_mu(n: int) -> int:
    """Return the exact Möbius function ``mu(n)`` in ``{-1, 0, 1}`` for ``n >= 1``.

    Returns ``1`` for ``n == 1`` or square-free integers with an even number of
    prime factors, ``-1`` for square-free integers with an odd number of prime
    factors, and ``0`` if ``n`` is divisible by a squared prime.
    """
    if n < 1:
        raise ValueError("n must be >= 1")
    return int(sp.mobius(n))


def mertens_M(n: int) -> int:
    """Return the exact Mertens function ``M(n) = sum_{k=1}^{n} mu(k)``."""
    if n < 1:
        raise ValueError("n must be >= 1")
    return sum(mobius_mu(k) for k in range(1, n + 1))


def redheffer_matrix(n: int) -> sp.Matrix:
    """Return the exact ``n x n`` Redheffer divisibility matrix ``R_n``.

    Entry ``R_n[i, j]`` (1-indexed) is ``1`` iff ``j == 1`` or ``i`` divides
    ``j``, and ``0`` otherwise. Satisfies ``det(R_n) == M(n)``.
    """
    if n < 1:
        raise ValueError("n must be >= 1")
    rows: list[list[int]] = []
    for i in range(1, n + 1):
        rows.append([1 if (j == 1 or j % i == 0) else 0 for j in range(1, n + 1)])
    return sp.Matrix(rows)


def farey_exponential_sum(max_q: int) -> complex:
    """Return ``sum_{r in F_{max_q}, 0 < r <= 1} exp(2*pi*i*r)`` (equals ``M(max_q)``).

    By Ramanujan's sum identity,
    ``sum_{gcd(p, q)=1, 1<=p<=q} exp(2*pi*i*p/q) = mu(q)``. Summing over
    ``q = 1..max_q`` collects every distinct fraction in ``F_{max_q}`` on
    ``(0, 1]`` once, so the exact vector sum equals ``(M(max_q), 0)`` — the
    center of mass of Ford circles wrapped onto Mac Baconai's One Ring.
    """
    if max_q < 1:
        raise ValueError("max_q must be >= 1")
    total = 0.0 + 0.0j
    for frac in farey_sequence(max_q):
        if frac == 0:
            continue
        theta = 2.0 * math.pi * float(frac)
        total += cmath.exp(1j * theta)
    return total


def stern_brocot_tree(
    depth: int,
) -> list[tuple[sp.Rational, sp.Rational, sp.Rational, int]]:
    """Return Stern–Brocot mediant triples ``(left, mediant, right, level)`` in ``[0, 1]``.

    Starts at level ``0`` interval ``[0/1, 1/1]`` and recursively inserts the
    mediant ``(p1 + p2) / (q1 + q2)`` at levels ``1 .. depth``.
    """
    if depth < 1:
        raise ValueError("depth must be >= 1")
    triples: list[tuple[sp.Rational, sp.Rational, sp.Rational, int]] = []
    intervals: list[tuple[sp.Rational, sp.Rational]] = [(sp.Rational(0, 1), sp.Rational(1, 1))]
    for level in range(1, depth + 1):
        next_intervals: list[tuple[sp.Rational, sp.Rational]] = []
        for left, right in intervals:
            med = sp.Rational(int(left.p) + int(right.p), int(left.q) + int(right.q))
            triples.append((left, med, right, level))
            next_intervals.append((left, med))
            next_intervals.append((med, right))
        intervals = next_intervals
    return triples


def poincare_disk_map(z: complex) -> complex:
    """Map upper half-plane ``z`` (``Im(z) >= 0``) to the Poincaré disk ``|w| <= 1``.

    Uses the symmetric Cayley transform centered at ``z = 1/2 + i/2``:
    ``u = 2*z - 1``, ``w = i * (u - i) / (u + i)``, sending
    ``0 -> -1``, ``1/2 -> -i``, ``1 -> +1``, and ``infty -> +i``.
    """
    u = 2.0 * complex(z) - 1.0
    denom = u + 1j
    if abs(denom) < 1e-15:
        return 1j
    return 1j * (u - 1j) / denom


def build_stern_brocot_model(depth: int) -> Model:
    """Build an exact symbolic Stern–Brocot mediant tree :class:`geometor.model.Model`.

    Places root endpoints ``0/1`` and ``1/1`` at top height ``y = depth`` and
    connects every parent interval endpoint down to its mediant child
    ``(p/q, depth - level)`` in exact ``Q^2``. Contains zero ``sp.Float`` values.
    """
    if depth < 1:
        raise ValueError("depth must be >= 1")
    from geometor.model import Model

    model = Model(name=f"stern_brocot_d{depth}", auto_intersect=False)
    nodes: dict[sp.Rational, object] = {}

    def _get_or_add(frac: sp.Rational, level: int, cls: str) -> object:
        if frac not in nodes:
            tag = f"{int(frac.p)}_{int(frac.q)}"
            nodes[frac] = model.set_point(
                frac,
                sp.Integer(depth - level),
                ID=f"F_{tag}",
                classes=[cls],
            )
        return nodes[frac]

    _get_or_add(sp.Rational(0, 1), 0, "root")
    _get_or_add(sp.Rational(1, 1), 0, "root")

    for left, med, right, level in stern_brocot_tree(depth):
        m_pt = _get_or_add(med, level, "mediant")
        l_pt = nodes[left]
        r_pt = nodes[right]
        tag = f"{int(med.p)}_{int(med.q)}"
        model.set_segment(l_pt, m_pt, ID=f"eL_{tag}", classes=["edge"])  # type: ignore[arg-type]
        model.set_segment(r_pt, m_pt, ID=f"eR_{tag}", classes=["edge"])  # type: ignore[arg-type]

    return model
