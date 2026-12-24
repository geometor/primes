"""Pure-Python exact geometry generators for the Prime Observatory Blender stage.

Uses only Python's standard library (``math`` and ``fractions``) so every
calculation runs identically inside Blender's embedded Python runtime and inside
``geometor/.venv`` without requiring external packages.
"""

# ruff: noqa: ANN401
from __future__ import annotations

import math
from fractions import Fraction
from typing import Any

__all__ = [
    "RIEMANN_ZEROS_30",
    "atg_stone_vertices",
    "ford_spheres_data",
    "gaussian_lattice_points",
    "is_prime",
    "jagged_profile_odd",
    "one_ring_ripples",
    "parabola_chords_data",
    "riemann_spectral_curve",
    "sacks_spiral_points",
]

#: First 30 imaginary parts ``gamma_k`` of nontrivial Riemann zeta zeros.
RIEMANN_ZEROS_30: tuple[float, ...] = (
    14.134725141734693,
    21.022039638771555,
    25.010857580145689,
    30.424876125859513,
    32.935061587739190,
    37.586178158825671,
    40.918719012147495,
    43.327073280914999,
    48.005150881167160,
    49.773832477672302,
    52.970321477714461,
    56.446247697063395,
    59.347044002602353,
    60.831778524609810,
    65.112544048081607,
    67.079810529494174,
    69.546401711173980,
    72.067157674481908,
    75.704690699083933,
    77.144840068874805,
    79.337375020249368,
    82.910380854086030,
    84.735492980517050,
    87.425274613125229,
    88.809111207634465,
    92.491899270558484,
    94.651344040519887,
    95.870634228245309,
    98.831194218193692,
    101.317851005731391,
)


