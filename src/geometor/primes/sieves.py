"""Classical and visual prime sieves with exact symbolic geometry.

Includes the Sieve of Eratosthenes and the **Matiyasevich–Stechkin parabola sieve**
(1999) on ``x = y^2``, where chords connecting ``(i^2, -i)`` and ``(j^2, j)`` cross
the ``x``-axis at exact composite abscissae ``i * j``, leaving prime points untouched.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import sympy as sp

if TYPE_CHECKING:
    from geometor.model import Model

__all__ = [
    "build_parabola_sieve_model",
    "eratosthenes_primes",
    "parabola_chord_intercept",
]


def eratosthenes_primes(limit: int) -> list[int]:
    """Return all prime numbers ``<= limit`` using the Sieve of Eratosthenes.

    Args:
        limit: Inclusive upper integer bound.

    Returns:
        Sorted list of primes not exceeding ``limit``.
    """
    if limit < 2:
        return []
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0] = 0
    sieve[1] = 0
    i = 2
    while i * i <= limit:
        if sieve[i]:
            start = i * i
            sieve[start : limit + 1 : i] = b"\x00" * ((limit - start) // i + 1)
        i += 1
    return [n for n, is_p in enumerate(sieve) if is_p]


def parabola_chord_intercept(i: int, j: int) -> sp.Integer:
    """Compute the exact ``x``-intercept of the chord joining ``(i^2, -i)`` and ``(j^2, j)``.

    On the parabola ``x = y^2``, the line through ``(i^2, -i)`` and ``(j^2, j)``
    always meets ``y = 0`` at ``x = i * j`` for integers ``i, j >= 2``.

    Args:
        i: Lower-branch integer parameter (``i >= 2``).
        j: Upper-branch integer parameter (``j >= 2``).

    Returns:
        Exact :class:`sympy.Integer` equal to ``i * j``.
    """
    if i < 2 or j < 2:
        raise ValueError("i and j must be >= 2")
    x1, y1 = sp.Integer(i * i), sp.Integer(-i)
    x2, y2 = sp.Integer(j * j), sp.Integer(j)
    # Linear interpolation to y = 0: x = x1 - y1 * (x2 - x1) / (y2 - y1)
    intercept = sp.simplify(x1 - y1 * (x2 - x1) / (y2 - y1))
    return sp.Integer(int(intercept))


def build_parabola_sieve_model(limit: int) -> Model:
    """Build an exact symbolic Matiyasevich–Stechkin parabola sieve model up to ``limit``.

    Places lattice points ``(i^2, -i)`` and ``(j^2, j)`` on ``x = y^2``, connects
    every pair with ``2 <= i <= j`` and ``i * j <= limit``, and registers each
    composite intercept ``(i * j, 0)`` alongside the untouched prime points ``(p, 0)``.

    Args:
        limit: Inclusive maximum integer abscissa to sieve (``limit >= 4``).

    Returns:
        Exact symbolic :class:`geometor.model.Model` with ``auto_intersect=False``.
    """
    if limit < 4:
        raise ValueError("limit must be >= 4")
    from geometor.model import Model

    model = Model(name=f"parabola_sieve_{limit}", auto_intersect=False)
    origin = model.given_point(sp.Integer(0), sp.Integer(0), ID="O")
    unit = model.given_point(sp.Integer(1), sp.Integer(0), ID="U")
    model.construct_line(origin, unit, ID="axis_x", classes=["given"], intersect=False)

    max_k = limit // 2
    lower_pts: dict[int, object] = {}
    upper_pts: dict[int, object] = {}
    for k in range(2, max_k + 1):
        lower_pts[k] = model.set_point(
            sp.Integer(k * k), sp.Integer(-k), ID=f"L_{k}", guide=True
        )
        upper_pts[k] = model.set_point(
            sp.Integer(k * k), sp.Integer(k), ID=f"U_{k}", guide=True
        )

    composites_seen: set[int] = set()
    for i in range(2, max_k + 1):
        for j in range(i, limit // i + 1):
            prod = int(parabola_chord_intercept(i, j))
            if prod > limit:
                continue
            model.set_segment(
                lower_pts[i],  # type: ignore[arg-type]
                upper_pts[j],  # type: ignore[arg-type]
                ID=f"c_{i}_{j}",
                classes=["chord"],
            )
            if prod not in composites_seen:
                composites_seen.add(prod)
                model.set_point(
                    sp.Integer(prod),
                    sp.Integer(0),
                    ID=f"m_{prod}",
                    classes=["composite"],
                )

    for p in eratosthenes_primes(limit):
        model.set_point(sp.Integer(p), sp.Integer(0), ID=f"p_{p}", classes=["prime"])

    return model
