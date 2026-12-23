"""Exact symbolic geometry and diagnostics for Mac Baconai's *ATG Andrica / The jagged surface*.

Models the 3D convex hull ``K_n = conv{(k, m, km) : 2 <= k <= m, km <= n}``, its
continuous ceiling completion ``T_h(x)``, diameter volume budget ``B(n)``, integer
ruler ``H = floor(p / floor(sqrt(p)))``, and odd-time jagged profile ``z_k(t)``,
depth ``D(t)``, tilted ruler ``T(t)``, and non-accumulating roughness ``R(t)``.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING

import sympy as sp

if TYPE_CHECKING:
    from geometor.model import Model

__all__ = [
    "atg_birth",
    "atg_completed_volume_exact",
    "atg_diameter_budget",
    "atg_integer_ruler",
    "atg_last_return",
    "build_atg_kz_model",
    "jagged_depth",
    "jagged_profile",
    "jagged_roughness",
    "odd_return_count",
    "tilted_ruler_next",
]


def _completed_volume_constants(h: int) -> tuple[sp.Rational, sp.Rational]:
    """Return exact ``(alpha, C)`` for frozen columns ``3 <= k <= h``."""
    if h < 3:
        raise ValueError("h must be >= 3")
    alpha = sp.Rational(0)
    for k in range(3, h):
        alpha += sp.Rational(2 * (k - 2), k)
    alpha += sp.Rational(h - 2, h)
    c_val = sp.Rational(2 * h**3 - 6 * h**2 + h + 6, 3)
    return alpha, c_val


def atg_birth(k: int) -> tuple[sp.Integer, sp.Integer, sp.Integer]:
    """Return the exact parabolic birth vertex ``P_k = (k, k, k^2)``."""
    if k < 2:
        raise ValueError("k must be >= 2")
    ik = sp.Integer(k)
    return (ik, ik, ik * ik)


def atg_last_return(k: int, n: int) -> tuple[sp.Integer, sp.Integer, sp.Integer]:
    """Return the exact last-return vertex ``Q_k(n) = (k, floor(n/k), k*floor(n/k))``."""
    if k < 2:
        raise ValueError("k must be >= 2")
    if n < k * k:
        raise ValueError("n must be >= k^2")
    m = n // k
    return (sp.Integer(k), sp.Integer(m), sp.Integer(k * m))


def atg_completed_volume_exact(n: int, h: int | None = None) -> sp.Rational:
    """Return the exact completed hull volume ``T_h(n) = (n - 4)*(n*alpha - C) / 12``.

    Args:
        n: Target integer height (``n >= h^2``).
        h: Optional frozen maximum column index (defaults to ``floor(sqrt(n))``).

    Returns:
        Exact :class:`sympy.Rational` volume ``T_h(n)``.
    """
    h_val = math.isqrt(n) if h is None else h
    if h_val < 3:
        raise ValueError("h must be >= 3")
    if n < h_val * h_val:
        raise ValueError("n must be >= h^2")
    alpha, c_val = _completed_volume_constants(h_val)
    return sp.Rational(n - 4, 12) * (n * alpha - c_val)


def atg_diameter_budget(n: int) -> float:
    """Return the one-unit root-diameter volume budget ``B(n) = T_h(n + s) - T_h(n)``.

    Uses ``s = 2*sqrt(n) + 1`` with frozen columns ``3 <= k <= floor(sqrt(n))``.
    """
    h_val = math.isqrt(n)
    if h_val < 3:
        raise ValueError("n must be >= 9")
    alpha, c_val = _completed_volume_constants(h_val)
    s = 2.0 * math.sqrt(n) + 1.0
    alpha_f = float(alpha)
    c_f = float(c_val)
    return s * ((2.0 * n + s - 4.0) * alpha_f - c_f) / 12.0


def atg_integer_ruler(p: int) -> tuple[int, int, tuple[int, int, int]]:
    """Return ``(h, H, (h, H, h*H))`` for ``h = floor(sqrt(p))`` and ``H = floor(p/h)``."""
    if p < 13:
        raise ValueError("p must be >= 13")
    h = math.isqrt(p)
    big_h = p // h
    return (h, big_h, (h, big_h, h * big_h))


def odd_return_count(t: int) -> int:
    """Count distinct odd rectangle factorizations ``3 <= k <= m`` with ``k*m == t``."""
    if t < 9 or t % 2 == 0:
        return 0
    lim = math.isqrt(t)
    return sum(1 for k in range(3, lim + 1, 2) if t % k == 0)


def jagged_profile(t: int) -> list[tuple[int, int, int, bool]]:
    """Return the odd jagged-surface profile ``[(k, z_k, u_k, is_shadow), ...]`` at odd ``t``.

    Each entry covers odd ``k = 3, 5, ..., <= floor(sqrt(t)) + 1``:
    ``z_k = k * (2 * floor((floor(t/k) - 1) / 2) + 1)``, ``u_k = z_k + 2*k``,
    and ``is_shadow`` marks folded columns with ``k > floor(sqrt(t))``.
    """
    if t < 13 or t % 2 == 0:
        raise ValueError("t must be an odd integer >= 13")
    h = math.isqrt(t)
    profile: list[tuple[int, int, int, bool]] = []
    for k in range(3, h + 2, 2):
        q_val = t // k
        z_k = k * (2 * ((q_val - 1) // 2) + 1)
        u_k = z_k + 2 * k
        profile.append((k, z_k, u_k, k > h))
    return profile


def jagged_depth(t: int) -> int:
    """Return the maximum negative gap depth ``D(t) = max_k (t - z_k(t))`` at odd ``t``."""
    return max(t - z_k for _, z_k, _, _ in jagged_profile(t))


def tilted_ruler_next(t: int) -> int:
    """Return the next occupied odd time ``T(t) = min_k (z_k(t) + 2*k)``."""
    return min(u_k for _, _, u_k, _ in jagged_profile(t))


def jagged_roughness(t: int) -> int:
    """Return adjacent-tooth roughness ``R(t) = sum |z_{k+2}(t) - z_k(t)|`` at odd ``t``."""
    zs = [z_k for _, z_k, _, _ in jagged_profile(t)]
    return sum(abs(zs[i + 1] - zs[i]) for i in range(len(zs) - 1))


def build_atg_kz_model(n: int) -> Model:
    """Build an exact symbolic ``k``–``z`` projection of the ATG solid up to height ``n``.

    Plots the parabolic births ``P_k = (k, k^2)``, last returns ``Q_k = (k, k*floor(n/k))``,
    vertical column segments ``col_k``, and horizontal waterline ``z = n``. Contains zero floats.
    """
    if n < 9:
        raise ValueError("n must be >= 9")
    from geometor.model import Model

    h = math.isqrt(n)
    model = Model(name=f"atg_kz_{n}", auto_intersect=False)
    wl_left = model.given_point(sp.Integer(2), sp.Integer(n), ID="W_L")
    wl_right = model.given_point(sp.Integer(h), sp.Integer(n), ID="W_R")
    model.set_segment(wl_left, wl_right, ID="waterline", classes=["given"])

    for k in range(2, h + 1):
        pk_x, _, pk_z = atg_birth(k)
        qk_x, _, qk_z = atg_last_return(k, n)
        p_pt = model.set_point(pk_x, pk_z, ID=f"P_{k}", classes=["birth"])
        if qk_z == pk_z:
            continue
        q_pt = model.set_point(qk_x, qk_z, ID=f"Q_{k}", classes=["return"])
        model.set_segment(p_pt, q_pt, ID=f"col_{k}", classes=["column"])

    return model
