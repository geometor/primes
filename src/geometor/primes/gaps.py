"""Exact symbolic & computational checks for square-root prime gap conjectures.

Covers **Andrica's conjecture** (1986), **Legendre's conjecture** (1798/1808),
**Oppermann's conjecture** (1882), and **Firoozbakht's conjecture** (1982).
"""

from __future__ import annotations

import math

import sympy as sp

__all__ = [
    "andrica_diff_exact",
    "andrica_gap_bound",
    "verify_andrica",
    "verify_firoozbakht",
    "verify_legendre",
    "verify_oppermann",
]


def andrica_diff_exact(n: int) -> sp.Expr:
    """Return exact symbolic Andrica difference ``sqrt(p_{n+1}) - sqrt(p_n)``.

    Args:
        n: 1-based prime index (``n >= 1``, where ``p_1 = 2``).

    Returns:
        Exact SymPy expression ``sqrt(p_{n+1}) - sqrt(p_n)``.
    """
    if n < 1:
        raise ValueError("n must be >= 1")
    p_n = sp.Integer(sp.prime(n))
    p_next = sp.Integer(sp.prime(n + 1))
    return sp.sqrt(p_next) - sp.sqrt(p_n)


def andrica_gap_bound(p: int) -> sp.Expr:
    """Return exact symbolic Andrica upper bound ``2 * sqrt(p) + 1`` on the next gap.

    Args:
        p: Positive integer prime (or lower bound).

    Returns:
        Exact SymPy expression ``2 * sqrt(p) + 1``.
    """
    if p < 1:
        raise ValueError("p must be >= 1")
    return 2 * sp.sqrt(sp.Integer(p)) + 1


def verify_andrica(n_max: int) -> tuple[bool, int, float]:
    """Verify Andrica's conjecture ``sqrt(p_{n+1}) - sqrt(p_n) < 1`` for ``1 <= n <= n_max``.

    Args:
        n_max: Maximum 1-based prime index to check (``n_max >= 1``).

    Returns:
        Tuple ``(all_hold, argmax_n, max_diff)``.
    """
    if n_max < 1:
        raise ValueError("n_max must be >= 1")
    all_hold = True
    argmax_n = 1
    max_diff = -1.0
    p_prev = int(sp.prime(1))
    for n in range(1, n_max + 1):
        p_curr = int(sp.prime(n + 1))
        diff = math.sqrt(p_curr) - math.sqrt(p_prev)
        if diff > max_diff:
            max_diff = diff
            argmax_n = n
        if diff >= 1.0:
            all_hold = False
        p_prev = p_curr
    return (all_hold, argmax_n, max_diff)


def verify_legendre(n_max: int) -> bool:
    """Verify Legendre's conjecture (at least one prime in ``(n^2, (n+1)^2)``) for ``1..n_max``.

    Args:
        n_max: Maximum integer ``n`` to test (``n_max >= 1``).

    Returns:
        ``True`` if every interval contains at least one prime.
    """
    if n_max < 1:
        raise ValueError("n_max must be >= 1")
    for n in range(1, n_max + 1):
        lo = n * n
        hi = (n + 1) * (n + 1)
        if int(sp.nextprime(lo)) >= hi:
            return False
    return True


def verify_oppermann(n_max: int) -> bool:
    """Verify Oppermann's conjecture for ``2 <= n <= n_max``.

    Checks for at least one prime in ``(n^2, n(n+1))`` and in ``(n(n+1), (n+1)^2)``.

    Args:
        n_max: Maximum integer ``n`` to test (``n_max >= 2``).

    Returns:
        ``True`` if every half-interval contains at least one prime.
    """
    if n_max < 2:
        raise ValueError("n_max must be >= 2")
    for n in range(2, n_max + 1):
        lo = n * n
        mid = n * (n + 1)
        hi = (n + 1) * (n + 1)
        if int(sp.nextprime(lo)) >= mid:
            return False
        if int(sp.nextprime(mid)) >= hi:
            return False
    return True


def verify_firoozbakht(n_max: int) -> bool:
    """Verify Firoozbakht's conjecture ``p_{n+1}^(1/(n+1)) < p_n^(1/n)`` for ``1..n_max``.

    Evaluates strictly in log space ``ln(p_{n+1}) / (n+1) < ln(p_n) / n``.

    Args:
        n_max: Maximum 1-based prime index to check (``n_max >= 1``).

    Returns:
        ``True`` if the root sequence strictly decreases through ``n_max``.
    """
    if n_max < 1:
        raise ValueError("n_max must be >= 1")
    prev_val = math.log(int(sp.prime(1))) / 1.0
    for n in range(1, n_max + 1):
        p_next = int(sp.prime(n + 1))
        curr_val = math.log(p_next) / (n + 1)
        if not (curr_val < prev_val):
            return False
        prev_val = curr_val
    return True
