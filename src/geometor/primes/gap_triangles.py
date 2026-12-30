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
    "cyclic_quad_invariants",
    "gap_tetrahedron_invariants",
    "gap_triangle_invariants",
    "scan_gap_triangles",
    "scan_prime_simplices",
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


def cyclic_quad_invariants(p0: int, p1: int, p2: int, p3: int, p4: int) -> dict[str, Any]:
    """Compute exact Brahmagupta invariants for a 4-gap cyclic quadrilateral.

    Models five consecutive primes ``(p0, p1, p2, p3, p4)`` as four consecutive
    prime-gap edges ``(a, b, c, d)``. For odd primes, the semiperimeter
    ``s = (p4 - p0) / 2`` is always an exact integer, so ``area_sq`` is an exact
    integer whenever the quadrilateral closes.

    Args:
        p0: First prime in the 5-prime window.
        p1: Second prime (``p1 > p0``).
        p2: Third prime (``p2 > p1``).
        p3: Fourth prime (``p3 > p2``).
        p4: Fifth prime (``p4 > p3``).

    Returns:
        Dictionary with exact side lengths, perimeter, semiperimeter, closure
        status, Brahmagupta ``area_sq``, integer-area flag, and equable flag.
    """
    if not (p0 < p1 < p2 < p3 < p4):
        raise ValueError("primes must be strictly increasing: p0 < p1 < p2 < p3 < p4")
    a, b, c, d = p1 - p0, p2 - p1, p3 - p2, p4 - p3
    perimeter = a + b + c + d
    semiperimeter = sp.Rational(perimeter, 2)
    max_side = max(a, b, c, d)

    if max_side > semiperimeter:
        status = "broken"
        area_sq = sp.Integer(0)
    elif max_side == semiperimeter:
        status = "flat"
        area_sq = sp.Integer(0)
    else:
        status = "closed"
        area_sq = sp.simplify(
            (semiperimeter - a)
            * (semiperimeter - b)
            * (semiperimeter - c)
            * (semiperimeter - d)
        )

    is_brahmagupta_integer = False
    if status == "closed" and area_sq.q == 1:
        area_int = int(area_sq.p)
        rt = math.isqrt(area_int)
        is_brahmagupta_integer = rt * rt == area_int

    return {
        "primes": (p0, p1, p2, p3, p4),
        "sides": (a, b, c, d),
        "status": status,
        "perimeter": perimeter,
        "semiperimeter": semiperimeter,
        "area_sq": area_sq,
        "is_brahmagupta_integer": is_brahmagupta_integer,
        "is_equable": bool(status == "closed" and area_sq == perimeter**2),
    }


def _face_valid_and_area_sq(x: int, y: int, z: int) -> tuple[bool, sp.Rational]:
    """Return strict triangle validity and exact ``area_sq`` for edges ``(x, y, z)``."""
    if x + y <= z or x + z <= y or y + z <= x:
        return False, sp.Integer(0)
    q = (x + y + z) * (-x + y + z) * (x - y + z) * (x + y - z)
    return True, sp.Rational(q, 16)


