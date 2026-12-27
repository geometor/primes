"""Apollonian strip gaskets, Descartes' Circle Theorem, and 3D Gaussian Ford spheres.

Extends Lester R. Ford Sr.'s rational circle packing (**P.3**) in two exact
symbolic directions (**P.21**):

1. **Apollonian Ford Strip Gasket**: Starting from the four mutually tangent
   generalized circles bounding the unit Ford strip — the floor ``y = 0``,
   ceiling ``y = 1``, and Ford circles ``C(0/1)`` and ``C(1/1)`` — exact
   integer Descartes reflections ``(b', wx', wy') = 2*(b1+b2+b3) - b4`` generate
   every Ford circle ``C(p/q)`` (``b = 2*q^2, wy = 1``) alongside the infinitely
   nested interior Apollonian circles filling the upper gaps.
2. **3D Gaussian Ford Spheres**: Over the Gaussian integers ``Z[i]``, each
   coprime fraction ``alpha / beta`` spawns a sphere centered at
   ``(Re(alpha/beta), Im(alpha/beta), 1/(2*|beta|^2))`` tangent to the complex
   plane ``z = 0``.
"""

from __future__ import annotations

import math
from collections import deque
from typing import TYPE_CHECKING, Any

import sympy as sp

if TYPE_CHECKING:
    from geometor.model import Model

__all__ = [
    "apollonian_gasket_strip",
    "are_ford_spheres_tangent",
    "build_apollonian_ford_model",
    "descartes_fourth_bend",
    "gaussian_ford_spheres",
]


def descartes_fourth_bend(b1: int, b2: int, b3: int) -> tuple[int, int]:
    """Return the two exact integer bends ``b4`` solving Descartes' Circle Theorem.

    Solves ``(b1 + b2 + b3 + b4)^2 = 2*(b1^2 + b2^2 + b3^2 + b4^2)`` as
    ``b4 = b1 + b2 + b3 ± 2*sqrt(b1*b2 + b2*b3 + b3*b1)``.
    """
    disc = b1 * b2 + b2 * b3 + b3 * b1
    if disc < 0:
        raise ValueError(f"Negative Descartes discriminant {disc} for ({b1}, {b2}, {b3})")
    root = math.isqrt(disc)
    if root * root != disc:
        raise ValueError(f"Non-square Descartes discriminant {disc} for ({b1}, {b2}, {b3})")
    s = b1 + b2 + b3
    return s - 2 * root, s + 2 * root


def _is_ford_circle(b: int, wy: int) -> bool:
    """Return ``True`` if ``(b, wx, wy)`` represents a Ford circle ``C(p/q)``."""
    if wy != 1 or b <= 0 or b % 2 != 0:
        return False
    half = b // 2
    q = math.isqrt(half)
    return q * q == half


def _circle_record(b: int, wx: int, wy: int, depth: int) -> dict[str, Any]:
    """Convert exact integer Descartes coordinates ``(b, wx, wy)`` to a dict."""
    cx = sp.Rational(wx, b)
    cy = sp.Rational(wy, b)
    radius = sp.Rational(1, b)
    return {
        "bend": b,
        "wx": wx,
        "wy": wy,
        "cx": cx,
        "cy": cy,
        "radius": radius,
        "is_ford": _is_ford_circle(b, wy),
        "depth": depth,
    }


