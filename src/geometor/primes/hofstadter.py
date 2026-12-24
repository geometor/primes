"""Hofstadter's Butterfly, Harper's potential, and the One Ring / Ford Circle bridge.

Models Douglas Hofstadter's 1976 fractal spectrum of Bloch electrons in a
magnetic field at rational flux ``alpha = p / q``, establishing two exact
geometric correspondences with ``geometor.primes``:

1. **One Ring Identity**: Harper's shifted on-site potential
   ``2 - 2*cos(2*pi*n*alpha) = 4*sin^2(pi*n*alpha)`` at flux ``alpha = 1/k``
   equals Mac Baconai's exact One Ring quadrance factor ``|1 - z_k(n)|^2``.
2. **Farey / Ford Gap Tangency**: Major fractal spectral gaps organize around
   Farey-adjacent rational fluxes ``p/q`` and ``r/s`` with ``|p*s - q*r| == 1``
   — the exact mutual tangency condition of Lester Ford's circles ``C(p/q)``
   and ``C(r/s)``.
"""

from __future__ import annotations

import math

import numpy as np
import sympy as sp

from .ford import are_ford_tangent, farey_sequence

__all__ = [
    "farey_mediant",
    "harper_potential_quadrance_exact",
    "hofstadter_bands",
    "hofstadter_butterfly_points",
    "hofstadter_ford_gap_triples",
]


def harper_potential_quadrance_exact(n: int, alpha: sp.Rational) -> sp.Expr:
    """Return the exact shifted Harper potential ``2 - 2*cos(2*pi*n*alpha)``.

    Algebraically identical to ``4 * sin^2(pi * n * alpha)``. When
    ``alpha = sp.Rational(1, k)``, this equals :func:`geometor.primes.quadrance_exact`
    for pulse ``k`` at beat ``n``.
    """
    rat = sp.Rational(alpha)
    return sp.simplify(4 * sp.sin(sp.pi * sp.Integer(n) * rat) ** 2)


def _harper_matrix_eigs(p: int, q: int, kx: float, ky: float) -> np.ndarray:
    """Return sorted eigenvalues of the ``q x q`` Harper-Bloch matrix at ``(kx, ky)``."""
    alpha = p / q
    if q == 1:
        return np.array([2.0 * math.cos(kx) + 2.0 * math.cos(ky)], dtype=float)
    if q == 2:
        d0 = 2.0 * math.cos(ky + 2.0 * math.pi * alpha * 0)
        d1 = 2.0 * math.cos(ky + 2.0 * math.pi * alpha * 1)
        off = 1.0 + complex(math.cos(2.0 * kx), -math.sin(2.0 * kx))
        mat = np.array([[d0, off], [np.conj(off), d1]], dtype=complex)
        return np.linalg.eigvalsh(mat)

    diag = np.array(
        [2.0 * math.cos(ky + 2.0 * math.pi * alpha * m) for m in range(q)],
        dtype=complex,
    )
    mat = np.diag(diag)
    for m in range(q - 1):
        mat[m, m + 1] = 1.0
        mat[m + 1, m] = 1.0
    phase = complex(math.cos(q * kx), -math.sin(q * kx))
    mat[0, q - 1] += phase
    mat[q - 1, 0] += np.conj(phase)
    return np.linalg.eigvalsh(mat)


def hofstadter_bands(p: int, q: int) -> list[tuple[float, float]]:
    """Return the ``q`` exact energy bands ``[(E_min, E_max), ...]`` at flux ``p/q``.

    For rational flux ``alpha = p / q`` with ``gcd(p, q) == 1``, the Harper
    spectrum consists of ``q`` bands whose band edges occur at the extremal
    Bloch phase combinations ``(kx, ky) in {(0, 0), (pi/q, pi/q)}`` (by
    Chambers's relation ``det(H(kx, ky) - E) = P(E) - 2*(cos(q*kx) + cos(q*ky))``).

    Args:
        p: Integer flux numerator (``0 <= p <= q``).
        q: Positive flux denominator (``q >= 1``).

    Returns:
        List of ``q`` sorted ``(low, high)`` band intervals inside ``[-4, 4]``.
    """
    if q < 1:
        raise ValueError("q must be >= 1")
    if p < 0 or p > q:
        raise ValueError("p must satisfy 0 <= p <= q")
    g = math.gcd(p, q)
    p_red, q_red = p // g, q // g

    e0 = _harper_matrix_eigs(p_red, q_red, 0.0, 0.0)
    e1 = _harper_matrix_eigs(p_red, q_red, math.pi / q_red, math.pi / q_red)
    bands: list[tuple[float, float]] = []
    for a, b in zip(e0, e1, strict=True):
        lo, hi = (float(a), float(b)) if a <= b else (float(b), float(a))
        bands.append((lo, hi))
    return bands


def hofstadter_butterfly_points(max_q: int) -> tuple[np.ndarray, np.ndarray]:
    """Return ``(alphas, energies)`` scatter arrays for Hofstadter's butterfly up to ``max_q``.

    Samples the band centers and edges across every reduced fraction ``p/q`` in
    ``F_{max_q}`` so the fractal butterfly aligns identically with the Ford
    circle baseline ``alpha in [0, 1]``.
    """
    if max_q < 1:
        raise ValueError("max_q must be >= 1")
    alphas: list[float] = []
    energies: list[float] = []
    for frac in farey_sequence(max_q):
        p_val, q_val = int(frac.p), int(frac.q)
        alpha = p_val / q_val
        for lo, hi in hofstadter_bands(p_val, q_val):
            alphas.extend([alpha, alpha, alpha])
            energies.extend([lo, 0.5 * (lo + hi), hi])
    return np.array(alphas, dtype=float), np.array(energies, dtype=float)


def farey_mediant(f1: sp.Rational, f2: sp.Rational) -> sp.Rational:
    """Return the Farey mediant ``(p1 + p2) / (q1 + q2)`` of two rationals."""
    r1 = sp.Rational(f1)
    r2 = sp.Rational(f2)
    return sp.Rational(int(r1.p) + int(r2.p), int(r1.q) + int(r2.q))


def hofstadter_ford_gap_triples(
    max_q: int,
) -> list[tuple[sp.Rational, sp.Rational, sp.Rational]]:
    """Return all Farey-adjacent triples ``(left, mediant, right)`` up to ``max_q``.

    Each pair ``(left, right)`` satisfies ``are_ford_tangent(left, right)``
    (``|p*s - q*r| == 1``), and their mediant ``(p+r)/(q+s)`` marks the child
    Ford circle and the center of the next nested Hofstadter sub-butterfly.
    """
    seq = farey_sequence(max_q)
    triples: list[tuple[sp.Rational, sp.Rational, sp.Rational]] = []
    for left, right in zip(seq, seq[1:], strict=False):
        if are_ford_tangent(left, right):
            triples.append((left, farey_mediant(left, right), right))
    return triples
