"""Spiral integer maps and 2D complex prime lattices.

Covers the **Klauber triangle** (1932), **Ulam square spiral** (1964),
**Sacks Archimedean spiral** (1994), **Gaussian primes** in ``Z[i]`` (Gauss 1832;
Gethner–Wagon–Wick 1998), and **Eisenstein primes** in ``Z[omega]`` (1844).
"""

from __future__ import annotations

import math
from collections import deque

import sympy as sp

__all__ = [
    "gaussian_moat_component",
    "is_eisenstein_prime",
    "is_gaussian_prime",
    "klauber_coords",
    "sacks_polar_exact",
    "ulam_coords",
]


def ulam_coords(n: int) -> tuple[int, int]:
    """Return counterclockwise integer grid coordinates ``(x, y)`` on the Ulam spiral.

    Starts with ``1 -> (0, 0)``, ``2 -> (1, 0)``, ``3 -> (1, 1)``, ``4 -> (0, 1)``,
    ``5 -> (-1, 1)``, ``6 -> (-1, 0)``, ``7 -> (-1, -1)``, ``8 -> (0, -1)``,
    ``9 -> (1, -1)``.

    Args:
        n: Positive integer (``n >= 1``).

    Returns:
        Exact integer lattice pair ``(x, y)``.
    """
    if n < 1:
        raise ValueError("n must be >= 1")
    if n == 1:
        return (0, 0)

    layer = math.ceil((math.sqrt(n) - 1.0) / 2.0)
    side_len = 2 * layer
    max_val = (2 * layer + 1) ** 2
    diff = max_val - n

    if diff < side_len:
        return (layer - diff, -layer)
    diff -= side_len
    if diff < side_len:
        return (-layer, -layer + diff)
    diff -= side_len
    if diff < side_len:
        return (-layer + diff, layer)
    diff -= side_len
    return (layer, layer - diff)


def klauber_coords(n: int) -> tuple[int, int]:
    """Return centered integer coordinates ``(col, row)`` on the Klauber prime triangle.

    Row ``r >= 1`` contains integers from ``(r - 1)^2 + 1`` to ``r^2``, with the
    central column ``col = 0`` aligned on ``r^2 - r + 1`` (Euler's quadratic family).

    Args:
        n: Positive integer (``n >= 1``).

    Returns:
        Tuple ``(col, row)`` with ``row >= 1`` and ``-(row - 1) <= col <= row - 1``.
    """
    if n < 1:
        raise ValueError("n must be >= 1")
    row = math.isqrt(n - 1) + 1
    center = row * row - row + 1
    return (n - center, row)


def sacks_polar_exact(n: int) -> tuple[sp.Expr, sp.Expr]:
    """Return exact polar coordinates ``(r, theta)`` on the Sacks number spiral.

    Perfect squares ``k^2`` land along the positive real ray ``theta = 2*pi*k``,
    so every full revolution increases ``sqrt(n)`` by exactly ``1`` — directly linking
    the Sacks spiral to Andrica's conjecture ``sqrt(p_{n+1}) - sqrt(p_n) < 1``.

    Args:
        n: Non-negative integer (``n >= 0``).

    Returns:
        Exact SymPy pair ``(sqrt(n), 2 * pi * sqrt(n))``.
    """
    if n < 0:
        raise ValueError("n must be >= 0")
    root = sp.sqrt(sp.Integer(n))
    return (root, 2 * sp.pi * root)


def is_gaussian_prime(a: int, b: int) -> bool:
    """Test whether ``a + b*i`` is a prime element in the Gaussian integers ``Z[i]``.

    Args:
        a: Real integer coordinate.
        b: Imaginary integer coordinate.

    Returns:
        ``True`` if ``a + b*i`` is a Gaussian prime, ``False`` otherwise.
    """
    if a == 0 and b == 0:
        return False
    if a == 0:
        ab = abs(b)
        return bool(sp.isprime(ab)) and ab % 4 == 3
    if b == 0:
        aa = abs(a)
        return bool(sp.isprime(aa)) and aa % 4 == 3
    norm = a * a + b * b
    return bool(sp.isprime(norm))


def is_eisenstein_prime(a: int, b: int) -> bool:
    """Test whether ``a + b*omega`` is prime in the Eisenstein integers ``Z[omega]``.

    Uses basis ``omega = (-1 + i*sqrt(3)) / 2`` with exact norm ``a^2 - a*b + b^2``.

    Args:
        a: First integer coordinate.
        b: Second integer coordinate.

    Returns:
        ``True`` if ``a + b*omega`` is an Eisenstein prime, ``False`` otherwise.
    """
    norm = a * a - a * b + b * b
    if norm <= 1:
        return False
    if bool(sp.isprime(norm)):
        return True
    # Pure rational-prime associates: norm == p^2 with p == 2 (mod 3)
    root = math.isqrt(norm)
    return root * root == norm and bool(sp.isprime(root)) and root % 3 == 2


def gaussian_moat_component(max_step: float, max_norm: int = 2500) -> set[tuple[int, int]]:
    """Return the connected component of ``(1, 1)`` among Gaussian primes.

    Performs a breadth-first search over Gaussian primes ``a + b*i`` with
    ``a^2 + b^2 <= max_norm``, connecting two primes whenever their Euclidean
    distance is at most ``max_step``.

    Args:
        max_step: Maximum allowed Euclidean jump length between consecutive primes.
        max_norm: Inclusive upper bound on ``a^2 + b^2`` defining the search disk.

    Returns:
        Set of reachable integer lattice pairs ``(a, b)`` containing ``(1, 1)``.
    """
    if max_step < 0:
        raise ValueError("max_step must be >= 0")
    if max_norm < 2:
        raise ValueError("max_norm must be >= 2")

    radius_bound = math.isqrt(max_norm)
    step_bound = math.floor(max_step)
    max_step_sq = max_step * max_step + 1e-12

    primes: set[tuple[int, int]] = set()
    for a in range(-radius_bound, radius_bound + 1):
        a2 = a * a
        b_lim = math.isqrt(max_norm - a2)
        for b in range(-b_lim, b_lim + 1):
            if is_gaussian_prime(a, b):
                primes.add((a, b))

    offsets = [
        (da, db)
        for da in range(-step_bound, step_bound + 1)
        for db in range(-step_bound, step_bound + 1)
        if (da != 0 or db != 0) and (da * da + db * db <= max_step_sq)
    ]

    start = (1, 1)
    if start not in primes:
        return set()

    visited: set[tuple[int, int]] = {start}
    queue: deque[tuple[int, int]] = deque([start])
    while queue:
        a, b = queue.popleft()
        for da, db in offsets:
            nxt = (a + da, b + db)
            if nxt in primes and nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)
    return visited
