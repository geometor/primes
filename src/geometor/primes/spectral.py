"""Riemann explicit-formula spectral duality and Chebyshev psi functions.

Connects **Bernhard Riemann**'s 1859 explicit formula to the discrete jumps of
the Chebyshev prime-power counting function ``psi(x) = sum_{p^k <= x} ln(p)`` via
harmonic superposition over the first 30 nontrivial zeros ``rho_k = 1/2 + i*gamma_k``
of the Riemann zeta function ``zeta(s)``.
"""

from __future__ import annotations

import math

import sympy as sp

__all__ = [
    "RIEMANN_ZEROS_30",
    "chebyshev_psi_exact",
    "chebyshev_psi_spectral",
]

#: First 30 imaginary parts ``gamma_k`` of nontrivial zeros ``1/2 + i*gamma_k`` of ``zeta(s)``.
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


def chebyshev_psi_exact(x: int) -> float:
    """Compute the exact Chebyshev function ``psi(x) = sum_{p^k <= x} ln(p)``.

    Args:
        x: Upper integer threshold.

    Returns:
        Floating-point value of ``psi(x)`` (``0.0`` when ``x < 2``).
    """
    if x < 2:
        return 0.0
    total = 0.0
    for n in range(2, x + 1):
        factors = sp.factorint(n)
        if len(factors) == 1:
            p = next(iter(factors))
            total += math.log(p)
    return total


def chebyshev_psi_spectral(x: float, num_zeros: int = 30) -> float:
    """Approximate ``psi(x)`` using the truncated von Mangoldt explicit formula.

    Uses the first ``num_zeros`` nontrivial zeta zeros from :data:`RIEMANN_ZEROS_30`:

    ``psi(x) ≈ x - sum_{k=1}^{K} 2*sqrt(x)*cos(gamma_k*ln(x) - atan(2*gamma_k))``
    ``/ sqrt(1/4 + gamma_k^2) - ln(2*pi)``.

    Args:
        x: Positive evaluation point (``x > 1``).
        num_zeros: Number of zeta-zero pairs to include (``1 <= num_zeros <= 30``).

    Returns:
        Spectral approximation to ``psi(x)``.
    """
    if x <= 1.0:
        raise ValueError("x must be > 1")
    if num_zeros < 1 or num_zeros > len(RIEMANN_ZEROS_30):
        raise ValueError(f"num_zeros must be between 1 and {len(RIEMANN_ZEROS_30)}")
    ln_x = math.log(x)
    sqrt_x = math.sqrt(x)
    osc = 0.0
    for gamma in RIEMANN_ZEROS_30[:num_zeros]:
        amp = 2.0 * sqrt_x / math.sqrt(0.25 + gamma * gamma)
        phase = gamma * ln_x - math.atan(2.0 * gamma)
        osc += amp * math.cos(phase)
    return x - osc - math.log(2.0 * math.pi)