def gap_tetrahedron_invariants(
    p0: int,
    p1: int,
    p2: int,
    p3: int,
    p4: int,
    p5: int,
    p6: int,
) -> dict[str, Any]:
    """Compute exact 3D Cayley–Menger invariants for a 6-gap prime tetrahedron.

    Maps six consecutive prime gaps ``(g0, g1, g2, g3, g4, g5)`` onto the six
    edges of simplex ``0–1–2–3``: base triangle ``(d01=g0, d12=g1, d02=g2)``
    and apex edges ``(d03=g3, d13=g4, d23=g5)``.

    Args:
        p0: First prime in the 7-prime window.
        p1: Second prime (``p1 > p0``).
        p2: Third prime (``p2 > p1``).
        p3: Fourth prime (``p3 > p2``).
        p4: Fifth prime (``p4 > p3``).
        p5: Sixth prime (``p5 > p4``).
        p6: Seventh prime (``p6 > p5``).

    Returns:
        Dictionary with exact Cayley–Menger ``cm_288v2``, ``volume_sq``,
        face validity/areas, regularity flag, and exact integer volume if any.
    """
    primes = (p0, p1, p2, p3, p4, p5, p6)
    if any(primes[i] >= primes[i + 1] for i in range(6)):
        raise ValueError("primes must be strictly increasing: p0 < p1 < ... < p6")
    g0, g1, g2, g3, g4, g5 = (primes[i + 1] - primes[i] for i in range(6))
    d01, d12, d02, d03, d13, d23 = g0, g1, g2, g3, g4, g5

    face_tuples = (
        (d01, d12, d02),
        (d01, d13, d03),
        (d02, d23, d03),
        (d12, d23, d13),
    )
    face_checks = [_face_valid_and_area_sq(x, y, z) for x, y, z in face_tuples]
    faces_valid = all(ok for ok, _ in face_checks)
    face_area_sqs = tuple(a2 for _, a2 in face_checks)

    big_u, big_v, big_w = d01 * d01, d02 * d02, d03 * d03
    sml_u, sml_v, sml_w = d23 * d23, d13 * d13, d12 * d12
    val144 = (
        big_u * sml_u * (big_v + sml_v + big_w + sml_w - big_u - sml_u)
        + big_v * sml_v * (big_u + sml_u + big_w + sml_w - big_v - sml_v)
        + big_w * sml_w * (big_u + sml_u + big_v + sml_v - big_w - sml_w)
        - big_u * big_v * sml_w
        - big_u * sml_v * big_w
        - sml_u * big_v * big_w
        - sml_u * sml_v * sml_w
    )
    cm_288v2 = 2 * val144
    is_valid = bool(faces_valid and cm_288v2 > 0)
    volume_sq = sp.Rational(cm_288v2, 288) if is_valid else sp.Integer(0)

    is_integer_volume = False
    volume_int: int | None = None
    if is_valid and cm_288v2 % 288 == 0:
        v2 = cm_288v2 // 288
        rt = math.isqrt(v2)
        if rt * rt == v2:
            is_integer_volume = True
            volume_int = rt

    return {
        "primes": primes,
        "gaps": (g0, g1, g2, g3, g4, g5),
        "faces_valid": faces_valid,
        "cm_288v2": cm_288v2,
        "volume_sq": volume_sq,
        "is_valid": is_valid,
        "is_integer_volume": is_integer_volume,
        "volume_int": volume_int,
        "face_area_sqs": face_area_sqs,
        "is_regular": len({g0, g1, g2, g3, g4, g5}) == 1,
    }


