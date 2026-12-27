"""Riemann explicit-formula spectral duality and Chebyshev psi functions.

Connects **Bernhard Riemann**'s 1859 explicit formula to the discrete jumps of
the Chebyshev prime-power counting function ``psi(x) = sum_{p^k <= x} ln(p)`` via
harmonic superposition over the first 30 nontrivial zeros ``rho_k = 1/2 + i*gamma_k``
of the Riemann zeta function ``zeta(s)``.
"""

from __future__ import annotations

import math

import sympy as sp

from .hofstadter import hofstadter_bands

__all__ = [
    "RIEMANN_ZEROS_30",
    "RIEMANN_ZEROS_100",
    "chebyshev_psi_exact",
    "chebyshev_psi_spectral",
    "gue_wigner_surmise",
    "hofstadter_level_spacings",
    "montgomery_pair_correlation",
    "poisson_spacing_density",
    "unfolded_zeta_spacings",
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

#: First 100 imaginary parts ``gamma_k`` of nontrivial zeros ``1/2 + i*gamma_k`` of ``zeta(s)``
#: (computed via ``mpmath.zetazero``).
RIEMANN_ZEROS_100: tuple[float, ...] = (
    *RIEMANN_ZEROS_30,
    103.725538040478,
    105.446623052326,
    107.168611184276,
    111.02953554317,
    111.874659176993,
    114.320220915453,
    116.226680320858,
    118.790782865976,
    121.370125002421,
    122.946829293553,
    124.256818554346,
    127.516683879596,
    129.578704199956,
    131.087688530933,
    133.497737202998,
    134.756509753374,
    138.116042054533,
    139.736208952121,
    141.123707404021,
    143.111845807621,
    146.000982486766,
    147.42276534256,
    150.053520420785,
    150.925257612241,
    153.024693811199,
    156.112909294238,
    157.597591817594,
    158.849988171421,
    161.188964137596,
    163.030709687182,
    165.5370691879,
    167.184439978175,
    169.094515415569,
    169.911976479412,
    173.411536519592,
    174.754191523366,
    176.44143429771,
    178.3774077761,
    179.916484020257,
    182.207078484366,
    184.874467848387,
    185.598783677707,
    187.228922583502,
    189.416158656017,
    192.026656360714,
    193.079726603846,
    195.265396679529,
    196.876481840958,
    198.015309676252,
    201.264751943704,
    202.493594514141,
    204.189671803105,
    205.394697202163,
    207.906258887806,
    209.576509716856,
    211.690862595365,
    213.347919359713,
    214.547044783491,
    216.169538508264,
    219.067596349021,
    220.714918839314,
    221.430705554693,
    224.007000254604,
    224.983324669582,
    227.421444279679,
    229.337413305525,
    231.250188700499,
    231.98723525318,
    233.693404178908,
    236.524229665816,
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


def unfolded_zeta_spacings(num_zeros: int = 100) -> list[float]:
    """Return unfolded nearest-neighbor spacings of the first ``num_zeros`` zeta zeros.

    Scales each raw gap ``g_{k+1} - g_k`` by the local Riemann–von Mangoldt
    density ``ln((g_k + g_{k+1}) / (4*pi)) / (2*pi)``.
    """
    if num_zeros < 2 or num_zeros > len(RIEMANN_ZEROS_100):
        raise ValueError(f"num_zeros must be between 2 and {len(RIEMANN_ZEROS_100)}")
    zeros = RIEMANN_ZEROS_100[:num_zeros]
    spacings: list[float] = []
    for g0, g1 in zip(zeros, zeros[1:], strict=False):
        density = math.log((g0 + g1) / (4.0 * math.pi)) / (2.0 * math.pi)
        spacings.append((g1 - g0) * density)
    return spacings


def gue_wigner_surmise(s: float) -> float:
    """Return the GUE Wigner surmise density ``(32/pi^2) * s^2 * exp(-4*s^2/pi)``."""
    if s <= 0.0:
        return 0.0
    return (32.0 / (math.pi * math.pi)) * s * s * math.exp(-4.0 * s * s / math.pi)


def poisson_spacing_density(s: float) -> float:
    """Return the uncorrelated Poisson spacing density ``exp(-s)`` for ``s >= 0``."""
    if s < 0.0:
        return 0.0
    return math.exp(-s)


def montgomery_pair_correlation(u: float) -> float:
    """Return Montgomery's GUE pair correlation ``1 - (sin(pi*u) / (pi*u))^2``."""
    if abs(u) < 1e-12:
        return 0.0
    x = math.pi * u
    sinc = math.sin(x) / x
    return 1.0 - sinc * sinc


def hofstadter_level_spacings(p: int, q: int) -> list[float]:
    """Return mean-1 normalized nearest-neighbor band-center spacings for flux ``p/q``."""
    if q < 3:
        raise ValueError("q must be >= 3 to compute band spacings")
    bands = hofstadter_bands(p, q)
    centers = sorted(0.5 * (lo + hi) for lo, hi in bands)
    gaps = [b - a for a, b in zip(centers, centers[1:], strict=False)]
    mean_gap = sum(gaps) / len(gaps)
    if mean_gap <= 0.0:
        return [0.0 for _ in gaps]
    return [g / mean_gap for g in gaps]