def apollonian_gasket_strip(
    max_depth: int = 5,
    max_bend: int = 120,
) -> list[dict[str, Any]]:
    """Generate exact integer Apollonian and Ford circles inside ``[0, 1] × [0, 1]``.

    Uses complex Descartes reflections ``c' = 2*(c1 + c2 + c3) - c4`` starting
    from the mutually tangent quadruple ``{floor y=0, ceiling y=1, C(0/1), C(1/1)}``:

    - Floor ``y = 0``: ``(b=0, wx=0, wy=-1)``
    - Ceiling ``y = 1``: ``(b=0, wx=0, wy=+1)``
    - ``C(0/1)``: ``(b=2, wx=0, wy=+1)``
    - ``C(1/1)``: ``(b=2, wx=2, wy=+1)``
    """
    if max_depth < 0:
        raise ValueError("max_depth must be >= 0")
    if max_bend < 2:
        raise ValueError("max_bend must be >= 2")

    # (b, wx, wy) tuples; wy for lines encodes unit normal (0, ±1)
    floor = (0, 0, -1)
    ceiling = (0, 0, 1)
    c01 = (2, 0, 1)
    c11 = (2, 2, 1)

    seen_circles: dict[tuple[int, int, int], int] = {c01: 0, c11: 0}
    seen_quads: set[tuple[tuple[int, int, int], ...]] = {
        tuple(sorted((floor, ceiling, c01, c11)))
    }
    queue: deque[tuple[tuple[tuple[int, int, int], ...], int]] = deque(
        [((floor, ceiling, c01, c11), 0)]
    )

    while queue:
        quad, depth = queue.popleft()
        if depth >= max_depth:
            continue
        for i in range(4):
            others = [quad[j] for j in range(4) if j != i]
            old = quad[i]
            nb = 2 * (others[0][0] + others[1][0] + others[2][0]) - old[0]
            nwx = 2 * (others[0][1] + others[1][1] + others[2][1]) - old[1]
            nwy = 2 * (others[0][2] + others[1][2] + others[2][2]) - old[2]
            if nb <= 0 or nb > max_bend:
                continue
            # Keep circles tangent/inside the unit horizontal strip [0, 1] x (0, 1)
            if nwx < 0 or nwx > nb or nwy <= 0 or nwy >= nb:
                continue
            cand = (nb, nwx, nwy)
            if cand in seen_circles:
                continue
            seen_circles[cand] = depth + 1
            new_quad = tuple(sorted((others[0], others[1], others[2], cand)))
            if new_quad not in seen_quads:
                seen_quads.add(new_quad)
                queue.append((new_quad, depth + 1))

    circles = [_circle_record(b, wx, wy, d) for (b, wx, wy), d in seen_circles.items()]
    circles.sort(key=lambda item: (item["bend"], item["cx"], item["cy"]))
    return circles


def _zi_norm(z: tuple[int, int]) -> int:
    """Return the Gaussian norm ``a^2 + b^2`` for ``z = a + b*i``."""
    return z[0] * z[0] + z[1] * z[1]


def _zi_divmod(
    num: tuple[int, int],
    den: tuple[int, int],
) -> tuple[tuple[int, int], tuple[int, int]]:
    """Return Euclidean quotient and remainder in ``Z[i]`` with ``N(rem) < N(den)``."""
    dn = _zi_norm(den)
    # num * conj(den) = (a*c + b*d) + (b*c - a*d)*i
    re_p = num[0] * den[0] + num[1] * den[1]
    im_p = num[1] * den[0] - num[0] * den[1]
    # Nearest integer rounding using exact integer arithmetic
    qr = (2 * re_p + dn) // (2 * dn)
    qi = (2 * im_p + dn) // (2 * dn)
    rr = num[0] - (qr * den[0] - qi * den[1])
    ri = num[1] - (qr * den[1] + qi * den[0])
    return (qr, qi), (rr, ri)


def _zi_is_coprime(alpha: tuple[int, int], beta: tuple[int, int]) -> bool:
    """Return ``True`` if ``gcd(alpha, beta)`` is a unit in ``Z[i]``."""
    a, b = alpha, beta
    while b != (0, 0):
        _, rem = _zi_divmod(a, b)
        a, b = b, rem
    return _zi_norm(a) == 1


