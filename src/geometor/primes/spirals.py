"""Spiral integer maps and 2D complex prime lattices.

Covers the **Klauber triangle** (1932), **Ulam square spiral** (1964),
**Sacks Archimedean spiral** (1994), **Gaussian primes** in ``Z[i]`` (Gauss 1832;
Gethner–Wagon–Wick 1998), and **Eisenstein primes** in ``Z[omega]`` (1844).
"""

from __future__ import annotations

import math
from collections import deque
from typing import TYPE_CHECKING, Any

import sympy as sp

if TYPE_CHECKING:
    from geometor.model import Model

GOLDEN_RATIO: float = (1.0 + math.sqrt(5.0)) / 2.0
GOLDEN_ANGLE: float = 2.0 * math.pi * (2.0 - GOLDEN_RATIO)

__all__ = [
    "GOLDEN_ANGLE",
    "GOLDEN_RATIO",
    "build_ulam_spiral_model",
    "fibonacci_parastichy_survival",
    "gaussian_moat_component",
    "is_eisenstein_prime",
    "is_gaussian_prime",
    "klauber_coords",
    "pi_convergent_arm_families",
    "polar_prime_coords",
    "sacks_polar_exact",
    "spiral_residue_arms",
    "ulam_coords",
    "vogel_coords",
    "vogel_polar_exact",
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


def polar_prime_coords(n: int) -> tuple[float, float]:
    """Return Cartesian coordinates ``(n cos n, n sin n)`` for the polar prime galaxy.

    Plotting primes at ``(r, theta) = (p, p)`` (in radians) produces dramatic
    multi-armed galaxies governed by the continued-fraction convergents of
    ``2 * pi`` (especially ``44/7`` and Zu Chongzhi's ``710/113``).

    Args:
        n: Non-negative integer (``n >= 0``).

    Returns:
        Cartesian coordinate pair ``(x, y)``.
    """
    if n < 0:
        raise ValueError("n must be >= 0")
    return (n * math.cos(n), n * math.sin(n))


def pi_convergent_arm_families(count: int = 6) -> list[dict[str, Any]]:
    """Return the first ``count`` continued-fraction convergents of ``2 * pi``.

    Each convergent ``m / k`` approximates ``2 * pi`` and induces ``m`` spiral
    arms wrapping ``k`` turns, of which ``phi(m)`` host infinitely many primes
    by Dirichlet's theorem and ``m - phi(m)`` are composite ghost corridors.

    Args:
        count: Number of convergents to emit (``count >= 1``).

    Returns:
        List of dicts with keys ``arms``, ``turns``, ``convergent``,
        ``prime_arms``, ``ghost_arms``, and ``angular_drift``.
    """
    if count < 1:
        raise ValueError("count must be >= 1")
    out: list[dict[str, Any]] = []
    gen = sp.continued_fraction_convergents(sp.continued_fraction_iterator(2 * sp.pi))
    for _ in range(count):
        conv = sp.Rational(next(gen))
        arms = int(conv.p)
        turns = int(conv.q)
        prime_arms = int(sp.totient(arms))
        out.append(
            {
                "arms": arms,
                "turns": turns,
                "convergent": conv,
                "prime_arms": prime_arms,
                "ghost_arms": arms - prime_arms,
                "angular_drift": float(arms - 2.0 * math.pi * turns),
            }
        )
    return out


def vogel_polar_exact(n: int) -> tuple[sp.Expr, sp.Expr]:
    """Return exact symbolic polar coordinates on Vogel's golden-angle sunflower.

    Uses ``r(n) = sqrt(n)`` and ``theta(n) = 2 * pi * n * (2 - phi)`` where
    ``phi = (1 + sqrt(5)) / 2``.

    Args:
        n: Non-negative integer (``n >= 0``).

    Returns:
        Exact SymPy pair ``(r, theta)``.
    """
    if n < 0:
        raise ValueError("n must be >= 0")
    ni = sp.Integer(n)
    return (sp.sqrt(ni), 2 * sp.pi * ni * (sp.Integer(2) - sp.GoldenRatio))


def vogel_coords(n: int, angle: float = GOLDEN_ANGLE) -> tuple[float, float]:
    """Return Cartesian coordinates on Vogel's phyllotaxis spiral.

    Args:
        n: Non-negative integer (``n >= 0``).
        angle: Divergence angle in radians (defaults to ``GOLDEN_ANGLE``).

    Returns:
        Cartesian pair ``(sqrt(n) * cos(n * angle), sqrt(n) * sin(n * angle))``.
    """
    if n < 0:
        raise ValueError("n must be >= 0")
    r = math.sqrt(n)
    theta = n * angle
    return (r * math.cos(theta), r * math.sin(theta))


def fibonacci_parastichy_survival(count: int = 12) -> list[dict[str, Any]]:
    """Return prime-arm survival statistics for Fibonacci parastichy counts ``F_3..F_{count+2}``.

    Fibonacci numbers are denominators of the golden ratio's continued-fraction
    convergents. When ``F_k`` is prime, ``F_k - 1`` of its parastichy arms host
    infinitely many primes; composite ``F_k`` expose wide dark shadow corridors.

    Args:
        count: Number of Fibonacci counts starting at ``F_3 = 2`` (``count >= 1``).

    Returns:
        List of dicts with ``index``, ``fibonacci``, ``is_prime``, ``prime_arms``,
        ``ghost_arms``, and ``survival_ratio``.
    """
    if count < 1:
        raise ValueError("count must be >= 1")
    out: list[dict[str, Any]] = []
    for k in range(3, count + 3):
        fk = int(sp.fibonacci(k))
        tot = int(sp.totient(fk))
        out.append(
            {
                "index": k,
                "fibonacci": fk,
                "is_prime": bool(sp.isprime(fk)),
                "prime_arms": tot,
                "ghost_arms": fk - tot,
                "survival_ratio": float(tot) / fk,
            }
        )
    return out


def spiral_residue_arms(modulus: int, limit: int) -> dict[int, list[int]]:
    """Partition all primes ``<= limit`` into residue classes modulo ``modulus``.

    Args:
        modulus: Positive integer modulus (``modulus >= 2``).
        limit: Inclusive upper bound on primes (``limit >= 2``).

    Returns:
        Mapping ``r -> [primes p <= limit with p % modulus == r]``.
    """
    if modulus < 2:
        raise ValueError("modulus must be >= 2")
    if limit < 2:
        raise ValueError("limit must be >= 2")
    arms: dict[int, list[int]] = {r: [] for r in range(modulus)}
    for p in sp.primerange(2, limit + 1):
        pi = int(p)
        arms[pi % modulus].append(pi)
    return arms


def build_ulam_spiral_model(max_n: int = 49) -> Model:
    """Build an exact zero-float symbolic Ulam square spiral in ``Z^2``.

    Places integers ``1..max_n`` at exact integer lattice coordinates from
    :func:`ulam_coords`, connects consecutive integers along the spiral path,
    and highlights prime-rich diagonals (``x - y = c`` or ``x + y = c``) with
    at least 4 primes.

    Args:
        max_n: Inclusive upper bound on integers (``max_n >= 9``).

    Returns:
        Exact symbolic ``geometor.model.Model`` containing zero floats.
    """
    if max_n < 9:
        raise ValueError("max_n must be >= 9")
    from geometor.model import Model

    model = Model(name=f"ulam_spiral_{max_n}", auto_intersect=False)
    pts: dict[int, Any] = {}
    diff_groups: dict[int, list[tuple[int, int]]] = {}
    sum_groups: dict[int, list[tuple[int, int]]] = {}

    for n in range(1, max_n + 1):
        x, y = ulam_coords(n)
        prime = bool(sp.isprime(n))
        if prime:
            pt = model.set_point(sp.Integer(x), sp.Integer(y), ID=f"p_{n}", classes=["prime"])
            diff_groups.setdefault(x - y, []).append((x, n))
            sum_groups.setdefault(x + y, []).append((x, n))
        else:
            pt = model.set_point(sp.Integer(x), sp.Integer(y), ID=f"n_{n}", guide=True)
        pts[n] = pt
        if n > 1:
            model.set_segment(pts[n - 1], pt, ID=f"sp_{n - 1}_{n}", classes=["spiral"])

    for c, items in sorted(diff_groups.items()):
        if len(items) >= 4:
            items.sort()
            for idx in range(len(items) - 1):
                a_n, b_n = items[idx][1], items[idx + 1][1]
                model.set_segment(
                    pts[a_n],
                    pts[b_n],
                    ID=f"diag_d_{c}_{a_n}_{b_n}",
                    classes=["highlight"],
                )

    for c, items in sorted(sum_groups.items()):
        if len(items) >= 4:
            items.sort()
            for idx in range(len(items) - 1):
                a_n, b_n = items[idx][1], items[idx + 1][1]
                model.set_segment(
                    pts[a_n],
                    pts[b_n],
                    ID=f"diag_s_{c}_{a_n}_{b_n}",
                    classes=["highlight"],
                )

    return model