def is_prime(n: int) -> bool:
    """Return ``True`` iff integer ``n`` is prime."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limit = math.isqrt(n)
    for d in range(3, limit + 1, 2):
        if n % d == 0:
            return False
    return True


def atg_stone_vertices(
    n: int = 113,
    *,
    height: float = 1.35,
    xy_span: float = 1.75,
) -> list[tuple[float, float, float]]:
    """Return normalized 3D vertices of Mac Baconai's ATG solid ``K_n``.

    Each raw vertex satisfies ``(k, m, k * m)`` with ``2 <= k <= m`` and
    ``k * m <= n``. The returned coordinates place the apex ``(2, 2, 4)`` at
    ``z = 0.0``, the waterline level ``z = n`` at ``z = height``, and center the
    ``(x, y)`` footprint around ``(0, 0)`` within ``xy_span``.
    """
    if n < 9:
        raise ValueError("n must be >= 9")
    raw: list[tuple[float, float, float]] = []
    h_max = math.isqrt(n)
    for k in range(2, h_max + 1):
        m_max = n // k
        raw.append((float(k), float(k), float(k * k)))
        if m_max > k:
            raw.append((float(k), float(m_max), float(k * m_max)))

    xs = [p[0] for p in raw]
    ys = [p[1] for p in raw]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    span_x = max(1.0, max_x - min_x)
    span_y = max(1.0, max_y - min_y)
    half = 0.5 * xy_span

    # Map each vertex inside an upright inverted wedge whose apex sits directly
    # below the waterline centroid (matching Mac Baconai's 3-surfaced river stone).
    raw_norm: list[tuple[float, float, float]] = []
    for rx, ry, rz in raw:
        t_z = (rz - 4.0) / float(n - 4)
        nx = ((rx - min_x) / span_x - 0.36) * (xy_span * 0.78) * (0.28 + 0.72 * t_z)
        ny = ((ry - min_y) / span_y - 0.36) * (2.0 * half * 0.88) * (0.28 + 0.72 * t_z)
        nz = t_z * height
        raw_norm.append((nx, ny, nz))

    # Keep the apex pinned at (0, 0, 0) and top waterline flat at z = height.
    ax, ay, _ = raw_norm[0]
    return [(x - ax, y - ay, z) for x, y, z in raw_norm]


def one_ring_ripples(beat: int = 13) -> list[dict[str, Any]]:
    """Return exact rational One Ring wave radii, phases, and quadrances at ``beat``."""
    if beat < 2:
        raise ValueError("beat must be >= 2")
    ripples: list[dict[str, Any]] = []
    for k in range(2, beat):
        rem = beat % k
        frac = Fraction(rem, k)
        if rem == 0:
            radius = Fraction(0, 1)
            direction = "return"
        elif frac == Fraction(1, 2):
            radius = Fraction(1, 2)
            direction = "rim"
        elif frac < Fraction(1, 2):
            radius = frac
            direction = "outward"
        else:
            radius = Fraction(1, 1) - frac
            direction = "inward"

        angle = 2.0 * math.pi * ((beat - k) % k) / float(k)
        quadrance = 4.0 * math.sin(math.pi * beat / float(k)) ** 2
        ripples.append(
            {
                "k": k,
                "radius": float(radius),
                "radius_exact": str(radius),
                "direction": direction,
                "phase_rad": angle,
                "cos_phase": math.cos(angle),
                "sin_phase": math.sin(angle),
                "quadrance": quadrance,
            }
        )
    return ripples


def ford_spheres_data(max_q: int = 8, comb_n: int = 13) -> dict[str, Any]:
    """Return exact Farey fractions, Ford circles, tangencies, and Prime Comb slots."""
    if max_q < 2:
        raise ValueError("max_q must be >= 2")
    if comb_n < 2:
        raise ValueError("comb_n must be >= 2")

    farey: list[Fraction] = []
    for q in range(1, max_q + 1):
        for p in range(0, q + 1):
            if math.gcd(p, q) == 1:
                farey.append(Fraction(p, q))
    farey.sort()

    circles: list[dict[str, Any]] = []
    for f in farey:
        r = 1.0 / (2.0 * f.denominator * f.denominator)
        circles.append(
            {
                "p": f.numerator,
                "q": f.denominator,
                "x": float(f),
                "y": r,
                "r": r,
                "is_boundary": f in (Fraction(0, 1), Fraction(1, 1)),
            }
        )

    tangencies: list[dict[str, Any]] = []
    for i, f1 in enumerate(farey):
        r1 = 1.0 / (2.0 * f1.denominator * f1.denominator)
        x1, y1 = float(f1), r1
        for f2 in farey[i + 1 :]:
            if abs(f1.numerator * f2.denominator - f2.numerator * f1.denominator) == 1:
                r2 = 1.0 / (2.0 * f2.denominator * f2.denominator)
                x2, y2 = float(f2), r2
                tx = (x1 * r2 + x2 * r1) / (r1 + r2)
                ty = (y1 * r2 + y2 * r1) / (r1 + r2)
                tangencies.append(
                    {
                        "f1": (f1.numerator, f1.denominator),
                        "f2": (f2.numerator, f2.denominator),
                        "x": tx,
                        "y": ty,
                    }
                )

    comb: list[dict[str, Any]] = []
    for k in range(1, comb_n):
        frac = Fraction(k, comb_n)
        comb.append(
            {
                "k": k,
                "x": k / float(comb_n),
                "reduced_q": frac.denominator,
                "is_fresh": frac.denominator == comb_n,
                "ancestor_r": 1.0 / (2.0 * frac.denominator * frac.denominator),
            }
        )

    return {"circles": circles, "tangencies": tangencies, "comb": comb, "comb_n": comb_n}


def parabola_chords_data(max_n: int = 16) -> dict[str, Any]:
    """Return Matiyasevich-Stechkin parabola curve, composite chords, and axis pins."""
    if max_n < 4:
        raise ValueError("max_n must be >= 4")
    max_y = math.sqrt(max_n) + 0.3
    steps = 80
    curve = []
    for i in range(steps + 1):
        y = -max_y + (2.0 * max_y * i) / steps
        curve.append((y * y, y))

    chords: list[tuple[tuple[float, float], tuple[float, float], int]] = []
    lim = math.isqrt(max_n)
    for k in range(2, lim + 1):
        for m in range(k, max_n // k + 1):
            chords.append(((float(k * k), float(-k)), (float(m * m), float(m)), k * m))

    pins = [{"n": val, "is_prime": is_prime(val)} for val in range(2, max_n + 1)]
    return {"curve": curve, "chords": chords, "pins": pins, "max_n": max_n}


def sacks_spiral_points(max_n: int = 144) -> list[dict[str, Any]]:
    """Return Sacks spiral polar coordinates for integers ``1 .. max_n``."""
    pts: list[dict[str, Any]] = []
    for n in range(1, max_n + 1):
        r = math.sqrt(n)
        th = 2.0 * math.pi * r
        s = math.isqrt(n)
        pts.append(
            {
                "n": n,
                "x": r * math.cos(th),
                "y": r * math.sin(th),
                "is_prime": is_prime(n),
                "is_square": (s * s == n),
            }
        )
    return pts


def gaussian_lattice_points(radius: int = 5) -> list[dict[str, Any]]:
    """Return Gaussian integer lattice points ``a + bi`` flagged for primality."""
    pts: list[dict[str, Any]] = []
    for a in range(-radius, radius + 1):
        for b in range(-radius, radius + 1):
            if a == 0 and b == 0:
                continue
            if a == 0:
                gp = is_prime(abs(b)) and (abs(b) % 4 == 3)
            elif b == 0:
                gp = is_prime(abs(a)) and (abs(a) % 4 == 3)
            else:
                gp = is_prime(a * a + b * b)
            pts.append({"a": a, "b": b, "is_prime": gp})
    return pts


def jagged_profile_odd(t: int = 113) -> list[dict[str, Any]]:
    """Return the exact odd jagged-surface profile matching ``geometor.primes``."""
    if t < 13 or t % 2 == 0:
        raise ValueError("t must be an odd integer >= 13")
    h = math.isqrt(t)
    rows: list[dict[str, Any]] = []
    for k in range(3, h + 2, 2):
        q_val = t // k
        z_k = k * (2 * ((q_val - 1) // 2) + 1)
        u_k = z_k + 2 * k
        rows.append(
            {
                "k": k,
                "z_k": z_k,
                "u_k": u_k,
                "is_shadow": k > h,
            }
        )
    return rows


def riemann_spectral_curve(
    x_min: float = 2.0,
    x_max: float = 40.0,
    steps: int = 240,
) -> tuple[list[tuple[float, float]], list[int]]:
    """Return normalized 30-zero spectral wave samples and primes in ``[x_min, x_max]``."""
    raw: list[tuple[float, float]] = []
    max_abs = 1e-9
    for i in range(steps + 1):
        x = x_min + (x_max - x_min) * (i / float(steps))
        ln_x = math.log(x)
        val = sum(-math.cos(g * ln_x) for g in RIEMANN_ZEROS_30)
        max_abs = max(max_abs, abs(val))
        raw.append((x, val))
    curve = [(x, v / max_abs) for x, v in raw]
    primes = [p for p in range(max(2, int(math.ceil(x_min))), int(x_max) + 1) if is_prime(p)]
    return curve, primes
