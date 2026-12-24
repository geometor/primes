"""HPIM-ATG-3D Stone & Water conservation and One Ring remainder lock.

Models Mac Baconai's *Heliotic Prime Intersection Matrix (HPIM-ATG-3D):
The geometric residual and the infinitude of primes*, connecting:

- Continuous hyperbolic area ``A(t) = t * ln(t / 4) - t + 4`` (total flow),
- Discrete symmetric lattice count ``L(t)`` (the Stone — floors ``floor(t/k)``),
- Geometric residual ``R(t) = A(t) - L(t)`` (the Water — kept as flow),
- Empty-level volume plateaus ``J(n) = L(n) - L(n - 1) == 0`` iff ``n`` is prime,
- Logarithmic flattening ``(u, v) = (ln k, ln m)`` turning ``k * m = n`` into
  the straight line ``u + v = ln n``, and
- Page 8 exact conservation linking each 3D column shortfall
  ``delta_k(n) = n/k - floor(n/k)`` to the exact One Ring phase ``phi_k(n)``
  and Ford circle ``C(delta_k(n))``.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING

import sympy as sp

if TYPE_CHECKING:
    from geometor.model import Model

__all__ = [
    "build_hpim_stone_water_model",
    "hpim_continuous_area",
    "hpim_divisor_jump",
    "hpim_lattice_count",
    "hpim_log_coords",
    "hpim_page8_residual_identity",
    "hpim_residual",
    "hpim_tip_shortfall_exact",
]


def hpim_continuous_area(t: float) -> float:
    """Return the continuous hyperbolic area ``A(t) = t * ln(t / 4) - t + 4``.

    Args:
        t: Real level ``t >= 4``.

    Returns:
        Continuous area under ``x * y = t`` for ``x, y >= 2``.
    """
    if t < 4.0:
        raise ValueError("t must be >= 4")
    return t * math.log(t / 4.0) - t + 4.0


def hpim_lattice_count(t: int) -> int:
    """Return the symmetric Dirichlet divisor-lattice count ``L(t)`` (the Stone).

    Counts ordered integer pairs ``(k, m)`` with ``k >= 2``, ``m >= 2``, and
    ``k * m <= t`` via Dirichlet's hyperbola identity:
    ``L(t) = 2 * sum_{k=2}^{h} (floor(t / k) - 1) - (h - 1)^2``,
    where ``h = floor(sqrt(t))``.

    Args:
        t: Integer level ``t >= 1``.

    Returns:
        Exact integer count ``L(t)`` (zero for ``t < 4``).
    """
    if t < 1:
        raise ValueError("t must be >= 1")
    if t < 4:
        return 0
    h = math.isqrt(t)
    return 2 * sum((t // k) - 1 for k in range(2, h + 1)) - (h - 1) ** 2


def hpim_divisor_jump(n: int) -> int:
    """Return the level-``n`` contact jump ``J(n) = L(n) - L(n - 1)``.

    Equals the number of proper divisors of ``n`` (``2 <= k <= n - 1`` with
    ``k | n``). Consequently ``J(n) == 0`` if and only if ``n`` is prime
    (for ``n >= 2``).
    """
    if n < 2:
        raise ValueError("n must be >= 2")
    return hpim_lattice_count(n) - hpim_lattice_count(n - 1)


def hpim_residual(t: int) -> float:
    """Return the geometric residual ``R(t) = A(t) - L(t)`` (the Water)."""
    if t < 4:
        raise ValueError("t must be >= 4")
    return hpim_continuous_area(float(t)) - float(hpim_lattice_count(t))


def hpim_tip_shortfall_exact(k: int, n: int) -> sp.Rational:
    """Return the exact Page 8 column shortfall ``delta_k(n) = n/k - floor(n/k)``.

    Identical to the One Ring fractional phase ``(n mod k) / k`` and the
    exact rational Ford-circle abscissa ``p / q`` in ``[0, 1)``.
    """
    if k < 2:
        raise ValueError("k must be >= 2")
    if n < 1:
        raise ValueError("n must be >= 1")
    return sp.Rational(n % k, k)


def hpim_page8_residual_identity(n: int) -> dict[str, float]:
    """Verify Page 8's exact decomposition of ``R(n)`` into smooth term and ``delta_k``.

    For ``h = floor(sqrt(n))`` (``n >= 4``), Dirichlet's identity rewrites the
    geometric residual as::

        R(n) = [A(n) - 2 * sum_{k=2}^{h} (n/k - k)] + 2 * sum_{k=2}^{h} delta_k(n) - (h - 1)

    Returns:
        Dictionary with ``A``, ``L``, ``R``, ``smooth_part``, ``delta_sum``,
        ``reconstructed_R``, and ``abs_error``.
    """
    if n < 4:
        raise ValueError("n must be >= 4")
    h = math.isqrt(n)
    a_val = hpim_continuous_area(float(n))
    l_val = float(hpim_lattice_count(n))
    r_val = a_val - l_val

    smooth_sum = sum(n / k - k for k in range(2, h + 1))
    delta_sum = float(sum(hpim_tip_shortfall_exact(k, n) for k in range(2, h + 1)))
    smooth_part = a_val - 2.0 * smooth_sum
    reconstructed = smooth_part + 2.0 * delta_sum - float(h - 1)
    return {
        "A": a_val,
        "L": l_val,
        "R": r_val,
        "smooth_part": smooth_part,
        "delta_sum": delta_sum,
        "reconstructed_R": reconstructed,
        "abs_error": abs(r_val - reconstructed),
    }


def hpim_log_coords(k: int, m: int) -> tuple[float, float, float]:
    """Return HPIM logarithmic flattening coordinates ``(u, v, w) = (ln k, ln m, ln(k*m))``."""
    if k < 2 or m < 2:
        raise ValueError("k and m must be >= 2")
    u = math.log(k)
    v = math.log(m)
    return (u, v, u + v)


def build_hpim_stone_water_model(n: int) -> Model:
    """Build an exact symbolic Stone-and-Water decomposition :class:`geometor.model.Model`.

    For each column ``k in 2..floor(sqrt(n))``, plots the integer Stone ceiling
    ``(k, floor(n/k))``, the continuous Waterline point ``(k, n/k)``, and the
    exact fractional shortfall segment of length ``delta_k(n) = (n mod k) / k``
    connecting Stone to Water. Contains zero ``sp.Float`` values.
    """
    if n < 4:
        raise ValueError("n must be >= 4")
    from geometor.model import Model

    h = math.isqrt(n)
    model = Model(name=f"hpim_stone_water_{n}", auto_intersect=False)
    for k in range(2, h + 1):
        ik = sp.Integer(k)
        stone_y = sp.Integer(n // k)
        water_y = sp.Rational(n, k)
        s_pt = model.set_point(ik, stone_y, ID=f"S_{k}", classes=["stone"])
        if water_y == stone_y:
            continue
        w_pt = model.set_point(ik, water_y, ID=f"W_{k}", classes=["water"])
        model.set_segment(s_pt, w_pt, ID=f"delta_{k}", classes=["shortfall"])
    return model