def gaussian_ford_spheres(max_norm: int = 9) -> list[dict[str, Any]]:
    """Return exact 3D Gaussian Ford spheres over ``[0, 1] + [0, 1]i`` up to ``max_norm``.

    Each coprime pair ``(alpha, beta)`` in ``Z[i]`` with ``1 <= |beta|^2 <= max_norm``
    yields a sphere centered at ``(Re(alpha/beta), Im(alpha/beta), 1/(2*|beta|^2))``
    with radius ``1/(2*|beta|^2)`` tangent to the complex plane ``z = 0``.
    """
    if max_norm < 1:
        raise ValueError("max_norm must be >= 1")
    lim = math.isqrt(max_norm)
    seen: dict[tuple[sp.Rational, sp.Rational, sp.Rational], dict[str, Any]] = {}

    for br in range(-lim, lim + 1):
        for bi in range(-lim, lim + 1):
            norm = br * br + bi * bi
            if norm < 1 or norm > max_norm:
                continue
            beta = (br, bi)
            # Re(alpha/beta) = (ar*br + ai*bi)/norm in [0, 1]
            # Im(alpha/beta) = (ai*br - ar*bi)/norm in [0, 1]
            # Bounding box for alpha = (x + iy) * beta with x, y in [0, 1]
            xs = [0, br, -bi, br - bi]
            ys = [0, bi, br, bi + br]
            for ar in range(min(xs), max(xs) + 1):
                for ai in range(min(ys), max(ys) + 1):
                    re_num = ar * br + ai * bi
                    im_num = ai * br - ar * bi
                    if re_num < 0 or re_num > norm or im_num < 0 or im_num > norm:
                        continue
                    alpha = (ar, ai)
                    if not _zi_is_coprime(alpha, beta):
                        continue
                    cx = sp.Rational(re_num, norm)
                    cy = sp.Rational(im_num, norm)
                    rad = sp.Rational(1, 2 * norm)
                    key = (cx, cy, rad)
                    if key not in seen:
                        seen[key] = {
                            "cx": cx,
                            "cy": cy,
                            "cz": rad,
                            "radius": rad,
                            "norm": norm,
                            "alpha": alpha,
                            "beta": beta,
                        }

    spheres = list(seen.values())
    spheres.sort(key=lambda s: (s["norm"], s["cx"], s["cy"]))
    return spheres


def are_ford_spheres_tangent(s1: dict[str, Any], s2: dict[str, Any]) -> bool:
    """Return ``True`` if two 3D Ford spheres are externally tangent in exact ``Q^3``."""
    dx = sp.Rational(s1["cx"]) - sp.Rational(s2["cx"])
    dy = sp.Rational(s1["cy"]) - sp.Rational(s2["cy"])
    dz = sp.Rational(s1["cz"]) - sp.Rational(s2["cz"])
    rs = sp.Rational(s1["radius"]) + sp.Rational(s2["radius"])
    return bool(dx * dx + dy * dy + dz * dz == rs * rs)


def build_apollonian_ford_model(max_bend: int = 36) -> Model:
    """Build an exact zero-float ``geometor.model.Model`` of the Apollonian–Ford strip.

    Places the floor ``y = 0``, ceiling ``y = 1``, Ford baseline circles
    (``classes=["ford"]``), and interior Apollonian circles (``classes=["apollonian"]``)
    in exact rational coordinates ``Q^2``.
    """
    from geometor.model import Model

    model = Model(name=f"apollonian_ford_{max_bend}", auto_intersect=False)
    f0 = model.given_point(sp.Integer(0), sp.Integer(0), ID="F0")
    f1 = model.given_point(sp.Integer(1), sp.Integer(0), ID="F1")
    t0 = model.given_point(sp.Integer(0), sp.Integer(1), ID="T0")
    t1 = model.given_point(sp.Integer(1), sp.Integer(1), ID="T1")
    model.set_segment(f0, f1, ID="floor", classes=["given"])
    model.set_segment(t0, t1, ID="ceiling", classes=["given"])

    circles = apollonian_gasket_strip(max_depth=5, max_bend=max_bend)
    for idx, c in enumerate(circles):
        cx = sp.Rational(c["cx"])
        cy = sp.Rational(c["cy"])
        r = sp.Rational(c["radius"])
        ctr = model.set_point(cx, cy, ID=f"C_{idx}", guide=True)
        rim = model.set_point(cx, cy + r, ID=f"R_{idx}", guide=True)
        cls = "ford" if c["is_ford"] else "apollonian"
        model.construct_circle(
            ctr,
            rim,
            ID=f"K_{idx}_b{c['bend']}",
            classes=[cls],
            intersect=False,
        )

    return model
