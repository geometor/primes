"""Exact Rational Trigonometry & spectral aura analysis for 3-gap prime triangles.

Models any four consecutive odd primes ``(p0, p1, p2, p3)`` as three consecutive
prime-gap edges ``(a, b, c) = (p1 - p0, p2 - p1, p3 - p2)``, using exact
Archimedes quadrea, Wildberger spreads, circumradius/inradius quadrances, and
composite One-Ring divisor return auras.
"""

from __future__ import annotations

import math
from collections import Counter
from typing import TYPE_CHECKING, Any

import sympy as sp

from .one_ring import proper_divisors
from .sieves import eratosthenes_primes

if TYPE_CHECKING:
    from geometor.model import Model

__all__ = [
    "build_gap_triangle_model",
    "combined_gap_aura",
    "gap_triangle_invariants",
    "scan_gap_triangles",
]


def _fold_freq_hz(k: int) -> float:
    """Fold ``1760 / k`` Hz into ``[110, 880]`` Hz — exact One Ring tuning."""
    f = 1760.0 / max(1, k)
    while f < 110.0:
        f *= 2.0
    while f > 880.0:
        f /= 2.0
    return f


def gap_triangle_invariants(p0: int, p1: int, p2: int, p3: int) -> dict[str, Any]:
    """Compute exact rational triangle invariants for four consecutive primes.

    Because every odd prime gap is even, ``area_sq = A / 16`` is always an exact
    integer for odd-prime tuples ``(p0, p1, p2, p3)``.

    Args:
        p0: First prime in the 4-prime window.
        p1: Second prime (``p1 > p0``).
        p2: Third prime (``p2 > p1``).
        p3: Fourth prime (``p3 > p2``).

    Returns:
        Dictionary of exact symbolic invariants, shape/angle classification, and flags.
    """
    if not (p0 < p1 < p2 < p3):
        raise ValueError("primes must be strictly increasing: p0 < p1 < p2 < p3")
    a, b, c = p1 - p0, p2 - p1, p3 - p2
    x, y, z = sorted((a, b, c))
    perimeter = a + b + c
    semiperimeter = sp.Rational(perimeter, 2)

    if x + y < z:
        return {
            "primes": (p0, p1, p2, p3),
            "sides": (a, b, c),
            "sorted_sides": (x, y, z),
            "status": "broken",
            "perimeter": perimeter,
            "semiperimeter": semiperimeter,
            "quadrea": sp.Integer(0),
            "area_sq": sp.Integer(0),
            "angle_class": None,
            "shape_class": None,
            "circumradius_sq": None,
            "inradius_sq": None,
            "spreads": None,
            "is_pythagorean": False,
            "is_heronian": False,
            "is_equable": False,
        }
    if x + y == z:
        return {
            "primes": (p0, p1, p2, p3),
            "sides": (a, b, c),
            "sorted_sides": (x, y, z),
            "status": "flat",
            "perimeter": perimeter,
            "semiperimeter": semiperimeter,
            "quadrea": sp.Integer(0),
            "area_sq": sp.Integer(0),
            "angle_class": None,
            "shape_class": None,
            "circumradius_sq": None,
            "inradius_sq": None,
            "spreads": None,
            "is_pythagorean": False,
            "is_heronian": False,
            "is_equable": False,
        }

    quadrea = sp.Integer((a + b + c) * (-a + b + c) * (a - b + c) * (a + b - c))
    area_sq = sp.Rational(quadrea, 16)
    circumradius_sq = sp.Rational((a * b * c) ** 2, quadrea)
    inradius_sq = area_sq / (semiperimeter**2)

    s_a = sp.Rational(quadrea, 4 * b * b * c * c)
    s_b = sp.Rational(quadrea, 4 * a * a * c * c)
    s_c = sp.Rational(quadrea, 4 * a * a * b * b)

    d2 = x * x + y * y - z * z
    if d2 > 0:
        angle_class = "acute"
    elif d2 == 0:
        angle_class = "right"
    else:
        angle_class = "obtuse"

    if x == y == z:
        shape_class = "equilateral"
    elif x == y or y == z:
        shape_class = "isosceles"
    else:
        shape_class = "scalene"

    is_heronian = False
    if area_sq.q == 1:
        area_int = int(area_sq.p)
        rt = math.isqrt(area_int)
        is_heronian = rt * rt == area_int

    return {
        "primes": (p0, p1, p2, p3),
        "sides": (a, b, c),
        "sorted_sides": (x, y, z),
        "status": "closed",
        "perimeter": perimeter,
        "semiperimeter": semiperimeter,
        "quadrea": quadrea,
        "area_sq": area_sq,
        "angle_class": angle_class,
        "shape_class": shape_class,
        "circumradius_sq": circumradius_sq,
        "inradius_sq": inradius_sq,
        "spreads": (s_a, s_b, s_c),
        "is_pythagorean": d2 == 0,
        "is_heronian": is_heronian,
        "is_equable": bool(area_sq == perimeter**2),
    }


def combined_gap_aura(p0: int, p1: int, p2: int, p3: int) -> dict[str, Any]:
    """Compute the composite divisor-return aura inside each of the three prime gaps.

    Args:
        p0: First prime in the 4-prime window.
        p1: Second prime (``p1 > p0``).
        p2: Third prime (``p2 > p1``).
        p3: Fourth prime (``p3 > p2``).

    Returns:
        Dictionary with per-edge hit counts, total proper-divisor return hits,
        distinct emitter divisors, and folded ``1760/k`` Hz frequencies.
    """
    if not (p0 < p1 < p2 < p3):
        raise ValueError("primes must be strictly increasing: p0 < p1 < p2 < p3")
    edges = ((p0, p1), (p1, p2), (p2, p3))
    edge_hits: list[int] = []
    emitters: set[int] = set()
    for lo, hi in edges:
        hits = 0
        for m in range(lo + 1, hi):
            divs = proper_divisors(m)
            hits += len(divs)
            emitters.update(divs)
        edge_hits.append(hits)
    sorted_emitters = sorted(emitters)
    return {
        "edge_hits": tuple(edge_hits),
        "total_hits": sum(edge_hits),
        "interior_composites": (p3 - p0) - 3,
        "distinct_emitters": sorted_emitters,
        "folded_freqs_hz": [round(_fold_freq_hz(k), 2) for k in sorted_emitters[:16]],
    }


