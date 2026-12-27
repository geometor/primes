"""Modular multiplication cardioids, primitive roots, and primorial wheels.

Covers **Catalog P.19** (Modular Multiplication Cardioids & Primitive-Root Webs,
``k -> m * k mod N`` on ``S^1``) and **Catalog P.20** (Concentric Primorial Wheel
Sieves ``P_k# = 2, 6, 30, 210, 2310, ...`` converging to Mertens's third theorem).
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, Any

import sympy as sp

if TYPE_CHECKING:
    from geometor.model import Model

EULER_GAMMA: float = 0.5772156649015329

__all__ = [
    "EULER_GAMMA",
    "build_primorial_wheel_model",
    "is_primitive_root",
    "modular_multiplication_chords",
    "multiplicative_order",
    "primitive_roots",
    "primorial",
    "primorial_wheel_spokes",
]


def primorial(k: int) -> int:
    """Return the exact primorial ``P_k# = p_1 * p_2 * ... * p_k``.

    Args:
        k: Number of smallest primes to multiply (``k >= 1``).

    Returns:
        Exact integer product of the first ``k`` prime numbers.
    """
    if k < 1:
        raise ValueError("k must be >= 1")
    prod = 1
    for i in range(1, k + 1):
        prod *= int(sp.prime(i))
    return prod


def primorial_wheel_spokes(k: int) -> dict[str, Any]:
    """Return spoke survival statistics for the ``k``-th primorial wheel ``P_k#``.

    For modulus ``M = P_k#``, exactly ``phi(M) = prod_{i=1}^k (p_i - 1)`` spokes
    satisfy ``gcd(r, M) = 1`` and can carry primes ``> p_k``. By Mertens's third
    theorem (1874), the survival ratio decays as ``e^{-gamma} / ln(p_k)``.

    Args:
        k: Primorial index (``k >= 1``).

    Returns:
        Dict with ``k``, ``p_k``, ``modulus``, ``coprime_spokes``, ``composite_spokes``,
        ``totient``, ``survival_ratio``, and ``mertens_estimate``.
    """
    if k < 1:
        raise ValueError("k must be >= 1")
    pk = int(sp.prime(k))
    mod = primorial(k)
    tot = int(sp.totient(mod))
    if mod <= 2310:
        coprime = [r for r in range(mod) if math.gcd(r, mod) == 1]
        composite = [r for r in range(mod) if math.gcd(r, mod) != 1]
    else:
        coprime = []
        composite = []
    return {
        "k": k,
        "p_k": pk,
        "modulus": mod,
        "coprime_spokes": coprime,
        "composite_spokes": composite,
        "totient": tot,
        "survival_ratio": float(tot) / mod,
        "mertens_estimate": math.exp(-EULER_GAMMA) / math.log(pk),
    }


def modular_multiplication_chords(n: int, multiplier: float) -> list[tuple[int, float]]:
    """Return chord endpoint pairs ``(k, (multiplier * k) mod n)`` on ``S^1``.

    When ``n`` is prime and ``multiplier`` is an integer ``m`` not divisible by ``n``,
    the mapping is a bijection tracing a crisp ``(m - 1)``-cusp caustic envelope
    (cardioid for ``m = 2``, nephroid for ``m = 3``).

    Args:
        n: Number of evenly spaced vertices on the unit circle (``n >= 2``).
        multiplier: Real or integer multiplier ``m``.

    Returns:
        List of ``n`` pairs ``(k, target)``.
    """
    if n < 2:
        raise ValueError("n must be >= 2")
    return [(k, (multiplier * k) % n) for k in range(n)]


def multiplicative_order(a: int, n: int) -> int:
    """Return the smallest positive integer ``d`` with ``a^d == 1 (mod n)``.

    Args:
        a: Integer base coprime to ``n``.
        n: Modulus (``n >= 2``).

    Returns:
        Exact multiplicative order ``d >= 1``.
    """
    if n < 2:
        raise ValueError("n must be >= 2")
    a_mod = a % n
    if math.gcd(a_mod, n) != 1:
        raise ValueError(f"{a} is not coprime to {n}")
    return int(sp.n_order(a_mod, n))


def is_primitive_root(g: int, p: int) -> bool:
    """Test whether ``g`` is a primitive root modulo prime ``p``.

    Args:
        g: Candidate integer generator.
        p: Prime modulus (``p >= 2``).

    Returns:
        ``True`` if ``g`` generates the full multiplicative group ``(Z/pZ)*``.
    """
    if p < 2 or not bool(sp.isprime(p)):
        return False
    g_mod = g % p
    if g_mod == 0:
        return False
    return multiplicative_order(g_mod, p) == p - 1


def primitive_roots(p: int) -> list[int]:
    """Return all primitive roots in ``1..p-1`` modulo prime ``p``.

    Args:
        p: Prime modulus (``p >= 2``).

    Returns:
        Sorted list of all ``phi(p - 1)`` primitive roots modulo ``p``.
    """
    if p < 2 or not bool(sp.isprime(p)):
        raise ValueError("p must be a prime >= 2")
    if p == 2:
        return [1]
    return [g for g in range(1, p) if is_primitive_root(g, p)]


def build_primorial_wheel_model(k: int = 2) -> Model:
    """Build an exact zero-float symbolic primorial wheel for ``P_2# = 6``.

    Places the origin and all 6 regular-hexagon vertices in ``Q(sqrt(3))`` with
    coprime spokes ``1, 5`` (``6k ± 1`` prime rails) highlighted as ``prime`` and
    composite spokes ``0, 2, 3, 4`` marked as guides. Contains zero floats.

    Args:
        k: Primorial index (currently supports exact ``k = 2``, modulus ``6``).

    Returns:
        Exact symbolic ``geometor.model.Model`` containing zero floats.
    """
    if k != 2:
        raise ValueError("Exact symbolic wheel model currently supports k = 2 (P_2# = 6)")
    from geometor.model import Model

    model = Model(name="primorial_wheel_6", auto_intersect=False)
    origin = model.given_point(sp.Integer(0), sp.Integer(0), ID="O")
    verts: list[Any] = []
    for m in range(6):
        ang = sp.Rational(2 * m, 6) * sp.pi
        vx = sp.simplify(sp.cos(ang))
        vy = sp.simplify(sp.sin(ang))
        cop = math.gcd(m, 6) == 1
        if cop:
            pt = model.set_point(vx, vy, ID=f"r_{m}", classes=["prime"])
            model.set_segment(origin, pt, ID=f"spoke_{m}", classes=["prime"])
        else:
            pt = model.set_point(vx, vy, ID=f"r_{m}", guide=True, classes=["composite"])
            model.set_segment(origin, pt, ID=f"spoke_{m}", classes=["composite"])
        verts.append(pt)

    for m in range(6):
        model.set_segment(verts[m], verts[(m + 1) % 6], ID=f"rim_{m}", classes=["given"])
    return model