def scan_prime_simplices(limit: int) -> dict[str, Any]:
    """Scan triad chains, 4-gap cyclic quads, and 6-gap 3D tetrahedra up to ``limit``.

    Args:
        limit: Upper bound for primes scanned (must be ``>= 23``).

    Returns:
        Summary dictionary with longest closed/Pythagorean chains, cyclic quad
        counts, and 3D Cayley–Menger tetrahedron counts and landmarks.
    """
    if limit < 23:
        raise ValueError("limit must be >= 23")
    op = [p for p in eratosthenes_primes(limit) if p >= 3]
    gaps = [op[i + 1] - op[i] for i in range(len(op) - 1)]
    n_gaps = len(gaps)

    # 1. Consecutive closed & Pythagorean triad chains
    max_triad_len = cur_triad = max_triad_i = 0
    max_pyth_len = cur_pyth = max_pyth_i = 0
    for i in range(n_gaps - 2):
        x, y, z = sorted((gaps[i], gaps[i + 1], gaps[i + 2]))
        is_closed = x + y > z
        is_pyth = is_closed and (x * x + y * y == z * z)
        if is_closed:
            cur_triad += 1
            if cur_triad > max_triad_len:
                max_triad_len = cur_triad
                max_triad_i = i - cur_triad + 1
        else:
            cur_triad = 0
        if is_pyth:
            cur_pyth += 1
            if cur_pyth > max_pyth_len:
                max_pyth_len = cur_pyth
                max_pyth_i = i - cur_pyth + 1
        else:
            cur_pyth = 0

    # 2. 4-gap Brahmagupta cyclic quads
    quad_total = max(0, n_gaps - 3)
    quad_closed = quad_brahmagupta_int = quad_equable = 0
    for i in range(quad_total):
        a, b, c, d = gaps[i], gaps[i + 1], gaps[i + 2], gaps[i + 3]
        perim = a + b + c + d
        s = perim // 2
        if s > max(a, b, c, d):
            quad_closed += 1
            a2 = (s - a) * (s - b) * (s - c) * (s - d)
            rt = math.isqrt(a2)
            if rt * rt == a2:
                quad_brahmagupta_int += 1
                if rt == perim:
                    quad_equable += 1

    # 3. 6-gap 3D Cayley-Menger tetrahedra
    tet_total = max(0, n_gaps - 5)
    tet_valid = tet_integer_vol = 0
    first_tets: list[dict[str, Any]] = []
    integer_vol_tets: list[dict[str, Any]] = []
    for i in range(tet_total):
        g0, g1, g2, g3, g4, g5 = gaps[i : i + 6]
        if (
            g0 + g1 <= g2
            or g0 + g2 <= g1
            or g1 + g2 <= g0
            or g0 + g4 <= g3
            or g0 + g3 <= g4
            or g3 + g4 <= g0
            or g2 + g5 <= g3
            or g2 + g3 <= g5
            or g3 + g5 <= g2
            or g1 + g5 <= g4
            or g1 + g4 <= g5
            or g4 + g5 <= g1
        ):
            continue
        big_u, big_v, big_w = g0 * g0, g2 * g2, g3 * g3
        sml_u, sml_v, sml_w = g5 * g5, g4 * g4, g1 * g1
        val144 = (
            big_u * sml_u * (big_v + sml_v + big_w + sml_w - big_u - sml_u)
            + big_v * sml_v * (big_u + sml_u + big_w + sml_w - big_v - sml_v)
            + big_w * sml_w * (big_u + sml_u + big_v + sml_v - big_w - sml_w)
            - big_u * big_v * sml_w
            - big_u * sml_v * big_w
            - sml_u * big_v * big_w
            - sml_u * sml_v * sml_w
        )
        if val144 <= 0:
            continue
        cm_288v2 = 2 * val144
        tet_valid += 1
        rec: dict[str, Any] = {
            "p0": op[i],
            "gaps": (g0, g1, g2, g3, g4, g5),
            "cm_288v2": cm_288v2,
        }
        if len(first_tets) < 5:
            first_tets.append(rec)
        if cm_288v2 % 288 == 0:
            v2 = cm_288v2 // 288
            rt = math.isqrt(v2)
            if rt * rt == v2:
                tet_integer_vol += 1
                if len(integer_vol_tets) < 10:
                    integer_vol_tets.append({**rec, "volume_int": rt})

    return {
        "limit": limit,
        "triad_max_chain": {
            "length": max_triad_len,
            "p0": op[max_triad_i] if max_triad_len else None,
            "gaps": tuple(gaps[max_triad_i : max_triad_i + max_triad_len + 2])
            if max_triad_len
            else (),
        },
        "pythagorean_max_chain": {
            "length": max_pyth_len,
            "p0": op[max_pyth_i] if max_pyth_len else None,
            "gaps": tuple(gaps[max_pyth_i : max_pyth_i + max_pyth_len + 2])
            if max_pyth_len
            else (),
        },
        "quad_total": quad_total,
        "quad_closed": quad_closed,
        "quad_brahmagupta_int": quad_brahmagupta_int,
        "quad_equable": quad_equable,
        "tet_total": tet_total,
        "tet_valid": tet_valid,
        "tet_integer_vol": tet_integer_vol,
        "first_tets": first_tets,
        "integer_vol_tets": integer_vol_tets,
    }