def scan_gap_triangles(limit: int) -> dict[str, Any]:
    """Scan all consecutive 4-odd-prime windows with ``p3 <= limit``.

    Args:
        limit: Upper bound for ``p3`` (must be ``>= 11``).

    Returns:
        Census summary dictionary with counts, shape distributions, and first occurrences.
    """
    if limit < 11:
        raise ValueError("limit must be >= 11")
    op = [p for p in eratosthenes_primes(limit) if p >= 3]
    counts: dict[str, Any] = {
        "limit": limit,
        "total": 0,
        "closed": 0,
        "flat": 0,
        "broken": 0,
        "acute": 0,
        "right": 0,
        "obtuse": 0,
        "equilateral": 0,
        "isosceles": 0,
        "scalene": 0,
        "heronian": 0,
        "equable": 0,
        "first_closed": None,
        "first_equilateral": None,
        "first_pythagorean": None,
        "first_heronian": None,
    }
    pyth_shapes: Counter[tuple[int, int, int]] = Counter()
    top_shapes: Counter[tuple[int, int, int]] = Counter()

    for i in range(len(op) - 3):
        p0, p1, p2, p3 = op[i], op[i + 1], op[i + 2], op[i + 3]
        inv = gap_triangle_invariants(p0, p1, p2, p3)
        counts["total"] += 1
        st = inv["status"]
        counts[st] += 1
        if st != "closed":
            continue
        if counts["first_closed"] is None:
            counts["first_closed"] = inv["primes"]
        counts[inv["angle_class"]] += 1
        counts[inv["shape_class"]] += 1
        s_tup = inv["sorted_sides"]
        top_shapes[s_tup] += 1
        if inv["shape_class"] == "equilateral" and counts["first_equilateral"] is None:
            counts["first_equilateral"] = inv["primes"]
        if inv["is_pythagorean"]:
            pyth_shapes[s_tup] += 1
            if counts["first_pythagorean"] is None:
                counts["first_pythagorean"] = inv["primes"]
        if inv["is_heronian"]:
            counts["heronian"] += 1
            if counts["first_heronian"] is None:
                counts["first_heronian"] = inv["primes"]
        if inv["is_equable"]:
            counts["equable"] += 1

    counts["pythagorean_shapes"] = dict(pyth_shapes.most_common())
    counts["top_shapes"] = top_shapes.most_common(10)
    return counts


def build_gap_triangle_model(a: int = 6, b: int = 8, c: int = 10) -> Model:
    """Construct an exact symbolic :class:`geometor.model.Model` for a closed gap triangle.

    Places side ``b`` along the x-axis from ``A = (0, 0)`` to ``C = (b, 0)``,
    with ``BC = a`` and ``AB = c``. Defaults to the unique equable consecutive
    prime-gap triangle ``(6, 8, 10)`` from ``(677, 683, 691, 701)``.

    Args:
        a: Side length opposite vertex ``A`` (``a > 0``).
        b: Base side length ``AC`` (``b > 0``).
        c: Side length opposite vertex ``C`` (``c > 0``).

    Returns:
        Exact symbolic ``Model`` with circumcircle, incircle, and Euler ``OI`` segment.
    """
    x, y, z = sorted((a, b, c))
    if x <= 0 or x + y <= z:
        raise ValueError("sides must form a strictly closed triangle")
    from geometor.model import Model

    quadrea = sp.Integer((a + b + c) * (-a + b + c) * (a - b + c) * (a + b - c))
    bx = sp.Rational(b * b + c * c - a * a, 2 * b)
    by = sp.simplify(sp.sqrt(quadrea) / (2 * b))

    # Exact circumcenter O and incenter I
    ox = sp.Rational(b, 2)
    oy = sp.simplify((bx * bx + by * by - b * bx) / (2 * by))
    p = sp.Integer(a + b + c)
    ix = sp.simplify((b * bx + c * b) / p)
    iy = sp.simplify((b * by) / p)

    model = Model(name=f"gap_triangle_{a}_{b}_{c}", auto_intersect=False)
    pt_a = model.given_point(sp.Integer(0), sp.Integer(0), ID="A")
    pt_c = model.given_point(sp.Integer(b), sp.Integer(0), ID="C")
    pt_b = model.set_point(bx, by, ID="B")
    pt_o = model.set_point(ox, oy, ID="O")
    pt_i = model.set_point(ix, iy, ID="I")
    pt_touch = model.set_point(ix, sp.Integer(0), ID="T", guide=True)

    model.set_segment(pt_a, pt_c, ID="side_b", classes=["given"])
    model.set_segment(pt_c, pt_b, ID="side_a", classes=["given"])
    model.set_segment(pt_b, pt_a, ID="side_c", classes=["given"])
    model.set_segment(pt_o, pt_i, ID="euler_OI", classes=["guide"], guide=True)

    model.construct_circle(pt_o, pt_a, ID="circumcircle", classes=["circum"], intersect=False)
    model.construct_circle(pt_i, pt_touch, ID="incircle", classes=["inscribed"], intersect=False)
    return model
