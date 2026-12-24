"""Exact symbolic Farey sequences and Ford circles.

Models **Lester R. Ford Sr.**'s tangent circle packing (1938), where each reduced
rational ``p/q`` corresponds to a circle centered at ``(p/q, 1/(2*q^2))`` of radius
``1/(2*q^2)`` tangent to the real axis. Two distinct Ford circles ``C(p/q)`` and
``C(r/s)`` are mutually tangent if and only if ``|p*s - q*r| == 1``.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING

import sympy as sp

if TYPE_CHECKING:
    from geometor.model import Model

__all__ = [
    "are_ford_tangent",
    "build_ford_circles_model",
    "farey_sequence",
    "ford_circle_params",
    "ford_prime_comb",
    "ford_water_drops",
]


def farey_sequence(max_q: int) -> list[sp.Rational]:
    """Return the Farey sequence ``F_{max_q}`` of reduced rationals in ``[0, 1]``.

    Args:
        max_q: Maximum positive denominator (``max_q >= 1``).

    Returns:
        Sorted list of exact :class:`sympy.Rational` fractions ``p/q`` with
        ``0 <= p <= q <= max_q`` and ``gcd(p, q) == 1``.
    """
    if max_q < 1:
        raise ValueError("max_q must be >= 1")
    fractions: list[sp.Rational] = []
    for q in range(1, max_q + 1):
        for p in range(0, q + 1):
            if math.gcd(p, q) == 1:
                fractions.append(sp.Rational(p, q))
    fractions.sort()
    return fractions


def ford_circle_params(
    frac: sp.Rational,
) -> tuple[sp.Rational, sp.Rational, sp.Rational]:
    """Return exact center ``(cx, cy)`` and radius ``r`` of the Ford circle at ``frac``.

    Args:
        frac: Exact rational number ``p/q``.

    Returns:
        Tuple ``(cx, cy, r)`` equal to ``(p/q, 1/(2*q^2), 1/(2*q^2))``.
    """
    rat = sp.Rational(frac)
    q = int(rat.q)
    radius = sp.Rational(1, 2 * q * q)
    return (rat, radius, radius)


def are_ford_tangent(f1: sp.Rational, f2: sp.Rational) -> bool:
    """Return ``True`` iff the Ford circles of ``f1`` and ``f2`` are mutually tangent.

    Args:
        f1: First reduced rational.
        f2: Second reduced rational.

    Returns:
        ``True`` when ``|p1*q2 - p2*q1| == 1``.
    """
    r1 = sp.Rational(f1)
    r2 = sp.Rational(f2)
    return abs(int(r1.p) * int(r2.q) - int(r2.p) * int(r1.q)) == 1


def build_ford_circles_model(max_q: int) -> Model:
    """Construct an exact symbolic Ford-circles :class:`geometor.model.Model` on ``[0, 1]``.

    Places the baseline ``y = 0``, each Ford circle ``C(p/q)`` for ``p/q`` in
    ``F_{max_q}``, each base tangency point ``(p/q, 0)``, and the exact pairwise
    tangency points between adjacent Farey fractions. Contains zero ``sp.Float`` values.

    Args:
        max_q: Maximum denominator order ``max_q >= 1``.

    Returns:
        Exact symbolic :class:`geometor.model.Model` with ``auto_intersect=False``.
    """
    if max_q < 1:
        raise ValueError("max_q must be >= 1")
    from geometor.model import Model

    seq = farey_sequence(max_q)
    model = Model(name=f"ford_circles_q{max_q}", auto_intersect=False)
    origin = model.given_point(sp.Integer(0), sp.Integer(0), ID="O")
    unit = model.given_point(sp.Integer(1), sp.Integer(0), ID="U")
    model.construct_line(origin, unit, ID="axis_x", classes=["given"], intersect=False)

    centers: dict[sp.Rational, object] = {}
    radii: dict[sp.Rational, sp.Rational] = {}
    for frac in seq:
        cx, cy, radius = ford_circle_params(frac)
        p_val, q_val = int(frac.p), int(frac.q)
        tag = f"{p_val}_{q_val}"
        base_pt = (
            origin
            if frac == 0
            else (
                unit
                if frac == 1
                else model.set_point(cx, sp.Integer(0), ID=f"b_{tag}", classes=["base"])
            )
        )
        center_pt = model.set_point(cx, cy, ID=f"c_{tag}", guide=True)
        model.construct_circle(
            center_pt,
            base_pt,  # type: ignore[arg-type]
            ID=f"C_{tag}",
            classes=["ford" if q_val <= 3 else "ford_minor"],
            intersect=False,
        )
        centers[frac] = (cx, cy)
        radii[frac] = radius

    for i, f1 in enumerate(seq):
        for f2 in seq[i + 1 :]:
            if are_ford_tangent(f1, f2):
                cx1, cy1 = centers[f1]  # type: ignore[misc]
                cx2, cy2 = centers[f2]  # type: ignore[misc]
                r1, r2 = radii[f1], radii[f2]
                tx = sp.Rational(cx1 * r2 + cx2 * r1, r1 + r2)
                ty = sp.Rational(cy1 * r2 + cy2 * r1, r1 + r2)
                t_id = f"t_{int(f1.p)}_{int(f1.q)}__{int(f2.p)}_{int(f2.q)}"
                model.set_point(tx, ty, ID=t_id, classes=["tangent"])

    return model


def ford_prime_comb(n: int) -> list[dict[str, object]]:
    """Return the Ford Prime Comb decomposition for slots ``k/n`` (``1 <= k < n``).

    Each slot ``k/n`` reduces to ``p/q`` with ``q <= n``. A slot is *fresh*
    when ``q == n`` (surviving at height ``1/(2n^2)``); otherwise it is
    *eclipsed* by an ancestor Ford circle ``C(p/q)`` strictly above it.
    All ``n - 1`` slots are fresh if and only if ``n`` is prime
    (``phi(n) == n - 1``).
    """
    if n < 2:
        raise ValueError("n must be >= 2")
    slot_y = sp.Rational(1, 2 * n * n)
    comb: list[dict[str, object]] = []
    for k in range(1, n):
        frac = sp.Rational(k, n)
        q_red = int(frac.q)
        comb.append(
            {
                "k": k,
                "fraction": frac,
                "reduced_q": q_red,
                "is_fresh": q_red == n,
                "ancestor_circle": ford_circle_params(frac),
                "slot_y": slot_y,
            }
        )
    return comb


def ford_water_drops(n: int) -> list[dict[str, object]]:
    """Map every HPIM shortfall / One Ring phase ``delta_k(n)`` onto its Ford circle.

    For each divisor-test modulus ``k = 2 .. n - 1``, computes
    ``delta = (n mod k) / k``, places it at ``C(delta)``, flags whether it
    collapses onto ``C(0/1)`` (a composite return), and records the One Ring
    quadrance ``4 * sin^2(pi * n / k)``. Zero entries hit ``C(0/1)`` if and
    only if ``n`` is prime.
    """
    if n < 3:
        raise ValueError("n must be >= 3")
    drops: list[dict[str, object]] = []
    for k in range(2, n):
        delta = sp.Rational(n % k, k)
        drops.append(
            {
                "k": k,
                "delta": delta,
                "circle": ford_circle_params(delta),
                "is_zero_return": (n % k == 0),
                "quadrance": 4.0 * math.sin(math.pi * n / k) ** 2,
            }
        )
    return drops
