"""Exact symbolic modeling for the Elliptic Pool & Birth-Axis Stone.

Covers Mac Baconai's December 29 five-prototype series:

- Nested prime-safe time laws ``1/k``, ``1/k^2`` (pronic first returns ``k(k+1)``),
  and ``1/k^3`` across the optical ellipse ``(F1, F2, C)``.
- The finite even-zeta energy reservoir
  ``E_0 = (1/2) * ((zeta(2) - 1) + (zeta(4) - 1) + (zeta(6) - 1))``.
- Relative prime-gap contact reach ``R_max = (p_next - p) / p``.
- Bivariate twin-focus silence ``R(t_1) * R(t_2)``.
- Zero-float ``geometor.model`` construction of the 3-4-5 optical ellipse.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import sympy as sp

from .one_ring import proper_divisors, quadrance_exact

if TYPE_CHECKING:
    from geometor.model import Model

__all__ = [
    "build_elliptic_pool_model",
    "clock_energy_release_exact",
    "elliptic_wave_returns",
    "even_zeta_energy_bank_exact",
    "pronic_first_return",
    "relative_prime_gap_reach_exact",
    "twin_focus_silence_exact",
]


def elliptic_wave_returns(t: int, power: int = 1) -> list[int]:
    """Return all emitters ``k`` in ``[2, t - 1]`` returning under speed ``1 / k^power``.

    An emitter ``k`` returns to its source at beat ``t`` precisely when
    ``k**power`` divides ``t - k``. For any prime ``t`` and any ``power >= 1``,
    this list is always empty because ``k | (t - k)`` implies ``k | t``.

    Args:
        t: Observation beat (``t >= 2``).
        power: Positive integer exponent of the wave speed law ``1 / k^power``.

    Returns:
        Sorted list of returning emitter integers ``k``.
    """
    if t < 2:
        raise ValueError("t must be >= 2")
    if power < 1:
        raise ValueError("power must be >= 1")
    return [k for k in range(2, t) if (t - k) % (k**power) == 0]


def pronic_first_return(k: int) -> int:
    """Return ``k * (k + 1)``, the exact first return time of the ``1 / k^2`` clock.

    Args:
        k: Emission beat (``k >= 2``).

    Returns:
        The pronic integer ``k * (k + 1)``.
    """
    if k < 2:
        raise ValueError("k must be >= 2")
    return k * (k + 1)


def even_zeta_energy_bank_exact() -> sp.Expr:
    """Return the exact finite even-zeta energy reservoir ``E_0``.

    Computes ``(1/2) * ((zeta(2) - 1) + (zeta(4) - 1) + (zeta(6) - 1))``
    using exact closed forms in terms of ``pi``.

    Returns:
        Exact symbolic expression for ``E_0``.
    """
    return sp.Rational(1, 2) * (
        sp.pi**2 / 6 + sp.pi**4 / 90 + sp.pi**6 / 945 - 3
    )


def clock_energy_release_exact(k: int) -> sp.Rational:
    """Return the exact energy quantum released by integer ``k >= 2``.

    Args:
        k: Integer tick (``k >= 2``).

    Returns:
        Exact rational ``(1/2) * (k^-2 + k^-4 + k^-6)``.
    """
    if k < 2:
        raise ValueError("k must be >= 2")
    return sp.Rational(1, 2) * (
        sp.Rational(1, k**2) + sp.Rational(1, k**4) + sp.Rational(1, k**6)
    )


def relative_prime_gap_reach_exact(p: int, p_next: int) -> sp.Rational:
    """Return the exact relative prime-gap contact radius ``(p_next - p) / p``.

    Args:
        p: Current prime birth time (``p >= 2``).
        p_next: Subsequent prime birth time (``p_next > p``).

    Returns:
        Exact :class:`sympy.Rational` maximum contact-ball radius.
    """
    if p < 2:
        raise ValueError("p must be >= 2")
    if p_next <= p:
        raise ValueError("p_next must be > p")
    return sp.Rational(p_next - p, p)


def _silence_product_exact(t: int) -> sp.Expr:
    """Return the exact One Ring silence product ``R(t)`` for ``t >= 2``."""
    if t < 2:
        raise ValueError("t must be >= 2")
    if t == 2:
        return sp.Integer(1)
    if proper_divisors(t):
        return sp.Integer(0)
    prod: sp.Expr = sp.Integer(1)
    for k in range(2, t):
        prod *= quadrance_exact(k, t)
    return prod


def twin_focus_silence_exact(t1: int, t2: int) -> sp.Expr:
    """Return the exact bivariate silence product ``R(t1) * R(t2)``.

    Non-zero strictly when both ``t1`` and ``t2`` are prime, defining the
    ``Point -> Edge`` transition across twin or paired focal clocks.

    Args:
        t1: First integer beat (``t1 >= 2``).
        t2: Second integer beat (``t2 >= 2``).

    Returns:
        Exact symbolic product ``R(t1) * R(t2)`` (``0`` if either is composite).
    """
    if t1 < 2 or t2 < 2:
        raise ValueError("t1 and t2 must be >= 2")
    if (t1 > 2 and proper_divisors(t1)) or (t2 > 2 and proper_divisors(t2)):
        return sp.Integer(0)
    return _silence_product_exact(t1) * _silence_product_exact(t2)


def build_elliptic_pool_model(
    a: sp.Rational = sp.Rational(1, 2),
    b: sp.Rational = sp.Rational(2, 5),
) -> Model:
    """Construct the exact symbolic optical-ellipse :class:`geometor.model.Model`.

    Defaults to the 3-4-5 optical ellipse (``a = 1/2``, ``b = 2/5``) with exact
    focal distance ``c = 3/10`` and eccentricity ``e = c/a = 3/5``.

    Args:
        a: Exact semi-major axis (``a > b > 0``).
        b: Exact semi-minor axis (``0 < b < a``).

    Returns:
        Exact symbolic ``Model`` with ``auto_intersect=False`` and zero floats.
    """
    if b <= 0 or a <= b:
        raise ValueError("axes must satisfy 0 < b < a")
    from geometor.model import Model

    c = sp.sqrt(a**2 - b**2)
    model = Model(name="elliptic_pool", auto_intersect=False)
    origin = model.given_point(sp.Integer(0), sp.Integer(0), ID="C")
    f1 = model.given_point(-c, sp.Integer(0), ID="F1")
    f2 = model.given_point(c, sp.Integer(0), ID="F2")
    v_pos = model.set_point(a, sp.Integer(0), ID="A_pos")
    v_neg = model.set_point(-a, sp.Integer(0), ID="A_neg")
    b_pos = model.set_point(sp.Integer(0), b, ID="B_pos")
    b_neg = model.set_point(sp.Integer(0), -b, ID="B_neg")

    model.set_segment(f1, f2, ID="focal_axis", classes=["given"])
    model.set_segment(v_neg, v_pos, ID="major_axis", classes=["guide"], guide=True)
    model.set_segment(b_neg, b_pos, ID="minor_axis", classes=["guide"], guide=True)

    # Focal reference circles of radius c (and center circle passing through F1, F2)
    model.construct_circle(origin, f2, ID="circle_C", classes=["center"], intersect=False)
    model.construct_circle(f1, origin, ID="circle_F1", classes=["focus"], intersect=False)
    model.construct_circle(f2, origin, ID="circle_F2", classes=["focus"], intersect=False)
    return model
