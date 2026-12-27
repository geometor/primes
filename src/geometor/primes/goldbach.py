"""Goldbach Comet, Hardy–Littlewood twin-prime estimate, and Twin One-Ring Mirror.

Models Christian Goldbach's 1742 conjecture (**P.22**) inside the wave geometry
of Mac Baconai's One Ring (**P.1**): running two counter-propagating circular
pools — ``t`` forward and ``2n - t`` backward — turns every Goldbach partition
``2n = p + q`` into a **double-silence chord** where neither pool hears a
returning composite pulse.
"""

from __future__ import annotations

import math
from typing import Any

import sympy as sp

from .one_ring import proper_divisors, silence_product_log

__all__ = [
    "TWIN_PRIME_CONSTANT",
    "goldbach_comet_series",
    "goldbach_count",
    "goldbach_hardy_littlewood_estimate",
    "goldbach_pairs",
    "twin_ring_mirror_silence",
]

#: Hardy–Littlewood twin prime constant ``C_2 = prod_{p > 2} (1 - 1/(p - 1)^2)``.
TWIN_PRIME_CONSTANT: float = 0.6601618158468696


def _validate_even_target(even_n: int) -> None:
    """Validate that ``even_n`` is an even integer ``>= 4``."""
    if even_n < 4 or even_n % 2 != 0:
        raise ValueError(f"even_n must be an even integer >= 4, got {even_n}")


def goldbach_pairs(even_n: int) -> list[tuple[int, int]]:
    """Return all prime pairs ``(p, q)`` with ``p <= q`` and ``p + q == even_n``."""
    _validate_even_target(even_n)
    pairs: list[tuple[int, int]] = []
    half = even_n // 2
    if even_n == 4:
        return [(2, 2)]
    for p in range(3, half + 1, 2):
        if sp.isprime(p) and sp.isprime(even_n - p):
            pairs.append((p, even_n - p))
    return pairs


def goldbach_count(even_n: int) -> int:
    """Return the Goldbach partition count ``g(even_n)``."""
    return len(goldbach_pairs(even_n))


def goldbach_comet_series(max_even: int) -> list[tuple[int, int]]:
    """Return ``[(2m, g(2m))]`` for all even ``4 <= 2m <= max_even`` via sieve lookup."""
    _validate_even_target(max_even)
    sieve = bytearray(b"\x01") * (max_even + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, math.isqrt(max_even) + 1):
        if sieve[i]:
            sieve[i * i : max_even + 1 : i] = b"\x00" * ((max_even - i * i) // i + 1)

    primes = [i for i in range(2, max_even + 1) if sieve[i]]
    out: list[tuple[int, int]] = []
    for n in range(4, max_even + 1, 2):
        if n == 4:
            out.append((4, 1))
            continue
        half = n // 2
        cnt = 0
        for p in primes:
            if p > half:
                break
            if sieve[n - p]:
                cnt += 1
        out.append((n, cnt))
    return out


def twin_ring_mirror_silence(even_n: int) -> list[dict[str, Any]]:
    """Evaluate twin counter-rotating One Ring pools ``(t, even_n - t)`` for ``2 <= t <= even_n/2``.

    Each beat where both ``t`` and ``even_n - t`` have zero returning waves is
    an exact Goldbach double-silence chord.
    """
    _validate_even_target(even_n)
    half = even_n // 2
    rows: list[dict[str, Any]] = []
    for t in range(2, half + 1):
        mirror = even_n - t
        fwd_divs = proper_divisors(t)
        rev_divs = proper_divisors(mirror)
        fwd_silent = len(fwd_divs) == 0
        rev_silent = len(rev_divs) == 0
        rows.append(
            {
                "t": t,
                "mirror": mirror,
                "fwd_silent": fwd_silent,
                "rev_silent": rev_silent,
                "is_goldbach_pair": fwd_silent and rev_silent,
                "fwd_log_silence": silence_product_log(t) if fwd_silent else None,
                "rev_log_silence": silence_product_log(mirror) if rev_silent else None,
            }
        )
    return rows


def goldbach_hardy_littlewood_estimate(even_n: int) -> float:
    """Return the Hardy–Littlewood asymptotic estimate for unordered Goldbach pairs ``g(even_n)``.

    Uses ``C_2 * (even_n / ln(even_n)^2) * prod_{p | (even_n/2), p > 2} (p - 1)/(p - 2)``
    multiplied by ``2`` to match the standard singular-series Goldbach envelope
    (note: for unordered pairs ``p <= q``, dividing by 2 matches the center band).
    """
    _validate_even_target(even_n)
    ln_n = math.log(even_n)
    singular = 1.0
    for p in sp.primefactors(even_n // 2):
        if p > 2:
            singular *= (p - 1.0) / (p - 2.0)
    return 2.0 * TWIN_PRIME_CONSTANT * (even_n / (ln_n * ln_n)) * singular
