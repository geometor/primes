"""Exact symbolic modeling for Mac Baconai's *One Ring to Rule Them All*.

Models a circular pool of radius ``1/2`` emitting pulses at integer beats ``k >= 2``
with speed ``1/k``, alongside the coupled Euler phase ring ``z_k(t) = exp(2*pi*i*(t-k)/k)``
and Rational Trigonometry chord quadrances ``Q_k(t) = |1 - z_k(t)|^2 = 4*sin^2(pi*t/k)``.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING

import sympy as sp

if TYPE_CHECKING:
    from geometor.model import Model

__all__ = [
    "build_phase_model",
    "build_pool_model",
    "phase_point_exact",
    "prime_factors",
    "proper_divisors",
    "quadrance_exact",
    "ripple_direction",
    "ripple_radius_exact",
    "silence_product_log",
]


def ripple_radius_exact(k: int, t: int) -> sp.Rational:
    """Return the exact rational ripple radius ``r_k(t)`` in ``[0, 1/2]``.

    Args:
        k: Emission beat / period (``k >= 2``).
        t: Observation beat (``t >= k``).

    Returns:
        Exact :class:`sympy.Rational` radius on a disk of radius ``1/2``.
    """
    if k < 2:
        raise ValueError("k must be >= 2")
    if t < k:
        raise ValueError("t must be >= k")
    rem = sp.Rational(t % k, k)
    return rem if rem <= sp.Rational(1, 2) else 1 - rem


def ripple_direction(k: int, t: int) -> str:
    """Classify pulse ``k`` at beat ``t`` as returning, rim, outward, or inward.

    Args:
        k: Emission beat / period (``k >= 2``).
        t: Observation beat (``t >= k``).

    Returns:
        One of ``"return"``, ``"rim"``, ``"outward"``, or ``"inward"``.
    """
    if k < 2:
        raise ValueError("k must be >= 2")
    if t < k:
        raise ValueError("t must be >= k")
    m = t % k
    if m == 0:
        return "return"
    if 2 * m == k:
        return "rim"
    if 2 * m < k:
        return "outward"
    return "inward"


def phase_point_exact(k: int, t: int) -> tuple[sp.Expr, sp.Expr]:
    """Compute the exact symbolic phase point ``z_k(t) = exp(2*pi*i*(t-k)/k)``.

    Args:
        k: Emission beat / period (``k >= 2``).
        t: Observation beat (``t >= 2``).

    Returns:
        Exact ``(cos(theta), sin(theta))`` pair as SymPy expressions.
    """
    if k < 2:
        raise ValueError("k must be >= 2")
    theta = 2 * sp.pi * sp.Rational(t - k, k)
    return (sp.simplify(sp.cos(theta)), sp.simplify(sp.sin(theta)))


def quadrance_exact(k: int, t: int) -> sp.Expr:
    """Compute the exact Rational Trigonometry quadrance ``|1 - z_k(t)|^2``.

    Args:
        k: Emission beat / period (``k >= 2``).
        t: Observation beat.

    Returns:
        Exact symbolic expression equal to ``4 * sin^2(pi * t / k)``.
    """
    if k < 2:
        raise ValueError("k must be >= 2")
    return sp.simplify(4 * sp.sin(sp.pi * sp.Rational(t, k)) ** 2)


def proper_divisors(n: int) -> list[int]:
    """Return all nontrivial proper divisors ``k`` with ``2 <= k <= n - 1``.

    Args:
        n: Target integer.

    Returns:
        Sorted list of returning ripple indices for blind emission at beat ``n``.
    """
    if n < 2:
        return []
    return [k for k in range(2, n) if n % k == 0]


def prime_factors(n: int) -> list[int]:
    """Return distinct prime divisors strictly less than ``n``.

    Args:
        n: Target integer.

    Returns:
        Sorted list of returning prime wave indices for silence-triggered emission.
    """
    if n < 2:
        return []
    return [p for p in range(2, n) if n % p == 0 and bool(sp.isprime(p))]


def silence_product_log(t: int) -> float | None:
    """Compute ``ln R(t) = sum(ln(4 * sin^2(pi * t / k)))`` safely without underflow.

    Returns ``None`` when ``t`` is composite (at least one factor vanishes).

    Args:
        t: Integer beat (``t >= 2``).

    Returns:
        Natural log of ``R(t)`` for prime ``t`` (``0.0`` at ``t == 2``), or ``None``.
    """
    if t < 2:
        raise ValueError("t must be >= 2")
    if t == 2:
        return 0.0
    if not bool(sp.isprime(t)):
        return None
    return sum(math.log(4.0 * math.sin(math.pi * t / k) ** 2) for k in range(2, t))


def build_pool_model(t: int) -> Model:
    """Construct the exact rational circular-pool :class:`geometor.model.Model` at beat ``t``.

    Args:
        t: Integer beat (``t >= 2``).

    Returns:
        Exact symbolic ``Model`` with ``auto_intersect=False`` and zero floats.
    """
    if t < 2:
        raise ValueError("t must be >= 2")
    from geometor.model import Model

    model = Model(name=f"one_ring_pool_t{t}", auto_intersect=False)
    origin = model.given_point(sp.Integer(0), sp.Integer(0), ID="O")
    rim_pt = model.given_point(sp.Rational(1, 2), sp.Integer(0), ID="R")
    model.construct_circle(origin, rim_pt, ID="rim", classes=["given"], intersect=False)

    seen_radii: set[sp.Rational] = set()
    for k in range(2, t):
        radius = ripple_radius_exact(k, t)
        if radius > 0 and radius not in seen_radii:
            seen_radii.add(radius)
            direction = ripple_direction(k, t)
            rad_pt = model.set_point(radius, sp.Integer(0), ID=f"r_{k}", guide=True)
            model.construct_circle(
                origin,
                rad_pt,
                ID=f"w_{k}",
                classes=[direction],
                guide=(direction == "inward"),
                intersect=False,
            )
    return model


def build_phase_model(t: int) -> Model:
    """Construct the exact symbolic Euler phase-ring :class:`geometor.model.Model` at beat ``t``.

    Skips creating degenerate zero-length segments whenever ``z_k(t) == (1, 0)``.

    Args:
        t: Integer beat (``t >= 2``).

    Returns:
        Exact symbolic ``Model`` with ``auto_intersect=False`` and zero floats.
    """
    if t < 2:
        raise ValueError("t must be >= 2")
    from geometor.model import Model

    model = Model(name=f"one_ring_phase_t{t}", auto_intersect=False)
    origin = model.given_point(sp.Integer(0), sp.Integer(0), ID="O")
    apex = model.given_point(sp.Integer(1), sp.Integer(0), ID="1")
    model.construct_circle(origin, apex, ID="unit_ring", classes=["given"], intersect=False)

    for k in range(2, t):
        cx, cy = phase_point_exact(k, t)
        phase_pt = model.set_point(cx, cy, ID=f"z_{k}")
        if phase_pt != apex:
            model.set_segment(apex, phase_pt, ID=f"q_{k}", classes=["quadrance"])
    return model
